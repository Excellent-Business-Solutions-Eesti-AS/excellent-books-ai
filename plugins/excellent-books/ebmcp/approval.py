"""In-memory approval envelopes and their atomic, single-execution lifecycle.

Approval page handlers and the opt-in local chat branch in server.py call
``approve``. A restart forgets all plans.
"""
from contextlib import nullcontext
from copy import deepcopy
from dataclasses import asdict, dataclass, field, replace
import hashlib
import json
import os
import secrets
import subprocess
import sys
import threading
import time
from typing import Optional
from urllib.parse import quote

from . import attachments, config, page_texts, preview_texts, unfinished_write


MAX_WRITES = 50
# Measured on pkorea 2026-11-22: 50 items 9.0 s, 50 contacts 17.6 s (docs/reviews/2026-11-21-task30-opus.md).
DESKTOP_MAX_WRITES = MAX_WRITES
PLAN_SECONDS = 900
APPROVAL_SECONDS = 300
MAX_PLANS = 100
MAX_OPEN_WINDOWS = 3
LAUNCH_GAP_SECONDS = 10
WAIT_SECONDS = 110
# Placeholder until Kaupo narrows the Desktop timeout (docs/probes/2026-11-P5-bundle.md, row 10).
DESKTOP_WAIT_SECONDS = 45
# Desktop kills a call before ~60 s, so a write must not start late in the call.
DESKTOP_WRITE_START_BUDGET_SECONDS = 10
DESKTOP_LOCK_WAIT_SECONDS = 10
# Desktop ends the call and restarts the extension before ~60 s (P5 bundle probe, row 10).
# Measured full batches took 9.0 s for items and 17.6 s for contacts on a near, idle server
# (docs/reviews/2026-11-21-task30-opus.md). Stop new writes at 45 s even on slower servers.
DESKTOP_CALL_BUDGET_SECONDS = 45
_WAIT_SLICE_SECONDS = 0.05
KINDS = frozenset({"record_change", "records", "goods_receipt", "items", "contacts"})
OPERATIONS = frozenset({"create", "update", "approve", "batch", "decide"})
DECISIONS = ("approve", "reject")  # order of the two alternatives in a decision envelope

# A preview's note on how it is approved. Local and plugin: apply_approved opens the window on
# the person's computer. Hosted (server._plan swaps them by HOSTED_NOTES): the person opens the
# preview's approve_url and presses Approve there (Task 51 review MUST 1).
APPLY_NOTE = preview_texts.message("apply_note")
DECIDE_NOTE = ("Call apply_approved with the plan_id to open the approval page. "
               "The person approves or rejects the document there. Never ask for the decision in chat.")
ITEMS_NOTE = preview_texts.message("items_note")
HOSTED_NOTES = {
    DECIDE_NOTE: ("Give the person approve_url to approve or reject the document on the approval page. "
                  "Then call apply_approved with the plan_id. Never ask for the decision in chat."),
    preview_texts.english_message(APPLY_NOTE): preview_texts.message("hosted_apply_note"),
    preview_texts.english_message(ITEMS_NOTE): preview_texts.message("hosted_items_note"),
}


