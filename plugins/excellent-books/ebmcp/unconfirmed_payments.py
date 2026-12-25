"""Open invoices on unconfirmed receipts, draft payments and ordered payments."""
import re
from collections import Counter, defaultdict
from datetime import date

from . import money, reports
from .comparison_texts import plural, say
from .ledger_check import _value
from .year_check import _show, _valid

MODULE = "modAR"
PREFIX = "cmp.pay."
SPEC = ("side", "invoice", "customer", "supplier")
KEYWORDS = r"\b(receipts?|payments?|laekumi|tasumis|makse)"
_BUY = r"\b(purchas|suppli|vendor|payments?\b|ostu|tarnija|tasumis|makse)"
_PENDING = r"\b(unconfirmed|not (yet )?(confirmed|done)|nobody confirmed|draft|ordered|kinnitamata|tellitud|mustand)"


def suppliers(question, keywords):
    text = f"{question} {keywords}".casefold()
    return bool(re.search(_BUY, text)) and not re.search(r"\b(remind|meeldetuletus)", text)


def matches(question, keywords):
    text = f"{question or ''} {keywords or ''}".casefold()
    if re.search(r"\b(prepay|prepaid|ettemaks|forecast|prognoos|goods receipt|bank payment|pangamakse|"
                 r"account\b|konto\b|invoices? or receipts?)", text):
        return False
    if re.search(r"\b(purchase ledger|ostureskontro)", text) and re.search(
            r"\b(missing|not show|doesn't show|ei näita|puudu)", text) and re.search(r"invoice|arve", text):
        return True
    if re.search(r"ei tohi .*meeldetuletus|who(m)? (should|must) (i|we) not (remind|send reminders)", text):
        return True
    return bool(re.search(KEYWORDS, text) and re.search(_PENDING, text) and
                (re.search(r"\b(invoices?|debtors?|reminder|(?:ostu|müügi)?arve|meeldetuletus)", text)
                 or suppliers(question, keywords) and re.search(r"\b(ordered|tellitud)", text)))


def check_spec(spec, language):
    buy = spec.get("side") == "suppliers"
    if (spec.get("side", "customers") not in ("customers", "suppliers")
            or ("customer" if buy else "supplier") in spec
            or any(not isinstance(spec[k], str) or not spec[k].strip() for k in ("customer", "supplier") if k in spec)
            or not re.fullmatch(r"[1-9][0-9]{0,11}", str(spec.get("invoice", 1)).strip())):
        raise reports.SpecError(say(language, PREFIX + "bad"))


def headings(language, buy):
    keys = ("invoice supplier number due open on_pay currency payments note" if buy else
            "invoice customer due open on_rec currency receipts note")
    return [say(language, PREFIX + k) for k in keys.split()]


def documents(read, buy):
    if buy:
        docs = read("OPVc", "DoneFlag SerNr TransDate Invalid RejectedFlag OrderedFlag", "0:0",
                    "VISerNr VECode PrepayNr PInvCurncy PInvVal BankCurncy BankVal RecVal ovst")
    else:
        docs = read("IPVc", "OKFlag SerNr TransDate Invalid RejectedFlag", "0:0",
                    "InvoiceNr CustCode CUPNr InvCurncy InvVal BankCurncy BankVal RecCurncy RecVal ovst")
    if docs is None:
        return None
    return [r for doc in docs for r in doc if r.get("SerNr")
            and not any(_value(r, k) for k in ("DoneFlag" if buy else "OKFlag", "Invalid", "RejectedFlag", "ovst"))]


def amount(language, value, currency):
    number = money.pad(str(value))
    return ((number.replace(".", ",") if language == "et" else number) + " " + currency).strip()


def totals(language, amounts):
    return ", ".join(amount(language, v, c) for c, v in sorted(amounts.items()))


