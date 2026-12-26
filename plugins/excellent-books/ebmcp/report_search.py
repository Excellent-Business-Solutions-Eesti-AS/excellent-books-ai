"""Find reports and registers in the signed catalogue already held by this connector."""

# Ported from excellent-knowledge-mcp-server/books/books_catalog.py at 2c1e491.
# Follow-up: Knowledge should import this copy so both connectors share one search.

from __future__ import annotations

import json
import re
from threading import Lock

from . import comparisons, remote_catalog, reports

_WORD = re.compile(r"\w+", re.UNICODE)
_TARGET = re.compile(r"(?:→|->)\s*([A-Za-z0-9_]+/[a-z0-9-]+|REST\b.*)$")
_MIN_STEM = 4           # "line" must reach "lines"; three letters would match far too much
_WEAK = 0.55            # below this the top match gets a hint instead of confidence
_ROUTING = 0.5          # a not_for line must clearly match before it moves anything
_ROUTE_TO = 1.5         # routing nudges; it must never outweigh answering the question
_ROUTE_AWAY = 2.0
_HAND_OVER = 2.0        # a refused match below this is noise, not a question to hand over
RUN_CARDS = 2           # the top runnable reports carry what running them needs

_STOPWORDS = frozenset("""
a an and are as at be by do does did for from give had has have how i in is it its me my of on
or our show tell that the their them there these this to us was we were what when which who why
with you your
ja ning või kas kui see selle seda need on oli ei mis kes kus palju mul meil meie oma
""".split())


# What customers ask about that Excellent Books does not have.
NOT_IN_BOOKS = [
    {"words": ("opportunit", "müügivõimalus", "pipeline", "müügitoru", "müügitsük"),
     "say": ("Excellent Books has no sales-opportunities register. A sales pipeline is usually "
             "kept as Activities with the Company Workflow view (in Estonian Töövoo vaade, the "
             "müügitoru — https://www.excellent.ee/kasutajatugi/muugitoru-ehk-muugitsukli-"
             "ulevaate-seadistamine/). Answer the rest of the question and say this part plainly; "
             "do not look further for an opportunities register.")},
    {"words": ("payroll", "salary", "salaries", "wages", "payslip", "palga", "palgad", "töötasu"),
     "say": ("HR and payroll are not available through this connector. Say so and point the person to "
             "Excellent Books itself.")},
]

# Short questions where words shared with other entries outweigh the right one. A ready answer still goes before these.
_INVOICE_NUMBER = r"(?:no\.? |nr\.? |number )?(?=[\w/-]*\d)[\w/-]+"
_FIRST = (
    ("SO/outstanding-orders",
     r"^\W*(?:(?:show|list|give)(?: me| us)? |what are )?(?:all |the |our )*(?:open|outstanding) sales orders\W*$|"
     r"^\W*(?:(?:näita|loetle) )?(?:mulle |meile |kõi(?:k|ki) |meie )*(?:avatud|täitmata) müügitellimus(?:i|ed|te nimekir\w*)\W*$"),
    ("IPVc", r"\bwhen (?:was|did)\b(?!.*\b(?:purchase|supplier|vendor|we|our)\b).*\binvoice " + _INVOICE_NUMBER + r"\b.*\bpaid\b|"
             r"\bmillal\b(?!.*\b(?:tarnija\w*|me|meie)\b).*\b(?:müügi)?arve " + _INVOICE_NUMBER + r" (?:tasu(?:ti|tud|s)|maks(?:ti|tud|is)|laekus)\b"),
    ("VIVc", r"^\W*(?:is|was) (?:(?:the )?(?:purchase |supplier )?invoice )?" + _INVOICE_NUMBER + r" already (?:entered|registered|in books)\b|"
             r"^\W*kas (?:(?:ostu|tarnija )?arve )?" + _INVOICE_NUMBER + r" on juba (?:sisestatud|registreeritud|booksis)\b"),
    ("ERVc", r"\b(?:last|latest|newest) (?!vat\b|tax\b)(?:[a-z]{3}|\w+ (?:dollar|krona|krone|zloty|pound)) (?:exchange )?rate\b(?! (?:change|difference))"),
)

_ELSEWHERE = "For questions about how Excellent Books works, use the optional Excellent Knowledge connector if available."
_MODULES = ("Nominal Ledger answers account-level questions; sales by customer or item live in "
            "the Sales Ledger module.")


_ROUTE_CALL = re.compile(r'find_records\(register="(\w+)", sort="(\w+)"(?:, range="([\w:-]*)")?\)')
_INDEXES = {}
_INDEX_LOCK = Lock()


