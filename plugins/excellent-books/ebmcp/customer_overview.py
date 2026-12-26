"""Customers and suppliers side by side. Keep the cards and the figures only for this answer."""
import re
from datetime import date
from decimal import Decimal
from functools import partial

from . import control, documents, erp, item_overview, month_overview, records, reports
from .comparison_texts import plural, say
from .ledger_check import _value
from .year_check import _read, _valid, time_limit

ID = "MCP/customer-overview"
_CARD = "Code Name CUType VEType blockedFlag OnHoldFlag"
_CUSTOMERS = r"\b(customers?|clients?|klien[dt]\w*)\b"
_TABLE = r"\b(customer (overview|table|comparison)|customers side by side|kliendid kõrvuti|table of up to 25 customers)\b"
_COMPARE = r"\b(compare|comparison of|how are|overview of|võrdle\w*|ülevaade|kuidas läheb)\b|\bkuidas .* läheb\b"
_TOPICS = (r"\b(sales(?! (orders?|invoices?))|turnover|revenue|müük|müügi|müüki|käive)\b",
           r"\b(invoices?|receivables|debt|outstanding|(?:müügi)?arve(?!ld)\w*|võlg\w*)\b",
           r"\b(orders?|(?:müügi)?tellimus\w*)\b",
           r"\b(pay\w*|payers?|maks\w*|tasuv\w*|laeku\w*)\b")


def other_period(text, contacts):
    if re.search(rf"\b(?:{month_overview._PERIOD}|weekly|weeks?|quarters?|q[1-4]|nädal\w*|kvartal\w*|"
                 r"days?|päev\w*|yesterday|eile|(?:last|previous|next) year|mullu|"
                 r"(?:eelmis\w*|möödunud|järgmis\w*) aasta\w*|\d\d?\.\d\d?\.\d{4}|\d{4}-\d\d)\b", text):
        return True
    # A contact code can look like a year.
    codes = contacts + r"\s+[\w-]*\d[\w-]*(?:(?:,\s*|\s+(?:and|ja|or|või|&)\s+)[\w-]*\d[\w-]*)*"
    return any(int(year) != date.today().year for year in re.findall(r"\b(?:19|20)\d{2}\b", re.sub(codes, " ", text)))


def matches(question, keywords):
    own = (question or keywords or "").casefold()
    if not re.search(_CUSTOMERS, own):
        if not keywords or any(re.search(topic, own) for topic in _TOPICS):
            return False
        return matches(keywords, "")
    sales, invoices, orders, payments = (bool(re.search(topic, own)) for topic in _TOPICS)
    if other_period(own, _CUSTOMERS) or re.search(r"\b(?:credit limits?|krediidilimiit\w*|krediidilimiid\w*)\b", own):
        return False
    if payments or re.search(r"\b(monthly|by month|kuude kaupa|kuuti|without|not invoiced|arveteta|card\w*|kaart\w*|"
                             r"profit\w*|margins?|\w*kasum\w*|(müügi)?(katet?|katte\w*)|which|whose|list|find|select|millis\w*|loetle|leia)\b", own):
        return False
    if re.search(r"\b(by|per|each)\s+" + _CUSTOMERS, own):
        return False
    topics = sales + invoices + orders
    if topics:
        named = re.search(_CUSTOMERS + r"\s+(?!(?:with|by|as|who|that|have|and|on|kelle\w*|ja)\b)\w+", own)
        return topics >= 2 and bool(named or re.search(_TABLE, own))
    if "overdue" in own:
        return False
    return bool(re.search(_TABLE, own) or re.search(_COMPARE, own) or re.search(_TABLE, (keywords or "").casefold()))


def _text(language, key, *, role="customer", **values):
    return say(language, f"cmp.{role}." + key, **values)


def entry(make, rid, *, role="customer", table=_TABLE):
    text = partial(_text, role=role)
    spec = {role: dict(type="string", label=" / ".join(text(lang, "spec") for lang in ("en", "et")))}
    doc = make(rid, "modPL" if role == "supplier" else "modSL",
               *(text(lang, key) for key in ("title", "question") for lang in ("en", "et")), table, spec)
    doc["verified"]["spec"] = {role: ["50", "60"] if role == "supplier" else ["10003", "10009"]}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec", role=field), ", ".join(map(str, value)) if isinstance(value, (list, tuple)) else value


def check_spec(spec, language, today, *, role="customer"):
    given = spec.get(role, [])
    values = given if isinstance(given, (list, tuple)) else [given]
    if not all(isinstance(v, (str, int)) and not isinstance(v, bool) for v in values):
        raise reports.SpecError(say(language, "cmp.goods.bad", field=_text(language, "spec", role=role)))


