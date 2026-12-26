"""Which documents of a month look unusual before the VAT return is filed?

Design: docs/superpowers/specs/2026-12-25-1.0.88-design.md, part C. Not a VAT return and no tax advice. The rules hold for
every country: the rates and the accounts come from the company's own VAT codes.
"""
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from functools import partial
from typing import NamedTuple

from . import reports
from .comparison_texts import amount_text, say
from .late_entries import _DOCUMENTS, _kind
from .ledger_check import _base, _value
from .year_check import _active, _read, _show, _valid, time_limit

ID = "MCP/vat-check"
GROUPS = 30             # rows of the table: nobody works through 200
NUMBERS = 20            # document numbers in one cell
TOGETHER = 5            # more contacts with the same finding: one row for all of them
ENOUGH = 3              # fewer earlier invoices prove no habit
ROOM = 20_000           # documents of the earlier months, for one register
LEDGER_ROOM = 15_000    # with more invoices in the month its ledger is over the read limit
CHECKS = ("no_code", "ledger", "vat_account", "difference", "new_code", "sale_number", "purchase_number")   # by weight
_CENTS = Decimal("0.05")
_SIDES = {"IVVc": ("sales_invoice", "CustCode", "Addr0", "Sum4"), "VIVc": ("purchase_invoice", "VECode", "VEName", "PayVal")}
_HEAD = "TransDate SerNr OKFlag Invalid InvType ExportFlag VATNr CurncyCode ToRateB1 FrRate"
_FIELDS = {"IVVc": _HEAD + " CustCode Addr0 InclVAT Sum3 Sum4 TAX1Sum FrPrice", "VIVc": _HEAD + " VECode VEName VATVal CalcVATVal PayVal"}
_LINES = {"IVVc": "VATCode Sum stp ovst RvrsVATCode TaxTemplateCode", "VIVc": "VATCode Sum stp ovst TaxTemplateCode"}
_LEDGER_LINES = "AccNumber VATCode DebVal CredVal stp ovst"

_VAT = r"(vat|value added tax|käibemaks\w*|käibedeklaratsioon\w*|kmd|km[ -]?kood\w*)"
_CHECK = (r"(check\w*|right|correct\w*|errors?|mistakes?|wrong|unusual|problems?|ready|before (i |we )?(fil\w+|submit\w*|send\w*)|in order|ok|okay|"
          r"kontrolli\w*|õige\w*|korras|vead|vigu|vigane|viga|valesti|vale\w*|ebatavali\w*|enne (\w+ ){0,3}(esita\w*|saatmi\w*))")
_ASKED = rf"\b{_VAT}\b.*\b{_CHECK}\b|\b{_CHECK}\b.*\b{_VAT}\b"
_OTHER = (r"\b(how (much|do|to|can|should)|where (do|can|is)|why|after (we |i |the )?(\w+ ){0,3}(filed|filing)|since (we |i )?filed|"
          r"(vat|registration|kmkr|käibemaksukohustuslase) (reg\w* )?(no|numbers?|numbri\w*|number\w*)|kmkr\w*|"
          r"(invoice|order|quotation|arve\w*|tellimus\w*|pakkumi\w*) (no\.? ?|nr\.? ?)?\d+|settings?|rates?|clos(e|ing)|price\w*|items?|"
          r"kuidas|kus|miks|kui palju|palju|pärast (\w+ ){0,3}esita\w*|seadistus\w*|määr\w*|sulge\w*|hin(d|na|nad|nakir\w*)|artikli\w*|new year|uueks aastaks)\b")


class Hit(NamedTuple):
    check: str
    kind: str                   # the document, as in the answer about later entries
    contact: str
    name: str
    number: str
    day: str
    amount: Decimal | None      # in the base currency; None without a rate
    same: tuple = ()            # findings with the same words belong together
    vat: Decimal = Decimal(0)
    expected: Decimal = Decimal(0)