@dataclass(frozen=True)
class Envelope:
    kind: str
    server: str
    company: str
    books_user: str
    operation: str
    target: str
    writes: tuple
    before: str
    preview: str
    needs_ack: bool

    def __post_init__(self):
        object.__setattr__(self, "company", config._company_code(self.company))
        if not self.writes:
            raise ValueError("An approval envelope must contain at least one write.")
        if len(self.writes) > MAX_WRITES:
            raise ValueError("An approval envelope may contain at most 50 writes.")
        if self.kind not in KINDS:
            raise ValueError(f"Unknown envelope kind {self.kind!r}.")
        if self.operation not in OPERATIONS:
            raise ValueError(f"Unknown envelope operation {self.operation!r}.")

    def digest(self) -> str:
        canonical = json.dumps(asdict(self), sort_keys=True, ensure_ascii=False,
                               separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class ApprovalError(Exception):
    code = "refused"


class NotApproved(ApprovalError):
    code = "not_approved"


class ConnectionChanged(ApprovalError):
    """The plan belongs to another Books connection than the one saved now (Astra recheck of the
    slice 2 fix, MUST 3): neither shown nor approved until the settings name its connection."""
    code = "connection_changed"


class OwnerUnknown(ApprovalError):
    """The settings could not be read just now, so whose plan this is cannot be told: nothing new
    starts, and the plan stays as it was (Astra recheck of ddce18b, regression)."""
    code = "settings_unreadable"


class UnfinishedWriteCheckRequired(ApprovalError):
    pass


class UnfinishedWriteUnavailable(ApprovalError):
    pass


class Expired(ApprovalError):
    code = "expired"


class Declined(ApprovalError):
    code = "declined"


class InProgress(ApprovalError):
    code = "in_progress"


class AttachmentError(ApprovalError):
    message = "attachments_missing"

    def __init__(self):
        super().__init__(page_texts.TEXTS["en"][self.message])


class AttachmentSessionEnded(AttachmentError):
    message = "attachments_ended"


class AttachmentLimit(AttachmentError):
    message = "attachments_limit"


class DuplicateAttachment(AttachmentError):
    message = "attachments_duplicate"


class AttachmentsBusy(AttachmentError):
    code = "busy"
    message = "attachments_busy"


class UploadReservation:
    """Own the request budget until the store takes the exact encoded body sizes."""

    def __init__(self):
        self.size = 0

    def reserve(self, size):
        if size > self.size:
            if not attachments.HELD.reserve(size - self.size):
                raise AttachmentsBusy()
            self.size = size

    def __enter__(self):
        return self

    def release(self):
        if self.size:
            attachments.HELD.release(self.size)
            self.size = 0

    def __exit__(self, *exc):
        self.release()


class Finished(ApprovalError):
    code = "finished"

    def __init__(self, outcome: dict):
        super().__init__("This plan has already finished.")
        self.outcome = deepcopy(outcome)


@dataclass(frozen=True)
class Plan:
    """A snapshot: changing a returned payload or outcome cannot change the store."""
    plan_id: str
    envelope: Envelope
    payload: dict
    state: str = "pending"
    outcome: Optional[dict] = None
    # Monotonic AND wall-clock times: either one passing a limit expires the plan.
    _created_at: float = field(default=0.0, repr=False)
    _created_wall: float = field(default=0.0, repr=False)
    _approved_at: Optional[float] = field(default=None, repr=False)
    _approved_wall: Optional[float] = field(default=None, repr=False)
    _approval_id: Optional[str] = field(default=None, repr=False)
    _via: Optional[str] = field(default=None, repr=False)
    _decision: Optional[str] = field(default=None, repr=False)
    _next_write: int = field(default=0, repr=False)
    _created_id: Optional[str] = field(default=None, repr=False)

    @property
    def preview_deadline(self) -> float:
        return self._created_wall + PLAN_SECONDS


@dataclass(frozen=True)
class ClosedPlan:
    """The status of a hosted preview after its document and write data are discarded."""
    plan_id: str
    status: str
    preview_language: Optional[str] = field(default=None, kw_only=True)

    @property
    def state(self) -> str:
        return "expired" if self.status == "approval_expired" else self.status


@dataclass(frozen=True)
class DonePlan(ClosedPlan):
    """A finished hosted plan: its preview and write data are discarded, its outcome is kept so
    a repeated apply_approved answers it instead of writing again (Kaupo, 2026-12-01)."""
    outcome: dict
    register: Optional[str]


def plan_register(plan: Plan) -> Optional[str]:
    """The register a plan writes, for the HR gate and the result's privacy notices."""
    return plan.payload.get("register") or {
        "items": "INVc", "contacts": "CUVc", "goods_receipt": "PUVc"
    }.get(plan.envelope.kind)


_CREATED_TARGET = "&register=doupload&id={created}&regname="


def created_link_body(body: str, company: str, record_id: str | None) -> str | None:
    """Unquote the marker at planning, then fill only that field after read-back."""
    prefix = '{"data":{"Attach2Vc":[{"linkfrom":"/api/' + quote(company, safe="") + '/ExpVc/'
    marker = "{created}"
    expected = prefix + (quote(marker, safe="") if record_id is None else marker) + '"'
    if not body.startswith(expected):
        return None
    target = marker if record_id is None else quote(record_id, safe="")
    return prefix + target + '"' + body[len(expected):]


def file_triple(session, slot, f, *, allow_login=True):
    """Only an unnumbered create has a None target. Keep the marker off the wire."""
    target = slot["record_id"]
    method, path, body = session.attach_triple(
        slot["register"], "{created}" if target is None else target, f, allow_login=allow_login)
    if target is None and slot["register"] == "ExpVc":
        body = created_link_body(body, session.company, None)
        if body is None:
            raise ApprovalError("The upload does not match the preview.")
    elif target is None:
        encoded = _CREATED_TARGET.replace("{created}", quote("{created}", safe=""))
        if method != "POST" or path.count(encoded) != 1:
            raise ApprovalError("The upload does not match the preview.")
        path = path.replace(encoded, _CREATED_TARGET)
    return method, path, body


def page_slots(plan: Plan) -> list[int]:
    return [s["slot"] for s in plan.payload.get("attach", ())
            if s["route"] == "page" and s["sha256"] is None]


_APPROVED_KEY = object()


@dataclass(frozen=True, init=False)
class Approved:
    envelope: Envelope
    plan_id: str
    approval_id: str
    waited_s: float
    _store: "PlanStore" = field(repr=False, compare=False)
    _upload_deadline: Optional[float] = field(repr=False, compare=False)

    def __init__(self, envelope, plan_id, approval_id, waited_s, *, _key=None, _store=None,
                 _upload_deadline=None):
        if _key is not _APPROVED_KEY:
            raise TypeError("Only PlanStore.begin can create an Approved object.")
        object.__setattr__(self, "envelope", envelope)
        object.__setattr__(self, "plan_id", plan_id)
        object.__setattr__(self, "approval_id", approval_id)
        object.__setattr__(self, "waited_s", waited_s)
        object.__setattr__(self, "_store", _store)
        object.__setattr__(self, "_upload_deadline", _upload_deadline)

    def upload_window_open(self) -> bool:
        return self._upload_deadline is None or self._store._clock() < self._upload_deadline

    def check_upload_window(self) -> None:
        from . import erp

        erp.check_desktop_write_budget()
        if not self.upload_window_open():
            raise erp.DesktopWriteDeadline()

    def live(self) -> bool:
        return self._store._live(self)

    def matches(self, origin: str, company: str, books_user: str) -> bool:
        # The store's own envelope too: this instance's can be changed with object.__setattr__
        # (Task 11 review NIT), the store's cannot.
        identity = (origin, company, books_user)
        return (identity == (self.envelope.server, self.envelope.company,
                             self.envelope.books_user)
                and self._store._identity_matches(self, identity))

    def peek_next(self, method: str, path: str, body: str) -> bool:
        """Is this the next approved write? Consumes nothing."""
        return self._store.peek_next(self, method, path, body)

    def take_next(self, method: str, path: str, body: str, *, cfg=None) -> bool:
        return self._store.take_next(self, method, path, body, cfg=cfg)

    def created_upload_id(self) -> Optional[str]:
        """Only a placeholder upload uses the key proven during this apply."""
        return self._store._created_upload_id(self)

    def take_next_created(self, method: str, path: str, body: str, created_id: str, *, cfg=None) -> bool:
        """The argument must agree with the store's proof. It cannot establish one."""
        if type(created_id) is not str or not created_id:
            return False
        return self._store._consume_next(self, method, path, body, sending=True, cfg=cfg,
                                         created_id=created_id)

    def skip_next(self, method: str, path: str, body: str) -> bool:
        return self._store.skip_next(self, method, path, body)


class PlanStore:
    """``clock`` is monotonic, ``wall_clock`` the wall time. On macOS and Linux the
    monotonic clock stops while the PC sleeps; the person can set the wall clock back.
    A deadline passes when EITHER elapsed time passes it, so both errors fail closed.
    ``max_plans``: how many plans it holds before evicting one (hosted: per connection).
    """

    uncertain_seconds = None  # Local recovery still requires the unfinished-write check.

    def __init__(self, clock=time.monotonic, wall_clock=time.time, max_plans=MAX_PLANS):
        self._clock = clock
        self._wall = wall_clock
        self._max_plans = max_plans
        self._plans: dict[str, Plan | ClosedPlan] = {}
        self._held_files: dict[str, int] = {}
        self._uncertain_uploads: dict[bytes, float] = {}
        self._file_sessions = {}  # Only until the pick. Never copy a session into a snapshot.
        self._lock = threading.Lock()
        self._changed = threading.Condition(self._lock)
        # Plugin and local mode (server.py): `plan -> bool`, does the plan belong to the
        # connection saved now; None from it: the settings could not be read. None: every plan
        # does (hosted stores are per connection).
        self.owner_check = None
        # Whether the current connection may still show this plan.
        self.consent_check = None

    def owner_state(self, plan: Plan) -> Optional[bool]:
        """True: `plan` belongs to the connection saved now. False: a read that succeeded names
        another one. None: it cannot be told now (an unreadable read, a check that failed), which
        stops new work but changes nothing (Astra recheck of ddce18b, regression). Never called
        with the lock held (the check reads the settings)."""
        return self._ask(self.owner_check, plan)

    def consent_state(self, plan: Plan) -> Optional[bool]:
        """True: the plan's data may be shown now; False: its consent is off; None: unknown."""
        return self._ask(self.consent_check, plan)

    @staticmethod
    def _ask(check, plan) -> Optional[bool]:
        if check is None:
            return True
        try:
            answer = check(plan)
        except Exception:
            return None
        return None if answer is None else bool(answer)

    def belongs_now(self, plan: Plan) -> bool:
        """Whether `plan` may be shown, opened or approved now; anything but a yes says no."""
        return self.owner_state(plan) is True

    def same_owner(self, plan: Plan, other: Plan) -> bool:
        """Whether two plans belong to one connection, by what each plan was issued for, not by
        the settings now (Astra recheck of ddce18b, MUST 3): a page lists and declines only its
        own plan's connection's plans."""
        if self.owner_check is None:
            return True
        return (plan.payload.get("connection") == other.payload.get("connection")
                and (plan.envelope.server, plan.envelope.company)
                == (other.envelope.server, other.envelope.company))

    def _expire(self, plan: Plan | ClosedPlan) -> Plan | ClosedPlan:
        """Called with the lock held; execution must stay finishable after expiry."""
        if plan.state in ("pending", "approved") and self._seconds_left(plan) <= 0:
            return self._close(plan, "expired")
        return plan

    def _close(self, plan: Plan, state: str) -> Plan | ClosedPlan:
        """Called with the lock held when a plan is declined or expires."""
        closed = self._retire(self._closed_plan(plan, state))
        self._changed.notify_all()
        return closed

    def _expire_files(self) -> None:
        """Under the store lock. An idle local store may still own expired reservations."""
        for pid in list(self._held_files):
            self._expire(self._plans[pid])

    def expire_files(self):
        with self._changed:
            self._expire_files()

    def reserve_upload(self, reservation, length):
        """Cover both the request and the parser's file copies before reading."""
        self.expire_files()
        # A full-size pick plus form headers uses views instead of a second buffer.
        reservation.reserve(2 * min(length, attachments.MAX_PLAN_BYTES))

    def _release_files(self, plan_id: str) -> None:
        self._file_sessions.pop(plan_id, None)
        if size := self._held_files.pop(plan_id, 0):
            attachments.HELD.release(size)

    def _retire(self, closed: Plan | ClosedPlan) -> Plan | ClosedPlan:
        """Drop upload bodies before returning their budget. Hosted drops the entire envelope."""
        if isinstance(closed, Plan) and closed.plan_id in self._held_files:
            writes = closed.envelope.writes
            start = len(writes) - len(closed.payload["attach"])
            writes = writes[:start] + tuple((method, path, "") for method, path, _ in writes[start:])
            closed = replace(closed, envelope=replace(closed.envelope, writes=writes))
        self._plans[closed.plan_id] = closed
        self._release_files(closed.plan_id)
        return closed

    def _closed_plan(self, plan: Plan, state: str) -> Plan | ClosedPlan:
        return replace(plan, state=state)

    def _seconds_left(self, plan: Plan) -> float:
        """The least time left on either clock, for the plan and (once approved) the approval."""
        now, wall = self._clock(), self._wall()
        left = [plan._created_at + PLAN_SECONDS - now,
                plan.preview_deadline - wall]
        if plan._approved_at is not None:
            left += [plan._approved_at + APPROVAL_SECONDS - now,
                     plan._approved_wall + APPROVAL_SECONDS - wall]
        return min(left)

    def _require(self, plan_id) -> Plan | ClosedPlan:
        plan = self._plans.get(plan_id)
        if plan is None:
            raise NotApproved("Unknown or evicted plan; make a new preview.")
        return self._expire(plan)

    @staticmethod
    def _raise_terminal(plan: Plan | ClosedPlan) -> None:
        if plan.state == "done":
            raise Finished(plan.outcome)
        if plan.state == "declined":
            raise Declined("This plan was declined.")
        if plan.state == "expired":
            raise Expired("This preview or approval expired; make a new preview.")

    def issue(self, envelope: Envelope, payload: dict, *, file_session=None, reservation=None) -> str:
        # Copy before eviction so a failed copy cannot remove an existing plan.
        envelope, payload = deepcopy(envelope), deepcopy(payload)
        slots = payload.get("attach", ())
        start = len(envelope.writes) - len(slots)
        # Upload strings hold exactly one character per wire byte.
        size = sum(len(body)
                   for slot, (_, _, body) in zip(slots, envelope.writes[start:]) if slot["size"])
        with self._changed:
            self._may_add()
            victim = self._victim() if len(self._plans) >= self._max_plans else None
            plan_id = "pl_" + secrets.token_urlsafe(12)
            while plan_id in self._plans:
                plan_id = "pl_" + secrets.token_urlsafe(12)
            plan = Plan(plan_id, envelope, payload, _created_at=self._clock(), _created_wall=self._wall())
            if size:
                self._expire_files()
                if reservation is None:
                    reservation = UploadReservation()
                reservation.reserve(size)
                reservation.size -= size
                self._held_files[plan_id] = size
            if victim is not None:
                del self._plans[victim]
                self._release_files(victim)
            if file_session is not None:
                self._file_sessions[plan_id] = file_session
            self._plans[plan_id] = plan
            self._changed.notify_all()
            return plan_id

    def _may_add(self) -> None:
        """Called with the lock held, before a plan is added: a subclass may refuse it."""

    def _may_begin(self) -> None:
        """Called with the lock held, in the same step as the move to `executing`: a subclass
        may refuse it (hosted: a planned stop has begun)."""

    def _victim(self) -> str:
        """Called with the lock held. Expired or declined first, then the oldest pending, then
        the oldest done; never an approved or an executing plan. Pending before done: an evicted
        done plan would answer a duplicate apply with "make a new preview" (a double-write path),
        an evicted pending plan only costs a new preview (review 2026-11-17, Task 5)."""
        plans = [self._expire(self._plans[pid]) for pid in list(self._plans)]
        for states in (("expired", "declined"), ("pending",), ("done",)):
            victim = next((p.plan_id for p in plans if p.state in states), None)
            if victim is not None:
                return victim
        raise InProgress("Too many plans are approved or executing; finish or decline "
                         "one, then make the preview again.")

    def get(self, plan_id) -> Plan | ClosedPlan | None:
        with self._changed:
            plan = self._plans.get(plan_id)
            return deepcopy(self._expire(plan)) if plan is not None else None

    def fill_files(self, plan_id: str, files: dict[int, attachments.AttachedFile]) -> str:
        """Bind every page slot once. Approve with the returned digest."""
        self._check_owner(plan_id)
        with UploadReservation() as reservation:
            plan, session = self._snapshot(plan_id)
            filled, size = self._filled(plan, session, files, reservation)
            digest = filled.envelope.digest()
            with self._changed:
                self._check_current(plan, session)
                self._plans[plan_id] = filled
                self._take_files(plan_id, reservation, size)
            return digest

    def _snapshot(self, plan_id):
        # Store entries are replaced, never edited. Keep the original for the final identity check.
        with self._changed:
            self._expire_files()
            plan = self._require(plan_id)
            self._raise_terminal(plan)
            return plan, self._file_sessions.get(plan_id)

    def _check_current(self, plan, session):
        current = self._require(plan.plan_id)
        self._raise_terminal(current)
        if current is not plan:
            raise ApprovalError("The approval does not match the preview.")
        if session is not None and not session.cookie:
            raise AttachmentSessionEnded()

    def _take_files(self, pid, reservation, size):
        if size:
            self._held_files[pid] = self._held_files.get(pid, 0) + size
            reservation.size -= size
            del self._file_sessions[pid]

    @staticmethod
    def _filled(plan, session, files, reservation):
        """Build a private candidate without holding a store or connection lock."""
        indices = page_slots(plan)
        if (plan.state != "pending" or not indices or not isinstance(files, dict)
                or set(indices) != files.keys()
                or any(type(i) is not int or not isinstance(f, attachments.AttachedFile)
                       or not (isinstance(f.data, bytes) or
                               isinstance(f.data, memoryview) and f.data.readonly and f.data.format == "B")
                       or not isinstance(f.name, str)
                       or not f.size for i, f in files.items())):
            raise AttachmentError()
        if session is None or not session.cookie:
            raise AttachmentSessionEnded()
        files = {i: f.picked() for i, f in files.items()}
        if any(not f.stored_name for f in files.values()):
            raise AttachmentError()
        slots = deepcopy(plan.payload["attach"])
        raw = sum(s["size"] or 0 for s in slots) + sum(f.size for f in files.values())
        if len(slots) > attachments.MAX_FILES or raw > attachments.MAX_PLAN_BYTES:
            raise AttachmentLimit()
        preview = json.loads(plan.envelope.preview)
        for i, f in files.items():
            preview["attachments"][i].update(file_name=f.stored_name, size=f.size, kb=f.kb)
        if attachments.duplicate_slots(preview["attachments"]):
            raise DuplicateAttachment()
        if slots[0]["register"] in attachments.LINK_REGISTERS:
            size = 0
            for i, f in files.items():
                empty = attachments.AttachedFile(f.name, b"")
                wrapper = file_triple(session, slots[i], empty, allow_login=False)[2]
                size += len(wrapper) + attachments.base64_size(f.size)
        else:
            size = sum(attachments.upload_size(f) for f in files.values())
        reservation.reserve(size)
        writes = list(plan.envelope.writes)
        start = len(writes) - len(slots)
        for i in indices:
            slot, f = slots[i], files[i]
            triple = file_triple(session, slot, f, allow_login=False)
            if writes[start + i] != (*triple[:2], f"pending-file-slot:{i}"):
                raise ApprovalError("The upload does not match the preview.")
            writes[start + i] = triple
            slot.update(size=f.size, sha256=f.sha256)
        envelope = replace(plan.envelope, writes=tuple(writes), preview=json.dumps(
            preview, sort_keys=True, ensure_ascii=False, separators=(",", ":")))
        return replace(plan, envelope=envelope, payload=dict(plan.payload, attach=slots)), size

    def _check_owner(self, plan_id):
        current = self.get(plan_id)
        if current is not None and current.state == "pending":
            owner = self.owner_state(current)
            if owner is None:
                raise OwnerUnknown("The connector settings could not be read; nothing changed.")
            if owner is False:
                raise ConnectionChanged("This preview belongs to another Books connection.")

    def approve(self, plan_id, digest: str, acknowledged: bool = False, *, via: Optional[str] = None,
                unfinished_marker: str | None = None, files=None, reservation=None,
                guard=nullcontext, decision=None) -> None:
        self._check_owner(plan_id)
        plan, session = self._snapshot(plan_id)
        if plan.state == "executing":
            raise InProgress("This plan is executing.")
        if digest != plan.envelope.digest():
            raise ApprovalError("The approval does not match the preview.")
        if via == "chat" and plan.payload.get("auto_send"):
            raise ApprovalError("Choose on the approval page.")
        if plan.envelope.operation == "decide":
            if (via == "chat" or decision not in DECISIONS or len(plan.envelope.writes) != 2
                    or plan.payload.get("approval") != "decide"):
                raise ApprovalError("Choose on the approval page.")
        elif decision is not None:
            raise ApprovalError("Unexpected decision.")
        if plan.envelope.needs_ack and acknowledged is not True:
            raise ApprovalError("Acknowledge the ledger or stock warning first.")
        if via == "chat" and (files or any(s["route"] == "page"
                                           for s in plan.payload.get("attach", ()))):
            raise ApprovalError("Choose the files on the approval page.")
        if page_slots(plan) and not files:
            raise AttachmentError()
        with (UploadReservation() if reservation is None else nullcontext(reservation)) as budget:
            candidate, size = (self._filled(plan, session, files, budget) if files else (plan, 0))
            # The submitted digest covers the original preview. Checking its exact store entry
            # again binds this POST to it, even if another click completed during preparation.
            with guard(), self._changed:
                if not plan.payload.get("attach"):
                    current = self._require(plan_id)
                    if (current.state in ("approved", "executing")
                            and current.envelope is plan.envelope):
                        # The same immutable envelope won the page/chat race. Keep its
                        # original approval ID, method and expiry.
                        return
                self._check_current(plan, session)
                if plan.state == "approved":
                    return  # A repeated click must not renew an approval's lifetime.
                if decision is not None:
                    candidate = replace(candidate, _decision=decision)
                self._approve_plan(candidate, via, unfinished_marker)
                self._take_files(plan_id, budget, size)
                self._changed.notify_all()

    def _approve_plan(self, plan, via, unfinished_marker):
        approved = replace(
            plan, state="approved", _approved_at=self._clock(),
            _approved_wall=self._wall(), _approval_id="ap_" + secrets.token_urlsafe(12),
            _via=via)
        self._before_approval(plan, unfinished_marker)
        self._plans[plan.plan_id] = approved

    def _before_approval(self, plan: Plan, unfinished_marker: str | None) -> None:
        """A local store may require an additional acknowledgement before approving."""

    def unfinished_marker(self, plan: Plan) -> unfinished_write.Marker | None:
        return None

    def decline(self, plan_id) -> None:
        with self._changed:
            plan = self._require(plan_id)
            if plan.state == "declined":
                return
            self._raise_terminal(plan)
            if plan.state == "executing":
                raise InProgress("This plan is executing; it cannot be cancelled.")
            self._close(plan, "declined")

    def begin(self, plan_id) -> Approved:
        with self._changed:
            plan = self._require(plan_id)
            self._raise_terminal(plan)
            if plan.state == "executing":
                raise InProgress("This plan is already executing.")
            if plan.state != "approved":
                raise NotApproved("This plan has not been approved.")
            self._may_begin()
            deadline = (self._clock() + DESKTOP_CALL_BUDGET_SECONDS
                        if plan.payload.get("attach") else None)
            approved = Approved(
                envelope=deepcopy(plan.envelope), plan_id=plan_id,
                approval_id=plan._approval_id, waited_s=plan._approved_at - plan._created_at,
                _key=_APPROVED_KEY, _store=self, _upload_deadline=deadline)
            self._plans[plan_id] = replace(plan, state="executing")
            self._changed.notify_all()
            return approved

    def finish(self, approved: Approved, outcome: dict) -> None:
        """Only the holder of the Approved that ``begin`` returned can finish the plan."""
        if not isinstance(approved, Approved) or approved._store is not self:
            raise NotApproved("Only the approval returned by begin can finish a plan.")
        with self._changed:
            plan = self._require(approved.plan_id)
            self._raise_terminal(plan)
            if plan.state != "executing":
                raise NotApproved("Only an executing plan can finish.")
            if plan._approval_id != approved.approval_id:
                raise NotApproved("This approval does not belong to the executing plan.")
            self._retire(self._done_plan(plan, deepcopy(outcome)))
            self._after_finish(plan, outcome)
            self._changed.notify_all()

    def _done_plan(self, plan: Plan, outcome: dict) -> Plan | DonePlan:
        """Called with the lock held: what a finished plan keeps (hosted: the outcome only)."""
        return replace(plan, state="done", outcome=outcome)

    def _after_finish(self, plan: Plan, outcome: dict) -> None:
        """A local store may release write evidence after saving the outcome."""

    def wait(self, plan_id, seconds: float) -> str:
        # Waiting needs a real timeout even when tests hold the injected clock still.
        until = time.monotonic() + max(0, seconds)
        with self._changed:
            while True:
                plan = self._require(plan_id)
                if plan.state != "pending":
                    return plan.state
                remaining = until - time.monotonic()
                if remaining <= 0:
                    return "pending"
                self._changed.wait(timeout=max(0, min(remaining, self._seconds_left(plan))))

    def pending(self) -> list:
        with self._changed:
            return [deepcopy(plan) for pid in list(self._plans)
                    if (plan := self._require(pid)).state == "pending"]

    def active(self) -> list:
        """Snapshots that still need the approval server, including an in-flight write."""
        with self._changed:
            return [deepcopy(plan) for pid in list(self._plans)
                    if (plan := self._require(pid)).state in ("pending", "approved", "executing")]

    def _live(self, approved: Approved) -> bool:
        # The plan and approval deadlines were enforced at ``begin``. A timer that cut a
        # running batch would leave writes 1..k sent and k+1.. refused: a half-written batch,
        # worse than finishing it. Only uploads have a separate deadline from ``begin``.
        # MAX_WRITES bounds the batch, and the executors re-check connection,
        # consent and Books build before every record (``server._execution_check``, Task 14).
        with self._changed:
            plan = self._plans.get(approved.plan_id)
            return (plan is not None and plan.state == "executing"
                    and plan._approval_id == approved.approval_id)

    def upload_uncertain(self, key: bytes, *, listed=False) -> str | dict | None:
        """A later slot or plan may see a stale list after a lost upload reply."""
        with self._lock:
            deadline = self._uncertain_uploads.get(key)
            if deadline is None:
                return None
            remaining = deadline - self._clock()
            if listed or remaining <= 0:
                del self._uncertain_uploads[key]
                return None
            if self.uncertain_seconds is None:
                return "An earlier upload is still unconfirmed. Check in Excellent Books."
            retry = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime(self._wall() + remaining))
            return preview_texts.message("attach_uncertain", time=retry)

    def remember_upload(self, key: bytes) -> None:
        with self._lock:
            now = self._clock()
            if self.uncertain_seconds is not None:
                self._uncertain_uploads = {k: t for k, t in self._uncertain_uploads.items() if t > now}
            self._uncertain_uploads[key] = now + (self.uncertain_seconds or float("inf"))

    def _identity_matches(self, approved: Approved, identity: tuple) -> bool:
        if not isinstance(approved, Approved) or approved._store is not self:
            return False
        with self._changed:
            plan = self._plans.get(approved.plan_id)
            return (isinstance(plan, Plan) and plan._approval_id == approved.approval_id
                    and identity == (plan.envelope.server, plan.envelope.company,
                                     plan.envelope.books_user))

    def _confirm_created(self, approved: Approved, record_id: str) -> bool:
        """Called once by the record executor after read-back, before the first file."""
        with self._changed:
            plan = self._plans.get(approved.plan_id)
            if (not isinstance(plan, Plan) or plan.state != "executing"
                    or plan._approval_id != approved.approval_id or approved._store is not self
                    or plan.envelope.kind != "record_change" or plan.payload.get("record_id") != ""
                    or plan.envelope.operation not in ("create", "approve")
                    or plan._created_id is not None or not record_id or record_id == "{created}"):
                return False
            slots = plan.payload.get("attach")
            if (not slots or not plan._next_write
                    or plan._next_write != len(plan.envelope.writes) - len(slots)
                    or any(w[0] != "POST" for w in plan.envelope.writes[:plan._next_write])
                    or any(s["record_id"] not in (None, record_id) for s in slots)):
                return False
            self._plans[plan.plan_id] = replace(plan, _created_id=record_id)
            return True

    def _created_upload_id(self, approved: Approved) -> Optional[str]:
        with self._changed:
            plan = self._plans.get(approved.plan_id)
            if (isinstance(plan, Plan) and plan._approval_id == approved.approval_id
                    and plan._created_id and plan.payload["attach"][0]["record_id"] is None):
                return plan._created_id
            return None

    def peek_next(self, approved: Approved, method: str, path: str, body: str) -> bool:
        if not isinstance(approved, Approved) or approved._store is not self:
            return False
        with self._changed:
            return self._is_next(self._plans.get(approved.plan_id), approved,
                                 (method, path, body), peeking=True)

    @staticmethod
    def _is_next(plan, approved: Approved, triple: tuple, *, peeking=False, skipping=False,
                 created_id=None) -> bool:
        """Called with the lock held."""
        if (plan is None or plan.state != "executing" or plan._approval_id != approved.approval_id
                or plan._next_write >= len(plan.envelope.writes)):
            return False
        if plan.envelope.operation == "decide":
            # Alternatives, never a sequence. Even skip_next cannot advance to the other wire.
            return (not skipping and plan._next_write == 0 and plan._decision in DECISIONS
                    and triple == plan.envelope.writes[DECISIONS.index(plan._decision)])
        expected = plan.envelope.writes[plan._next_write]
        if skipping:
            return triple == expected
        method, path, body = expected
        slots = plan.payload.get("attach", ())
        index = plan._next_write - (len(plan.envelope.writes) - len(slots))
        if index >= 0 and plan.envelope.kind == "record_change" and plan.payload.get("record_id") == "":
            if not plan._created_id:
                return False
            if slots[index]["record_id"] is None:
                if method != "POST" or (not peeking and created_id != plan._created_id):
                    return False
                if slots[index]["register"] == "ExpVc":
                    company = plan.envelope.company
                    if not path.endswith("/api/" + quote(company, safe="") + "/Attach2Vc"):
                        return False
                    filled = created_link_body(body, company, plan._created_id)
                    return filled is not None and triple == (method, path, filled)
                if path.count(_CREATED_TARGET) != 1 or path.count("{created}") != 1:
                    return False
                return triple == (method, path.replace("{created}", quote(plan._created_id, safe="")), body)
        return created_id is None and "{created}" not in path and triple == expected

    def take_next(self, approved: Approved, method: str, path: str, body: str, *, cfg=None) -> bool:
        return self._consume_next(approved, method, path, body, sending=True, cfg=cfg)

    def skip_next(self, approved: Approved, method: str, path: str, body: str) -> bool:
        # Skipping is terminal, exactly like sending: neither entry can be replayed.
        return self._consume_next(approved, method, path, body)

    def _consume_next(self, approved: Approved, method: str, path: str, body: str,
                      *, sending=False, cfg=None, created_id=None) -> bool:
        if not isinstance(approved, Approved) or approved._store is not self:
            return False
        with self._changed:
            plan = self._plans.get(approved.plan_id)
            if not self._is_next(plan, approved, (method, path, body), skipping=not sending,
                                 created_id=created_id):
                return False
            if sending:
                # Preparing a large upload or checking policy can use the time left after dedupe.
                # A late upload can still be skipped and the record result can still be finished.
                upload = plan._next_write >= len(plan.envelope.writes) - len(plan.payload.get("attach", ()))
                if upload:
                    approved.check_upload_window()
                self._before_send(plan, cfg)
                if upload:
                    approved.check_upload_window()  # The local marker includes an fsync.
            self._plans[plan.plan_id] = replace(plan, _next_write=plan._next_write + 1)
            return True

    def _before_send(self, plan: Plan, cfg) -> None:
        """A local store may record write evidence before handing out the first send."""