def headings(language, spec, *, role="customer"):
    return [say(language, "cmp." + key) for key in (
        f"pay.spec.{role}", "column.name", "supplier.purchases" if role == "supplier" else "customer.sales", "column.last_period", "column.change_percent",
        f"{role}.open", "customer.overdue", "pays.oldest", f"{role}.orders", f"{role}.last", "lasts.remark")]


def _find(read, typed, supplier=False):
    """Code first, then an exact name, then a unique start of a name."""
    def eligible(cards):
        if cards is None:
            return None
        if supplier:
            return [c for c in cards if c.get("Code") and c.get("VEType") == "1"]
        return [c for c in cards if c.get("Code") and c.get("CUType", "0" if c.get("VEType") == "1" else "1") == "1"]

    cards = eligible(read("CUVc", _CARD, codes={typed}))
    if cards:
        return [c for c in cards if c["Code"] == typed] or cards
    if cards == [] and ":" not in typed:
        for end in ("", "\u00ff"):
            cards = eligible(read("CUVc", _CARD.replace("Code Name", "Name Code"), period=f"{typed}:{typed}{end}", record_cap=records.READ_CAP))
            if cards is None:
                return None
            cards = [c for c in cards if c.get("Name", "").casefold().startswith(typed.casefold())]
            exact = [c for c in cards if c["Name"].casefold() == typed.casefold()]
            if exact:
                return exact
            if cards:
                break
    return cards


def _for_code(rows, code, field):
    """Books can return the nearest records for an exact range with no match."""
    if rows is None or any(not r.get(field) for r in rows):
        return None
    return [r for r in rows if r[field] == code]


def _sales(read, code, today, end, open_numbers):
    from . import comparisons as cmp

    fields = "CustCode " + cmp._SALES_FIELDS
    invoices = read("IVVc", fields, period=f"{code}:{code}", first=records.READ_CAP + 1, first_timeout=item_overview._HISTORY_SECONDS)
    start, prior = f"{today.year}-01-01", f"{today.year - 1}-01-01"
    short = invoices is not None and len(invoices) > records.READ_CAP
    if short:
        invoices = read("IVVc", cmp._SALES_FIELDS + " CustCode", period=f"{prior}:{today}", filters={"filter.CustCode": code})
    invoices = _for_code(invoices, code, "CustCode")
    if invoices is None:
        return None
    entry = records.load("IVVc") or {}
    kept, *_ = records.apply_count_rule(invoices, entry.get("count_rule") or cmp._COUNT, {})
    current = previous = Decimal(0)
    latest = ""
    for invoice in kept:
        day = invoice.get("InvDate")
        if not _valid(day):
            return None
        if day > str(today):
            continue
        if invoice.get("InvType") != "3":
            latest = max(latest, day)
        if day >= start or prior <= day <= end:
            amount, _ = cmp._sale_amount(invoice, {}, entry.get("currency_rule") or cmp._CURRENCY)
            if not amount.is_finite():
                return None
            if day >= start:
                current += amount
            else:
                previous += amount
    change = cmp._changes(current, previous)[1]
    return cmp._printed(current), cmp._printed(previous), cmp._printed(change), latest, short and not latest, 0


def _open(rows, today, code, register):
    """Use the same signed balances and undated invoices as show_documents."""
    amounts = documents._overview_section(register, rows, None, today, len(rows), code)
    days = [(today - date.fromisoformat(r["DueDate"])).days for r in rows
            if r.get("DueDate") and r["DueDate"] < str(today) and documents._decimal(r["BookRVal"]) > 0]
    return amounts["total_base"], amounts["overdue_base"], max(days, default=""), "note" in amounts