def index(catalogue: remote_catalog.Catalogue) -> list:
    """Cache term and routing data by version and signed digest. Gate decisions stay per call."""
    key = catalogue.version, catalogue.sha256
    with _INDEX_LOCK:
        if key not in _INDEXES:
            if len(_INDEXES) >= remote_catalog.KEEP:
                _INDEXES.pop(next(iter(_INDEXES)))
            _INDEXES[key] = _build_index(catalogue)
        return _INDEXES[key]


def _build_index(catalogue: remote_catalog.Catalogue) -> list:
    rows = []
    for rid, doc in sorted((catalogue.reports | comparisons.ENTRIES).items()):
        try:
            last = doc.get("last_run") or {}
            timed_out = last.get("ok") is False and "timeouterror" in str(last.get("error", "")).lower()
            rows.append(_index_row(rid, doc, module=doc.get("module"), status=doc.get("status"),
                                   replaced_by=doc.get("replaced_by"),
                                   seconds=(doc.get("verified") or {}).get("seconds"),
                                   timed_out_at=last.get("timeout") if timed_out else None))
        except (AttributeError, TypeError, ValueError):
            continue
    for name, entry in sorted(catalogue.registers.items()):
        try:
            examples = (entry.get("measured") or {}).get("examples") or []
            seconds = max((e["seconds"] for e in examples if e.get("seconds") is not None), default=None)
            rows.append(_index_row(name, entry, kind="register", status=entry.get("status") or "described",
                                   keys=sorted(entry.get("keys") or {}), route_sort=entry.get("route_sort"),
                                   route_call=entry.get("route_call"), cost_note=entry.get("typical_cost"),
                                   seconds=seconds))
        except (AttributeError, TypeError, ValueError):
            continue
    return rows


def _index_row(row_id: str, entry: dict, **fields) -> dict:
    title = entry.get("title")
    if not isinstance(title, dict) or not title or any(not isinstance(t, str) for t in title.values()):
        raise ValueError("invalid title")
    for key in ("answers", "answers_et", "not_for", "pitfalls", "country_words"):
        lines = entry.get(key, [] if key != "answers" else None)
        allowed = (str, dict) if key == "not_for" else str
        if not isinstance(lines, list) or any(not isinstance(line, allowed) for line in lines):
            raise ValueError(key)
    country_words = tuple(entry.get("country_words", ()))
    if any(not _WORD.fullmatch(word) or word != word.casefold() for word in country_words):
        raise ValueError("country_words")
    for key in ("module", "replaced_by", "route_call", "route_sort", "cost_note", "status"):
        if not isinstance(fields.get(key), (str, type(None))):
            raise ValueError(key)
    for key in ("seconds", "timed_out_at"):
        if not isinstance(fields.get(key), (int, float, type(None))):
            raise ValueError(key)
    for field in (entry.get("spec") or {}).values():
        if any(not isinstance(field.get(key), (str, type(None))) for key in ("type", "label")):
            raise ValueError("invalid spec field")
    answers = [(text, _tokens(text)) for lang in ("answers", "answers_et")
               for text in (entry.get(lang) or [])]
    routes = [_split_not_for(item) for item in (entry.get("not_for") or [])]
    return {"id": row_id, "title": title, "title_words": _tokens(" ".join(title.values())),
            "answers": answers, "answer_words": set().union(*(words for _, words in answers)),
            "routing": [(_tokens(text), target) for text, target in routes],
            "country_words": country_words, **fields}


def not_in_books(*texts) -> list:
    text = " ".join(str(t or "") for t in texts).casefold()
    return [entry["say"] for entry in NOT_IN_BOOKS
            if any(re.search(r"\b" + word, text) for word in entry["words"])]


def rank(catalogue: remote_catalog.Catalogue, question: str, module: str, keywords: str) -> tuple:
    """Rank catalogue matches before checking the caller's Books connection."""
    rows = index(catalogue)
    # Hidden reports still route questions to other reports through not_for.
    words = _WORD.findall(((question or "") + " " + (keywords or "")).casefold())
    module_code = module.casefold().removeprefix("mod")
    eligible = {r["id"]: r for r in rows
                if (not module_code or r.get("kind") == "register"
                    or (r.get("module") or "").casefold().removeprefix("mod") == module_code)
                and (r["id"] not in comparisons.ENTRIES or comparisons.matches(r["id"], question, keywords))
                and (not r["country_words"] or any(word.startswith(r["country_words"]) for word in words))}
    phrasings = [_tokens(question)]
    extra = _tokens(keywords)
    if extra and extra != phrasings[0]:
        phrasings.append(extra)

    best: dict = {}
    for wanted in phrasings:
        for row_id, score in _scores(rows, wanted).items():
            if row_id not in best or score > best[row_id][0]:
                best[row_id] = (score, wanted)

    first = next((rid for text in (question, keywords) for rid, asked in _FIRST
                  if rid in eligible and re.search(asked, (text or "").casefold())), None)
    if (own := comparisons.own_words(question, keywords)) in eligible:
        first, best[own] = own, (max(score for score, _ in best.values()) or 1.0, best[own][1])
    elif first and not any(best[row_id][0] > 0 for row_id in comparisons.ENTRIES.keys() & eligible.keys()):
        best[first] = max(best[row_id][0] for row_id in eligible) or 1.0, best[first][1]
    else:
        first = None

    scored = [(row, *best[row_id]) for row_id, row in eligible.items() if best[row_id][0] > 0]
    scored.sort(key=lambda t: (t[0]["id"] != first, -t[1], -_precision(t[0], t[2]), t[0]["id"]))
    return scored, eligible