def matches(question, keywords):
    text, own = (f"{question or ''} {keywords or ''}".casefold(), (question or keywords or "").casefold())
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.vat." + key, **values)


def entry(make, rid):
    spec = {"month": dict(type="string", label=" / ".join(_text(lang, "spec.month") for lang in ("en", "et")))}
    doc = make(rid, "modNL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec.month"), value


def headings(language, spec):
    return [_text(language, "finding"), _text(language, "document"), _text(language, "numbers"), say(language, "cmp.late.count"),
            say(language, "cmp.late.date"), _text(language, "contact"), say(language, "cmp.column.customer_name"), _text(language, "sum"),
            _text(language, "details")]


def _month(spec, today):
    """The first and the last day. The last full month unless the person names one."""
    first = date.fromisoformat(spec["month"] + "-01") if "month" in spec else (today.replace(day=1) - timedelta(days=1)).replace(day=1)
    return first, (first + timedelta(days=31)).replace(day=1) - timedelta(days=1)


def check_spec(spec, language, today):
    try:
        if "month" in spec and not re.fullmatch(r"[0-9]{4}-[0-9]{2}", str(spec["month"])):
            raise ValueError
        good = _month(spec, today)[0] <= today
    except (ValueError, OverflowError, TypeError):
        good = False
    if not good:
        raise reports.SpecError(_text(language, "bad_month"))