def run(reader, spec, language, hr_gate, today, *, role="customer", history=_sales):
    from . import comparisons as cmp

    supplier = role == "supplier"
    key, ledger, orders_reg, invoices = ("VECode", "APVc", "POVc", "VIVc") if supplier else ("CustCode", "ARVc", "ORVc", "IVVc")
    text, word = partial(_text, language, role=role), partial(say, language)
    title = text("title")
    asked = item_overview._asked(spec.get(role, []))
    reader.check_company_access = True
    reader.unread_cards = len(asked) > item_overview.MOST
    reader.unread_fields = {}
    if not asked:
        report = cmp.PURCHASES if supplier else cmp.SALES
        call = f'run_report("{report}", {{"by":"{role}","sStartDate":"{today.year}-01-01","sEndDate":"{today}","previous_year":false}})'
        return title, [], [text("first", call=call)]
    reader.deadline = min(reader.deadline, records._now() + item_overview.MANY_SECONDS)
    rows, notes, missing, unread, seen = [], [], [], [], set()
    end = cmp._last_year(today, end=True)

    def read(reg, fields, **options):
        try:
            return _read(reader, reg, fields, {}, language, hr_gate, **options)
        except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
            raise
        except (OSError, erp.HTTPException, erp.ErpError):
            return None

    for typed in asked[:item_overview.MOST]:
        with time_limit(reader, item_overview._HISTORY_SECONDS):
            cards = _find(read, typed, supplier)
            if cards is None:
                reader.unread_cards = True
                unread.append(typed)
                continue
            if not cards:
                reader.unread_cards |= supplier
                missing.append(typed)
                continue
            if len(cards) > 1:
                reader.unread_cards |= supplier
                names = "; ".join(f"{c['Code']} {c.get('Name', '')}" for c in cards[:item_overview._FOUND])
                notes.append(text("several", name=typed, names=names))
                continue
            card, code = cards[0], cards[0]["Code"]
            if code in seen:
                continue
            seen.add(code)
            remarks = [word("cmp.confirm." + key) for field, key in (("blockedFlag", "closed"), ("OnHoldFlag", "hold")) if _value(card, field)]
            gaps = []
            span = f"{code}:{code}"
            fields = key + " DueDate BookRVal" + (" SerNr RVal" if supplier else "")
            balances = _for_code(read(ledger, fields, period=span), code, key)
            orders = _for_code(read(orders_reg, key + " OSFlag Closed", period=span, filters={}), code, key)
            open_numbers = set()
            try:
                amounts = _open(balances, today, code, ledger) if balances is not None else None
                if supplier and amounts:
                    open_numbers = {r["SerNr"] for r in balances if r.get("SerNr")
                                    and _value(r, "RVal" if "RVal" in r else "BookRVal") > 0}
            except (KeyError, ArithmeticError, ValueError):
                amounts = None
            try:
                figures = history(read, code, today, end, open_numbers)
            except (ArithmeticError, ValueError):
                figures = None
            unknown_fields = set()
            if figures is None:
                current = previous = change = latest = ""
                unknown_fields.update((2, 3, 4, 9))
                gaps.append(word("cmp.wait." + invoices))
            else:
                current, previous, change, latest, unknown, held = figures
                if held is None:
                    gaps.append(word("cmp.wait.VIVc"))
                elif held:
                    remarks.append(plural(language, "cmp.supplier.held", held))
                for i, (value, label) in enumerate(((current, "cmp.supplier.purchases"), (previous, "cmp.column.last_period")), 2):
                    if value == "":
                        unknown_fields.update((i, 4))
                        gaps.append(f"{word(label)} ({word('cmp.vat.no_rate')})")
                if unknown:
                    unknown_fields.add(9)
                    gaps.append(text("last"))
            if amounts is None:
                opened = overdue = oldest = ""
                unknown_fields.update((5, 6, 7))
                gaps.append(word("cmp.wait." + ledger))
            else:
                opened, overdue, oldest, undated = amounts
                if undated:
                    remarks.append(word("cmp.customer.undated"))
            count = ""
            if orders is None:
                unknown_fields.add(8)
                gaps.append(text("orders").lower())
            else:
                count = sum(r.get("OSFlag") == "1" and r.get("Closed", "0") == "0" for r in orders)
            if gaps:
                unread.append(code)
                reader.unread_fields[code] = unknown_fields
                remarks.append(word("cmp.item.not_read", names=", ".join(gaps)))
            rows.append((code, card.get("Name", ""), current, previous, change, opened, overdue, oldest, count, latest, "; ".join(remarks)))

    if rows:
        notes.append(text("basis", today=str(today), end=end))
    if missing:
        notes.append(word("cmp.item.missing", items=", ".join(missing)))
    unread += asked[item_overview.MOST:]
    if unread:
        reader.unread = unread
        if not reader.denied_registers:
            notes.append(text("again", names=", ".join(unread)))
    if reader.denied_registers:
        why = word("cmp.today.denied", names=", ".join(sorted(reader.denied_registers)))
        if not rows and "CUVc" in reader.denied_registers:
            return {"id": cmp.supplier_overview.ID if supplier else ID, "error": "access_denied", "why": why}
        notes.append(why)
    return title, rows, notes