def run(read, spec, language, today):
    def text(key, **args):
        return say(language, PREFIX + key, **args)

    def counted(key, n):
        return plural(language, PREFIX + key, n)

    buy = spec.get("side") == "suppliers"
    number, contact = str(spec.get("invoice", "")).strip(), spec.get("supplier" if buy else "customer", "").strip()
    doc_key, party, value, curr = (("VISerNr", "VECode", "PInvVal", "PInvCurncy") if buy else
                                   ("InvoiceNr", "CustCode", "InvVal", "InvCurncy"))
    reg, key, cc = ("APVc", "SerNr", "CurncyCode") if buy else ("ARVc", "InvoiceNr", "ARCurncyCode")
    docs = documents(read, buy)
    if docs is None:
        return [], []
    groups, advance, account = defaultdict(list), [], []
    for r in docs:
        n = r.get(doc_key, "")
        if number and n != number or contact and r.get(party) and contact.casefold() != r[party].casefold():
            continue
        if n.isdecimal() and n != "0":
            groups[n].append(r)
        elif r.get(party) or r.get("CUPNr" if not buy else "PrepayNr") or r.get("BankVal") or r.get("RecVal"):
            (advance if r.get("PrepayNr" if buy else "CUPNr") else account).append(r)

    name = "VEName" if buy else "CustName"
    fields = f"{key} RVal DueDate {party} {cc} {name}" + (" InvoiceNr" if buy else "")
    items = {}
    if groups or number:
        numbers = [number] if number else list(groups)
        low, high = min(numbers, key=int), max(numbers, key=int)
        found = read(reg, fields, f"{low}:{high}")
        if found is None:
            return [], []
        items = {r[key]: r for r in found if key in r}
    if contact:
        groups = {n: rows for n, rows in groups.items()
                  if (items.get(n, {}).get(party) or rows[0].get(party, "")).casefold() == contact.casefold()}
    if number and not groups:
        item = items.get(number)
        if item and (not contact or item.get(party, "").casefold() == contact.casefold()):
            return [], [text("absent_buy" if buy else "absent", n=number, amount=amount(language, _value(item, "RVal"), item.get(cc, "")))]
        return [], [text("not_listed", n=number)]

    table, notes, odd, stale = [], [], [], []
    debt, sums, held, ordered = Counter(), Counter(), {}, {}
    past = drafts = ordered_past = orders = 0

    def when(r):
        return r.get("TransDate") or "9999-12-31"

    def references(rows):
        distinct = {r["SerNr"]: _show(r.get("TransDate", "")) for r in sorted(rows, key=when)}
        shown = ", ".join(f"{n} ({day})" if day else n for n, day in list(distinct.items())[:3])
        return shown + (text("more", n=len(distinct) - 3) if len(distinct) > 3 else "")

    for n, rows in sorted(groups.items(), key=lambda pair: min(map(when, pair[1]))):
        item = items.get(n, {})
        opened = _value(item, "RVal")
        draft = [r for r in rows if not _value(r, "OrderedFlag")]
        sent = [r for r in rows if _value(r, "OrderedFlag")]
        bill = {}
        currency = item.get(cc) or next((r[curr] for r in rows if r.get(curr)), "")
        if any(r.get(curr) and r[curr] != currency for r in rows):
            notes.append(text("conflict", n=n))
            continue
        on, order = (money.total(_value(r, value) for r in part) for part in (draft, sent))
        if draft and (not opened or opened * on < 0):
            stale.extend(f"{n} – {references([r])}" for r in draft)
            draft, on = [], 0
        if not draft and not sent:
            continue
        if not item:                    # wholly on an ordered payment: off the open list
            bill = next((b for b in read("VIVc", "SerNr InvoiceNr DueDate VEName", f"{n}:{n}") or []
                         if b.get("SerNr") == n), {})
        active = draft + sent
        due = (item or bill).get("DueDate", "")
        late = _valid(due) and due < today.isoformat()
        flags = []
        if draft:
            drafts += 1
            past += late
            held.update((r["SerNr"], r.get("TransDate")) for r in draft)
            debt[currency] += min(opened, on, key=abs)
            if buy:
                flags.append(text("draft"))
            if on != opened:
                kind = text("part" if abs(on) < abs(opened) else "over")
                flags.append(kind)
                odd.append(text("odd", n=n, kind=kind, on=amount(language, on, currency),
                                due=amount(language, opened, currency)))
        if sent:
            orders += 1
            ordered_past += late
            ordered.update((r["SerNr"], r.get("TransDate")) for r in sent)
            sums[currency] += order
            flags.append(text("ordered" if item else "hidden"))
            odd.append(text("owed", n=n, open=amount(language, opened, currency),
                            owed=amount(language, opened + order, currency)))
        count = len({r["SerNr"] for r in active})
        if count > 1:
            flags.append(counted("pay" if buy else "rec", count))
        code = item.get(party) or rows[0].get(party, "")
        known = (item or bill).get(name, "")
        table.append([n, f"{known} ({code})" if known and code else known or code, *([(item or bill).get("InvoiceNr", "")] if buy else []),
                      _show(due), opened, on + order, currency, references(active), ", ".join(flags)])

    if drafts:
        # The range alone cannot tell how many invoices are on the full open list.
        all_open = read(reg, key + (" " + party if contact else "")) if not number else list(items.values())
        denominator = sum(not contact or r.get(party, "").casefold() == contact.casefold()
                          for r in all_open) if all_open is not None else "?"
        notes.append(text(("one_draft" if buy else "one_sale") if number else "drafts" if buy else "sales",
                          n=number or drafts, total=denominator,
                          docs=counted("drafts_doc" if buy else "receipts_doc", len(held)), debt=totals(language, debt)))
        if past and buy:
            notes[-1] += " " + text("late", n=past)
        elif past or not buy and not number:
            notes.append(text("remind", n=past))
    if ordered:
        notes.append(text("orders", docs=len(ordered), n=orders, late=ordered_past, amount=totals(language, sums)))
    if not notes:
        notes.append(text("no_pay" if buy else "none"))
    if odd:
        notes.append(" ".join(odd))
    if stale:
        notes.append(text("stale", rows=", ".join(stale)))
    for docs, label in ((held, "draft_age" if buy else "age"), (ordered, "order_age")):
        ages = [(today - date.fromisoformat(d)).days for d in docs.values() if _valid(d)]
        if ages:
            low, high = min(ages), max(ages)
            notes.append(text(label, days=low if low == high else f"{low}–{high}", old=sum(a > 30 for a in ages)))
    if advance or account:
        amounts = Counter()
        for r in advance:
            amounts[r.get("BankCurncy") or r.get("RecCurncy", "")] += _value(r, "BankVal" if "BankVal" in r else "RecVal")
        if advance:
            notes.append(text("advance", n=len(advance), amount=totals(language, amounts) or "–"))
        if account:
            notes.append(text("account", n=len(account)))
    return table, notes