def _earlier(first, count):
    """The first day of the comparison: 12 months back, or as many as a big company's documents allow. None: not one month."""
    months = min(12, ROOM // max(count, 1))
    year, month = divmod(first.year * 12 + first.month - 1 - months, 12)
    return date(year, month + 1, 1) if months and year > 0 else None


def _counts(head):
    return head.get("OKFlag") == "1" and head.get("Invalid") != "1"


def _rows(lines):
    return [r for r in lines if r.get("stp") == "1" and r.get("ovst", "0") in ("", "0")]


def _money(head, value, base):
    """In the base currency; a credit note is minus."""
    value = _base(value, head, base or head.get("CurncyCode", ""))
    return None if value is None else -value if head.get("InvType") == "3" else value


def _expected(head, lines, rates):
    """The VAT that the codes of a sales invoice give. None: the invoice has something that this sum does not know."""
    known = _rows(lines)
    if (head.get("InclVAT", "0") not in ("", "0", "1") or _value(head, "TAX1Sum") or _value(head, "FrPrice")
            or any(r.get("RvrsVATCode") or r.get("TaxTemplateCode") for r in lines)
            or any(_value(r, "Sum") and r not in known for r in lines)):
        return None
    sums = defaultdict(Decimal)
    for r in known:
        if r.get("VATCode"):
            sums[r["VATCode"]] += _value(r, "Sum")
    total = Decimal(0)
    for code, value in sums.items():
        valid = _active(rates.get(code, ()), head["TransDate"], "ValidFrom", "ValidUntil")
        if len(valid) != 1:             # an unknown code, or two rates on one day
            return None
        rate = _value(valid[0], "ExVatpr")
        if head.get("InclVAT") == "1":
            inside = _value(valid[0], "IncVatpr")
            vat = value * inside / 100 if inside else value * rate / (100 + rate)
        else:
            vat = value * rate / 100
        total += vat.quantize(Decimal("0.01"), ROUND_HALF_UP)
    return total


def _differs(vat, expected):
    return abs(vat - expected) > max(_CENTS, abs(vat) / 1000)


class _Past:
    """What the contact's invoices had before this month."""

    def __init__(self, invoices, who):
        self.invoices, self.blank, self.codes = Counter(), Counter(), defaultdict(set)
        for lines in invoices or []:
            if _counts(lines[0]) and (rows := [r for r in _rows(lines) if _value(r, "Sum")]):
                code = lines[0].get(who, "")
                self.invoices[code] += 1
                self.blank[code] += any(not r.get("VATCode") for r in rows)
                self.codes[code].update(r["VATCode"] for r in rows if r.get("VATCode"))

    def never_coded(self, contact):
        return self.invoices[contact] >= ENOUGH and self.blank[contact] * 2 > self.invoices[contact]


def _ledger_hits(entries, earlier, vat_accounts, journals, costs, everything=True):
    """Rows without a code on a sales account that usually has one, and hand-made entries on a VAT account. On a cost account
    accruals and depreciation have no code by right: they are only counted, in costs."""
    coded, total, sold, moved = Counter(), Counter(), Counter(), Counter()
    amount = lambda r: _value(r, "DebVal") - _value(r, "CredVal")
    for lines in () if earlier is None else (*entries, *earlier):
        for r in _rows(lines):
            if amount(r):
                total[r.get("AccNumber", "")] += 1
                coded[r.get("AccNumber", "")] += bool(r.get("VATCode"))
                sold[r.get("AccNumber", "")] -= amount(r) if r.get("VATCode") else 0
    last = {}                       # the last entry on an account: it closes the period when nothing is left after it
    for lines in sorted(entries if everything else (), key=lambda e: (e[0]["TransDate"], int(e[0].get("Number") or 0))):
        for r in _rows(lines):
            moved[r.get("AccNumber", "")] += amount(r)
            last[r.get("AccNumber", "")] = lines
    for lines in entries:
        head, rows = lines[0], [r for r in _rows(lines) if amount(r)]
        code = head.get("IntYc", "")
        kind = "non_document" if code in journals else _DOCUMENTS.get(code, ("other_" + code,))[0]
        make = lambda check, account, same: Hit(check, kind, "", "", head.get("Number", ""), head["TransDate"],
                                                sum(amount(r) for r in rows if r.get("AccNumber") == account), (account, *same))
        missing = {r["AccNumber"]: (coded[r["AccNumber"]], total[r["AccNumber"]]) for r in rows if not r.get("VATCode") and r.get("AccNumber")
                   and coded[r["AccNumber"]] >= 10 and coded[r["AccNumber"]] * 10 >= total[r["AccNumber"]] * 9}
        if code in ("201", "203"):      # an invoice row without a code is a finding of its own
            continue
        costs["rows"] += sum(not r.get("VATCode") and r.get("AccNumber") in missing and sold[r["AccNumber"]] <= 0 for r in rows)
        missing = {account: share for account, share in missing.items() if sold[account] > 0}
        yield from (make("ledger", account, share) for account, share in missing.items())
        on_vat = {r.get("AccNumber") for r in rows} & vat_accounts
        # Two VAT accounts in one entry close the period, and so does a last entry that empties the account for the month.
        # An entry with a VAT code is in the return.
        if (code in journals and not missing and len(on_vat) == 1 and not any(r.get("VATCode") for r in lines)
                and not any(last.get(a) is lines and not moved[a] for a in on_vat)):
            yield make("vat_account", *on_vat, ())


def _grouped(hits):
    """Equal findings in one row, and one row for many contacts with the same finding."""
    by, contacts = defaultdict(list), defaultdict(set)
    for hit in hits:
        contacts[hit.check, hit.kind, hit.same].add(hit.contact)
    for hit in hits:
        many = len(contacts[hit.check, hit.kind, hit.same]) > TOGETHER
        by[hit.check, hit.kind, hit.same, None if many else hit.contact].append(hit)

    def weight(group):
        return CHECKS.index(group[0].check), -abs(sum(h.amount or 0 for h in group)), group[0].contact

    return sorted(by.values(), key=weight)


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    first, last = _month(spec, today)
    span, title = f"{first}:{last}", f"{text('name')} · {_show(first.isoformat()[:7])}"
    read = partial(_read, reader, spec={}, language=language, hr_gate=hr_gate, filters={})
    notes, hits, left_out, skipped, usual, checked = [], [], [], 0, 0, Counter()

    def history(register, count, fields, lines):
        since = _earlier(first, count)
        if since is None:
            return None, None
        with time_limit(reader, 30):
            return read(register, fields, period=f"{since}:{first - timedelta(days=1)}", lines=lines), since

    base = next((r["BaseCur1"] for r in read("BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    codes = read("VATCodeBlock", "VATCode ExVatpr IncVatpr ValidFrom ValidUntil SalesVATAcc PurchVATAcc")
    rates = defaultdict(list)
    for r in codes or []:
        if r.get("VATCode"):
            rates[r["VATCode"]].append(r)
    if not rates:
        left_out += [("vat_account", ""), ("difference", "sales_invoice"), ("sale_number", "")]

    waiting, counted, open_notes, since_days, no_number, cost_rows = 0, [], [], [], [], 0
    for register, (kind, who, name, total) in _SIDES.items():
        sale = register == "IVVc"
        invoices = read(register, _FIELDS[register], period=span, lines=_LINES[register])
        with_rows = invoices is not None
        if not with_rows:
            heads = read(register, _FIELDS[register], period=span)
            if heads is None:
                left_out.append(("", register))
                continue
            invoices = [[r] for r in heads]
            left_out += [("no_code", kind), ("new_code", kind)] + ([("difference", kind), ("sale_number", "")] if sale else [])
        drafts = [i[0] for i in invoices if i[0].get("OKFlag") != "1" and i[0].get("Invalid") != "1"]
        if drafts:
            sums = [_money(h, _value(h, total), base) for h in drafts]
            waiting += len(drafts)
            open_notes.append(f"{say(language, 'cmp.wait.' + register)} {len(drafts)} ({_amount(language, sums, base)}): {_listed([h.get('SerNr', '') for h in drafts])}")
        invoices = [i for i in invoices if _counts(i[0])]
        counted.append((say(language, "cmp.wait." + register), len(invoices)))
        past = None
        if with_rows and invoices:
            before, since = history(register, len(invoices), f"TransDate OKFlag Invalid {who}", "VATCode Sum stp ovst")
            if before is None:
                left_out.append(("new_code", kind))
            else:
                past = _Past(before, who)
                since_days.append(since)
        for lines in invoices:
            head = lines[0]
            contact, zone = head.get(who, ""), head.get("ExportFlag", "0") or "0"
            rows = [r for r in _rows(lines) if _value(r, "Sum")]
            make = partial(Hit, kind=kind, contact=contact, name=head.get(name, ""), number=head.get("SerNr", ""), day=head["TransDate"])
            net = lambda some: _money(head, sum(_value(r, "Sum") for r in some), base)
            taxed = _value(head, "Sum3") if sale and head.get("InclVAT", "0") not in ("", "0") else 0       # the rows have the VAT in them
            whole = lambda: _money(head, sum(_value(r, "Sum") for r in rows) - taxed, base)
            to_base = lambda value: value if (converted := _money(head, value, base)) is None else converted
            vat = _value(head, "Sum3") if sale else _value(head, "VATVal" if head.get("VATVal") else "CalcVATVal")

            blank = [r for r in rows if not r.get("VATCode") and not r.get("TaxTemplateCode") and abs(_value(r, "Sum")) >= 1]
            if blank and not sale and not vat and past and past.never_coded(contact):
                usual += 1
            elif blank and not sale and not vat and not head.get("VATNr"):
                no_number.append(make(check="no_code", amount=net(blank)))
            elif blank:
                hits.append(make(check="no_code", amount=net(blank)))

            named = tuple(sorted({r["VATCode"] for r in rows if r.get("VATCode")}))
            if sale:
                expected = _expected(head, lines, rates) if with_rows and rates else None
                skipped += with_rows and bool(rates) and expected is None
            else:       # Books calculates it on the invoice. Without a VAT sum it takes the calculated one. Reverse charge has a zero.
                expected = _value(head, "CalcVATVal") if head.get("VATVal") and (vat or zone == "0") else None
            if expected is not None:
                checked[kind, named] += 1
                if _differs(vat, expected):
                    hits.append(make(check="difference", amount=whole() if with_rows else None, same=(named, head.get("InvType") == "3"), vat=to_base(vat),
                                     expected=to_base(expected)))

            if past and past.invoices[contact] >= ENOUGH and named and not past.codes[contact].intersection(named) and past.codes[contact]:
                hits.append(make(check="new_code", amount=whole(), same=(named, tuple(sorted(past.codes[contact])))))

            if not head.get("VATNr"):
                free = [r for r in rows if r.get("VATCode") and (rate := _active(rates.get(r["VATCode"], ()), head["TransDate"], "ValidFrom", "ValidUntil"))
                        and not any(_value(x, "ExVatpr") for x in rate)]
                if sale and zone in ("1", "3") and free:        # inside the EU
                    no_number.append(make(check="sale_number", amount=net(free), same=(tuple(sorted({r["VATCode"] for r in free})),)))
                elif not sale and zone == "0" and vat:
                    no_number.append(make(check="purchase_number", amount=net(rows) if with_rows else None, vat=to_base(vat)))
        del invoices

    if no_number:       # the invoice has no VAT number: does the contact card have one?
        cards = read("CUVc", "Code VATNr", codes={h.contact for h in no_number})
        numbered = {r.get("Code", "").casefold() for r in cards or [] if r.get("VATNr")}
        for hit in no_number:
            with_number = hit.contact.casefold() in numbered
            if hit.check == "no_code":
                if with_number or cards is None:
                    hits.append(hit)
                else:           # nothing to deduct
                    usual += 1
            elif cards is not None and not with_number:
                hits.append(hit)
        if cards is None:
            left_out += [(h.check, "") for h in no_number if h.check != "no_code"]

    years = read("YearBlock", "StartDate EndDate IntYc")
    journals = {y["IntYc"] for y in years or [] if y.get("IntYc")}
    own = next((y.get("IntYc") for y in years or [] if y["StartDate"] <= first.isoformat() <= y["EndDate"]), "")
    head, everything = "TransDate Number IntYc", True
    entries = read("TRVc", head, period=span, lines=_LEDGER_LINES) if sum(n for _, n in counted) <= LEDGER_ROOM else None
    if entries is None and own:         # the entries made by hand are few, also in a big company
        everything = False
        entries = read("TRVc", head, period=span, lines=_LEDGER_LINES, filters={"filter.IntYc": own})
    if entries is None:
        left_out += [("ledger", ""), ("vat_account", "")]
    else:
        earlier = None
        if everything:
            counted.append((text("transactions"), len(entries)))
            # Without an entry in the month there is nothing to compare with the months before.
            earlier, since = history("TRVc", len(entries), "TransDate", _LEDGER_LINES) if entries else ([], _earlier(first, 0))
            if earlier is not None and entries:
                since_days.append(since)
        if earlier is None:         # what is usual on an account is not known
            left_out.append(("ledger", ""))
        if not journals:
            left_out.append(("vat_account", ""))
        accounts = {r[k] for r in codes or [] if _value(r, "ExVatpr") for k in ("SalesVATAcc", "PurchVATAcc") if r.get(k)}
        costs = Counter()
        hits += _ledger_hits(entries, earlier, accounts, journals, costs, everything)
        cost_rows = costs["rows"]
        del entries, earlier

    reader.unread, reader.found = left_out, Counter(h.check for h in hits)      # for the month close check
    reader.unsure = text("skipped", n=skipped) if skipped else ""
    groups = _grouped(hits)
    names = {r.get("AccNumber"): r.get("Comment", "") for r in read("AccVc", "AccNumber Comment") or []} if any(
        h.check in ("ledger", "vat_account") for h in hits) else {}
    table = [_line(language, group, names, checked) for group in groups[:GROUPS]]

    def part(check, of):
        if not check:
            return say(language, "cmp.wait." + of)
        return text("check." + check) + (f" ({_kind(language, of)})" if of else "")

    looked = ", ".join(f"{name} {n}" for name, n in counted)
    empty = not left_out and not any(n for _, n in counted)
    if empty:
        since_days, notes = [], [text("empty", month=_show(first.isoformat()[:7]))]
    elif looked:
        notes.append(text("looked", month=_show(first.isoformat()[:7]), what=looked))
    if hits:
        notes.append(text("found", what="; ".join(f"{text('check.' + check)}: {reader.found[check]}" for check in CHECKS if reader.found[check])))
    elif not empty:
        notes.append(text("nothing_read" if not counted else "nothing_partly" if left_out else "nothing"))
    if left_out:
        notes.append(text("left_out", what="; ".join(part(*missing) for missing in dict.fromkeys(left_out))))
    notes.append(text("no_proof"))
    if len(groups) > GROUPS:
        notes.append(text("more", shown=GROUPS, n=len(groups)))
    if waiting:
        notes.append(text("unconfirmed", what="; ".join(open_notes)))
    if any(h.check in ("no_code", "ledger", "vat_account") for h in hits):
        notes.append(text("why_code"))
    if usual:
        notes.append(text("usual", n=usual))
    if cost_rows:
        notes.append(text("cost_rows", n=cost_rows))
    if skipped:
        notes.append(text("skipped", n=skipped))
    if since_days:
        notes.append(text("compared", day=_show(max(since_days).isoformat()), end=_show((first - timedelta(days=1)).isoformat())))
    return title, table, [*notes, text("limits")]


def _listed(numbers):
    return ", ".join(numbers[:NUMBERS]) + (f" (+{len(numbers) - NUMBERS})" if len(numbers) > NUMBERS else "")


def _amount(language, sums, base):
    known = [s for s in sums if s is not None]
    return f"{amount_text(language, sum(known, Decimal(0)))} {base}".rstrip() if known else _text(language, "no_rate")


def _line(language, group, accounts, checked):
    text, hit = partial(_text, language), group[0]
    total = lambda field: amount_text(language, sum(getattr(h, field) for h in group))
    listed = lambda codes: ", ".join(codes) or "-"
    numbers = list(dict.fromkeys(h.number for h in group))
    shown = _listed(numbers)
    days = sorted({h.day for h in group})
    who = {}
    for h in sorted(group, key=lambda h: -abs(h.amount or 0)):
        who.setdefault(h.contact, h.name)
    contact, name = hit.contact, who[hit.contact]
    if len(who) > 1:
        contact, name = text("contacts", n=len(who)), "; ".join(f"{n} ({c})" for c, n in list(who.items())[:TOGETHER]) + " …"
    account = f"{hit.same[0]} {accounts.get(hit.same[0], '')}".rstrip() if hit.check in ("ledger", "vat_account") else ""
    details = {
        "no_code": lambda: "",
        "ledger": lambda: text("ledger", account=account, coded=hit.same[1], n=hit.same[2]),
        "vat_account": lambda: text("account", account=account),
        "difference": lambda: text("difference" if hit.same[0] else "calculated", vat=total("vat"), expected=total("expected"), codes=listed(hit.same[0])),
        "new_code": lambda: text("new_code", now=listed(hit.same[0]), before=listed(hit.same[1])),
        "sale_number": lambda: text("free", codes=listed(hit.same[0])),
        "purchase_number": lambda: text("deducted", vat=total("vat"))}[hit.check]()
    if hit.check == "difference" and len(numbers) >= ENOUGH and len(numbers) * 2 > checked[hit.kind, hit.same[0]]:
        details += " " + text("rate_first")
    amounts = [h.amount for h in group if h.amount is not None]
    return (text("check." + hit.check), _kind(language, hit.kind), shown, len(numbers), " – ".join(_show(d) for d in dict.fromkeys((days[0], days[-1]))),
            contact, name, float(sum(amounts)) if amounts else "", details)