def search(catalogue: remote_catalog.Catalogue, ranked: tuple, question: str, module: str,
           limit: int, keywords: str, report_refusal, register_refusal, *, company=None) -> dict:
    """Apply the caller's refusals, then add cards for the first two runnable reports."""
    scored, eligible = ranked
    refusals = {}

    def refusal(row):
        row_id = row["id"]
        if row_id not in refusals:
            if row.get("kind") == "register":
                refusals[row_id] = register_refusal(row_id) or _unverified_register(row)
            else:
                refusals[row_id] = report_refusal(comparisons.ENTRIES.get(row_id) or catalogue.reports[row_id])
        return refusals[row_id]

    scored = _hand_over(scored, eligible, refusal)
    if scored and refusal(scored[0][0]):
        runnable_at = next((i for i, (row, _, _) in enumerate(scored) if not refusal(row)), None)
        if runnable_at is not None:
            scored = list(scored)
            scored.insert(0, scored.pop(runnable_at))

    matches = [_match(row, score, wanted, refusal(row), company) for row, score, wanted in scored[:limit]]
    top = scored[0][1] if scored else 0.0
    result = {"matches": matches, "hint": _hint(matches, top, module)}
    absent = not_in_books(question, keywords)
    if absent:
        result["not_in_books"] = absent
    _with_run_cards(matches, catalogue)
    for match in matches:
        if match["id"] == comparisons.postings.ID and "run" in match:
            match["run"]["example_spec"] = comparisons.postings.example(question or keywords, comparisons.date.today())
        if (match["id"] == comparisons.PAYMENTS and "run" in match
                and comparisons.unconfirmed_payments.suppliers(question, keywords)):
            match["run"]["example_spec"]["side"] = "suppliers"
    return result


def _hand_over(scored: list, eligible: dict, refusal) -> list:
    runnable_best = next((score for row, score, _ in scored if not refusal(row)), 0.0)
    for row, score, wanted in scored:
        if score < runnable_best or score < _HAND_OVER:
            break
        target = row.get("replaced_by")
        if not target or not refusal(row):
            continue
        stand_in = eligible.get(target)
        if stand_in is None or refusal(stand_in):
            return scored
        rest = [t for t in scored if t[0]["id"] != target]
        return [(dict(stand_in, stands_in_for=row["id"]), score, wanted)] + rest
    return scored


def _scores(rows: list, wanted: set) -> dict:
    base = {r["id"]: _score(r, wanted) for r in rows}
    known = set(base)
    away: dict = {}
    towards: dict = {}
    for row in rows:
        for words, target in row["routing"]:
            overlap = _overlap(wanted, words)
            if overlap < _ROUTING:
                continue
            away[row["id"]] = max(away.get(row["id"], 0.0), _ROUTE_AWAY * overlap)
            if target in known:
                towards[target] = max(towards.get(target, 0.0), _ROUTE_TO * overlap)
    return {i: base[i] - away.get(i, 0.0) + towards.get(i, 0.0) for i in base}


def _score(row: dict, wanted: set) -> float:
    best_line = max((_overlap(wanted, words) for _, words in row["answers"]), default=0.0)
    title = _overlap(wanted, row["title_words"])
    broad = _overlap(wanted, row["answer_words"])
    score = 3.0 * best_line + 2.0 * title + broad
    # A specific comparison phrase is stronger than a title-only catalogue hit.
    return score + 6 if row["id"] in comparisons.ENTRIES else score


def _precision(row: dict, wanted: set) -> float:
    available = row["title_words"] | row["answer_words"]
    if not wanted:
        return 0.0
    total = 0.0
    for token in wanted:
        best = 0.0
        for other in available:
            if other == token:
                best = 1.0
                break
            if (len(other) >= _MIN_STEM and len(token) >= _MIN_STEM
                    and (other.startswith(token) or token.startswith(other))):
                best = max(best, min(len(other), len(token)) / max(len(other), len(token)))
        total += best
    return total / len(wanted)