class LocalPlanStore(PlanStore):
    """The plugin and ZIP store. Hosted plans keep their own write audit."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._writing = {}

    def unfinished_marker(self, plan: Plan) -> unfinished_write.Marker | None:
        return unfinished_write.read(plan.payload["connection"])

    def _before_approval(self, plan: Plan, unfinished_marker: str | None) -> None:
        try:
            if not unfinished_write.acknowledge(plan.payload["connection"], unfinished_marker):
                raise UnfinishedWriteCheckRequired()
        except (OSError, ValueError) as exc:
            raise UnfinishedWriteUnavailable() from exc

    def _before_send(self, plan: Plan, cfg) -> None:
        from .erp import WritePolicyRefused

        if plan.plan_id in self._writing:
            return
        try:
            self._writing[plan.plan_id] = unfinished_write.begin(plan, cfg)
        except unfinished_write.WriteInProgress as exc:
            raise WritePolicyRefused("Another write is in progress for this Books connection. "
                                     "Nothing was sent.") from exc
        except (OSError, ValueError) as exc:
            raise WritePolicyRefused("The unfinished-write marker could not be saved. "
                                     "Nothing was sent.") from exc

    def finish_unverified(self, approved: Approved, note: str) -> None:
        """Retire the approval after both outcome saves fail and keep its recovery marker."""
        with self._changed:
            plan = self._plans.get(approved.plan_id)
            if (approved._store is self and plan is not None and plan.state == "executing"
                    and plan._approval_id == approved.approval_id):
                outcome = {"status": "unverified", "note": note}
                if plan._via == "chat":
                    outcome["via"] = plan._via
                self._retire(replace(plan, state="done", outcome=outcome))
                self._after_finish(plan, outcome)
                self._changed.notify_all()

    def _after_finish(self, plan: Plan, outcome: dict) -> None:
        writing = self._writing.pop(plan.plan_id, None)
        if writing is not None:
            path, lock = writing
            try:
                try:
                    if unfinished_write.verified(plan, outcome):
                        path.unlink(missing_ok=True)
                finally:
                    unfinished_write.release_lock(lock)
            except (OSError, TypeError):
                # Keeping the marker is safe. The plan has already reached its stored outcome.
                pass


def open_in_browser(url: str) -> bool:
    """Start the platform browser. Never echo the bootstrap capability or use a shell.

    No standard stream is shared with the browser: a stdio connector speaks on stdin/stdout, and
    a console browser that inherited them (Python's webbrowser can pick lynx or w3m on a Linux
    terminal) would corrupt it while the caller holds the dispatch lock (review Task 13 NIT 7).
    Use only desktop session settings in the child environment to keep connector credentials
    out of the launcher and any browser it starts."""
    desktop_keys = (
        "PATH", "HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "TMPDIR", "TMP", "TEMP",
        "DISPLAY", "WAYLAND_DISPLAY", "XAUTHORITY", "DBUS_SESSION_BUS_ADDRESS",
        "XDG_RUNTIME_DIR", "XDG_CURRENT_DESKTOP", "XDG_SESSION_TYPE", "DESKTOP_SESSION",
        "XDG_CONFIG_HOME", "XDG_CONFIG_DIRS", "XDG_DATA_HOME", "XDG_DATA_DIRS",
        "SYSTEMROOT", "WINDIR", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "PROGRAMDATA",
    )
    env = {name: os.environ[name] for name in desktop_keys if name in os.environ}
    quiet = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL,
             "stderr": subprocess.DEVNULL}
    try:
        if sys.platform == "win32":
            # ShellExecute sees the environment of this child, which contains no Books login.
            command = [sys.executable, "-IS", "-c", "import os, sys\nos.startfile(sys.argv[1])", url]
            quiet["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        else:
            command = ["/usr/bin/open" if sys.platform == "darwin" else "xdg-open", url]
        child = subprocess.Popen(command, env=env, start_new_session=sys.platform != "win32", **quiet)
        if sys.platform == "win32":
            # The helper exits as soon as ShellExecute returns; a nonzero code is a launch that
            # failed (no default browser): say no_browser, not opened (Task 34 review SHOULD 1).
            try:
                return child.wait(timeout=LAUNCH_WAIT_SECONDS) == 0
            except subprocess.TimeoutExpired:
                return True
        return True
    except OSError:
        return False


LAUNCH_WAIT_SECONDS = 5
CONNECTION_CHANGED = "connection_changed"      # an Approvals request state


class Approvals:
    """Serialize browser dispatch, reserving at most three pending windows INCLUDING queued ones.

    There is no approval route here. Only the injected launcher sees a bootstrap URL;
    return values carry states only. Unknown/evicted ids raise NotApproved, like PlanStore.wait.
    """

    def __init__(self, store, page, launch=open_in_browser, clock=time.monotonic):
        self.store = store
        self.page = page
        self._launch = launch
        self._clock = clock
        self._lock = threading.Lock()
        # Insertion order is the dispatch queue; failed launches do not reserve a window.
        self._requests = {}
        self._last_launch = None
        self._settings_launch = None    # clock of the last settings window (plugin)

    def ask_settings(self) -> str:
        """Open the plugin's Connect Excellent Books page in the person's own browser; return a
        status word only ("opened", "already_open", "no_browser"), never its address (design
        2026-11-23, Review change 2). Every call is an intentional request (open_settings, or the
        first Books call while unconfigured), so it opens again even while an earlier page may be
        loaded (its tab may be closed); only the short launch gap coalesces parallel calls."""
        with self._lock:
            now = self._clock()
            last = self._settings_launch
            if last is not None and now - last < LAUNCH_GAP_SECONDS:
                return "already_open"
            url = None
            try:
                url = self.page.settings_bootstrap_url()
                if self._launch(url):
                    self._settings_launch = max(now, self._clock())
                    return "opened"
            except Exception:
                # The launcher may put the secret URL in an exception.
                pass
            if url is not None:
                self.page.discard_settings_bootstrap(url)
            return "no_browser"

    def _plan(self, plan_id):
        plan = self.store.get(plan_id)
        if plan is None:
            raise NotApproved("Unknown or evicted plan; make a new preview.")
        return plan

    def _prune(self):
        # Called with our lock held; never retain evicted or terminal requests indefinitely.
        for pid in list(self._requests):
            plan = self.store.get(pid)
            if plan is None or plan.state != "pending":
                del self._requests[pid]

    def _requeue_unseen(self):
        # Called with our lock held. A window that was closed, or opened behind others and never
        # seen, would answer already_open until its plan expired and keep a slot (review Task 13
        # S2): once its bootstrap expired unused it goes back in the queue, keeping its place and
        # its slot, and _dispatch relaunches it (at most one window per LAUNCH_GAP_SECONDS).
        for pid, state in self._requests.items():
            if state == "opened" and self.page.unopened(pid):
                self._requests[pid] = "queued"

    def _dispatch(self):
        # Called with our lock held, including through launch, so worker threads cannot race.
        self._requeue_unseen()
        now = self._clock()
        if self._last_launch is not None and now - self._last_launch < LAUNCH_GAP_SECONDS:
            return
        # The first queued plan that may still open; one dropped on the way does not cost the
        # next one a wait slice (blind judge of 3485c9a, NIT).
        for pid in [pid for pid, state in self._requests.items() if state == "queued"]:
            # Recheck after queueing: an expired/declined/evicted preview must never be launched.
            plan = self.store.get(pid)
            if plan is None or plan.state != "pending":
                del self._requests[pid]
                continue
            owner = self.store.owner_state(plan)
            if owner is None:
                # The settings could not be read just now: not opened yet, still queued (Astra
                # recheck of ddce18b, regression).
                continue
            if owner is False:
                # Queued for a connection the settings no longer name: never opened (Astra
                # recheck of the slice 2 fix, MUST 3). Asking again after a switch back queues it
                # again.
                self._requests[pid] = CONNECTION_CHANGED
                continue
            break
        else:
            return
        try:
            started = bool(self._launch(self.page.bootstrap_url(pid)))
        except Exception:
            # An OS/custom launcher exception may include the capability. Never expose it.
            started = False
        # Measure from dispatch completion as well, so a slow launcher cannot bunch windows.
        self._last_launch = max(now, self._clock())
        self._requests[pid] = "opened" if started else "no_browser"

    def request(self, plan_id) -> str:
        with self._lock:
            plan = self._plan(plan_id)
            self._prune()
            self._requeue_unseen()
            before = self._requests.get(plan_id)
            used = sum(s in ("opened", "queued") for s in self._requests.values())
            if plan.state != "pending":
                result = plan.state
            elif before == "opened":
                result = "already_open"
            elif before in (None, "no_browser", CONNECTION_CHANGED) and used >= MAX_OPEN_WINDOWS:
                # A plan asked again after its connection came back takes a window like a new
                # one (blind judge of 3485c9a, NIT).
                result = "too_many"
            else:
                # New, still queued, or asked again after no browser started: try (again).
                self._requests[plan_id] = "queued"
                self._dispatch()
                result = self._requests.get(plan_id, self._plan(plan_id).state)
        if result not in ("opened", "already_open", "queued", "too_many"):
            self.page.stop_if_idle()
        return result

    def wait(self, plan_id, seconds=WAIT_SECONDS) -> str:
        # A frozen injected launch clock must never extend the worker's real-time budget.
        until = time.monotonic() + max(0, seconds)
        while True:
            with self._lock:
                plan = self._plan(plan_id)
                self._prune()
                if plan.state != "pending":
                    result = plan.state
                elif plan_id not in self._requests:
                    # Never requested (or refused as too_many): no window will come, so do not
                    # hold a worker thread for the whole wait (review Task 13 S4).
                    result = "pending"
                else:
                    self._dispatch()
                    result = self._requests.get(plan_id)
                    if result not in ("no_browser", CONNECTION_CHANGED):
                        result = None
            if result is not None:
                self.page.stop_if_idle()
                return result
            remaining = until - time.monotonic()
            if remaining <= 0:
                self.page.stop_if_idle()
                return self._plan(plan_id).state
            # Reuse the store's condition and dual-clock expiry; never hold our lock waiting.
            self.store.wait(plan_id, min(remaining, _WAIT_SLICE_SECONDS))