def _overlap(wanted: set, available: set) -> float:
    if not wanted:
        return 0.0
    return sum(1 for token in wanted if _present(token, available)) / len(wanted)


def _present(token: str, available: set) -> bool:
    if token in available:
        return True
    if len(token) < _MIN_STEM:
        return False
    return any(len(other) >= _MIN_STEM and (other.startswith(token) or token.startswith(other))
               for other in available)


def _tokens(text: str) -> set:
    return {w for w in (m.group(0).lower() for m in _WORD.finditer(text or ""))
            if len(w) > 1 and w not in _STOPWORDS}


def _split_not_for(item) -> tuple:
    if isinstance(item, dict):
        return str(item.get("question") or ""), str(item.get("use") or "").strip()
    match = _TARGET.search(str(item))
    if not match:
        return str(item), ""
    return str(item)[:match.start()], match.group(1).strip()


def _unverified_register(row: dict) -> str:
    if row.get("status") not in ("described", "reviewed", "runs", "no-spec-window"):
        return "this entry is not verified yet (status: %s)" % row.get("status")
    return ""


def _match(row: dict, score: float, wanted: set, refusal: str, company) -> dict:
    kind = row.get("kind", "report")
    call = _call(row, kind)
    if company is not None:
        call = call[:-1] + f", company={json.dumps(company)})"
    return {"id": row["id"], "kind": kind, "call": call, "title": dict(row["title"]),
            "module": row.get("module"), "status": row.get("status"),
            "runnable": not refusal, "score": round(score, 3), "why": _why(row, wanted, refusal),
            "cost": _cost(row)}


def _call(row: dict, kind: str) -> str:
    name = json.dumps(row["id"])
    if kind == "report":
        return f"run_report(id={name}, spec={{...}})"
    route = row.get("route_call") or ""
    if (match := _ROUTE_CALL.fullmatch(route)) and match[1] == row["id"]:
        return route
    keys = row["keys"]
    sort = json.dumps(row.get("route_sort") or (keys[0] if keys else "SerNr"))
    return f'find_records(register={name}, sort={sort}, range="from:to")'


def _cost(row: dict) -> str:
    note = row.get("cost_note")
    if note:
        return note
    limit = row.get("timed_out_at")
    if limit:
        return ("last run gave up after %g s without finishing — narrow it with the report's "
                "own filters before running it" % limit)
    seconds = row.get("seconds")
    if seconds is None:
        return ""
    if seconds >= 30:
        return "took %g s when last measured; narrow the period if you can" % seconds
    return "took %g s when last measured" % seconds


def _why(row: dict, wanted: set, refusal: str) -> str:
    if row.get("stands_in_for"):
        return ("answers this in place of %s, the closest match, which Excellent Books' AI tools "
                "do not run" % row["stands_in_for"])
    if refusal:
        return "matches your question, but " + refusal
    best, _ = max(row["answers"], key=lambda pair: _overlap(wanted, pair[1]), default=("", set()))
    return ("answers questions like: %s" % best) if best else "title matches your question"


def _hint(matches: list, best: float, module: str) -> str:
    if not matches:
        return "No report in this catalogue matches that. %s %s" % (_MODULES, _ELSEWHERE)
    if best < _WEAK:
        return ("None of these is a close match. %s%s %s"
                % (_MODULES, "" if module else " Naming a module narrows the search.", _ELSEWHERE))
    return ""


def example_spec(doc: dict) -> dict:
    return dict((doc.get("verified") or {}).get("spec") or {})


def run_card(doc: dict) -> dict:
    """Required fields, a spec that ran, and the other available settings."""
    spec = doc.get("spec") or {}
    other = reports.setting_labels(doc)
    required = {}
    for name, field in spec.items():
        if name not in other or not (isinstance(field, dict) and field.get("required")):
            continue
        meaning = str(field.get("meaning") or "").strip()
        parts = [field.get("type") or "", other.pop(name),
                 "" if meaning.lower().startswith("unverified") else reports._first_sentence(meaning)]
        required[name] = " — ".join(p for p in parts if p)
    card = {"required": required, "example_spec": example_spec(doc),
            "other_fields": other}
    if doc.get("run_hint"):
        card["hint"] = str(doc["run_hint"])
    return card


def _with_run_cards(matches: list, catalogue: remote_catalog.Catalogue) -> None:
    runnable = [match for match in matches if match["kind"] == "report" and match["runnable"]]
    for match in runnable[:RUN_CARDS]:
        match["run"] = run_card(comparisons.ENTRIES.get(match["id"]) or catalogue.reports[match["id"]])
