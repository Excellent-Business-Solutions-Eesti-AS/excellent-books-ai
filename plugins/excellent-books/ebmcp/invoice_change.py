"""What can be changed on a confirmed invoice and what prevents removing confirmation.

Rules: docs/research/2026-12-25-quotations-invoices-contracts-rules.md, section 2.
Stock and a ledger transaction are probable reasons, never a fact.
"""
import re
from functools import partial

from . import control, documents, erp, records, reports, unconfirmed_payments
from .comparison_texts import say
from .ledger_check import _value
from .year_check import _read, _show, _valid

_HEAD = "SerNr OKFlag Invalid TransDate CredInv"
_INVOICE = r"invoice|arve"
_CHANGE = (r"\b(change|edit|modify|correct|fix|amend|un-?confirm|un-?ok|unlock|reopen)\b|\b(taken?|removed?) .*\b(ok|confirmation)\b|"
           r"\b(ok|confirmation) .*\b(taken|removed)\b|"
           r"\bmuuta\b|\bparandada\b|kinnitus\w*\b.*\b(maha|eemalda|tagasi)|\b(maha|eemalda)\w*\b.*kinnitus|\blahti\b")
_ASKS = (r"\b(why|can|can't|cannot|how (do|can|to|should)|possible|unable|not let|won't let|may)\b|"
         r"\b(miks|kas|kuidas|ei (saa|lase|luba))\b")
_NUMBER = r"(?<![\d.])\d+(?![\d]|\.\d)"        # 1023, not the 8.5 of a version or a date
_OTHER = (r"\bshow\b|näita|\bcredit note|kreedit|\bunpaid\b|maksmata|tasumata|template|kujundus|"
          r"\b(orders?|quotations?|items?|receipts?|payments?|contracts?)\b|tellimus|pakkumis|artik|laekumi|tasumi|leping|"
          r"\b(can|could|would|will) you\b|\bplease\b|palun|\bkas (sa|te) ")


def matches(question, keywords):
    text = f"{question or ''} {keywords or ''}".casefold().replace("’", "'")
    return (bool(re.search(_NUMBER, text) and re.search(_INVOICE, text) and re.search(_CHANGE, text) and re.search(_ASKS, text))
            and not re.search(_OTHER, text))


def _text(language, key, **values):
    return say(language, "cmp.change." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="string", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in ("invoice", "side")}
    spec["invoice"]["required"] = True
    doc = make(rid, "modSL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _CHANGE, spec)
    doc["verified"]["spec"] = {"invoice": "1023"}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), _text(language, value) if field == "side" else value


def headings(language, spec):
    return [_text(language, k) for k in ("finding", "document", "means", "do")]


def check_spec(spec, language, today):
    if (spec.get("side", "sales") not in ("sales", "purchases")
            or not re.fullmatch(r"[1-9][0-9]{0,11}", str(spec.get("invoice", "")).strip())):
        raise reports.SpecError(_text(language, "bad"))


def _on(row, *fields):
    return any(_value(row, k) for k in fields)


def _numbers(values):
    return sorted({v for v in values if v and v != "0"}, key=lambda v: (len(v), v))


def _linked(reader, read, number):
    """(credit notes, unconfirmed receipt rows) from Books' own link list, or None: read the registers."""
    if reader.remaining() <= 0 or not erp.supports_record_links(getattr(reader.session, "system_version", None)):
        return None
    try:
        links = reader.session.record_links("IVVc", number, timeout=reader.remaining())
    except (control.Stopped, erp.SignInAgain, erp.CompanyAccessError, erp.RestApiNotAllowed):
        raise
    except Exception:
        return None
    found = {"IVVc": [], "IPVc": []}
    for reg, fields, lines in (("IVVc", _HEAD, ""), ("IPVc", "SerNr OKFlag Invalid RejectedFlag", "InvoiceNr ovst")):
        if not documents._link_allowed(reg):
            return None
        company = str(getattr(reader.session, "company", ""))
        for n in _numbers(value for target, value, comp in links if target == reg and comp in ("", company)):
            rows = read(reg, fields, period=f"{n}:{n}", lines=lines)
            if rows is None:
                return None
            found[reg] += rows if reg == "IVVc" else [r for doc in rows for r in doc if not _on(
                r, "OKFlag", "Invalid", "RejectedFlag", "ovst")]
    return found["IVVc"], found["IPVc"]


def _stocked(read, rows, more):
    """(the stocked or structured items on the invoice, all cards read). Three items are enough."""
    codes = dict.fromkeys(r["ArtCode"] for r in rows if r.get("ArtCode") and ":" not in r["ArtCode"])
    found = []
    for code in codes:
        if len(found) == 3:
            return [*found[:2], f"{found[2]} {more}"], True         # the others are not read
        cards = read("INVc", "Code ItemType", period=f"{code}:{code}")
        if cards is None:
            return found, False
        found += [code for r in cards if r.get("Code", "").casefold() == code.casefold() and r.get("ItemType") in ("1", "2")]
    return found, True


def _origins(rows, text):
    head = rows[0]
    named = [("order", ", ".join(_numbers([head.get("OrderNr"), *(r.get("OrdNr") for r in rows)])))]
    named += [(key, head.get(field, "")) for key, field in (
        ("quotation", "QTNr"), ("service", "SVONr"), ("project", "PRCode"), ("contract", "COCUSerNr"))]
    return "; ".join(text("from_" + key, number=n) for key, n in named if n and n != "0")


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    read = partial(_read, reader, spec=spec, language=language, hr_gate=hr_gate, record_cap=records.READ_CAP)
    number, sales = str(spec["invoice"]).strip(), spec.get("side", "sales") == "sales"
    kind, reg, key = ("sale", "IVVc", f"{number}:{number}") if sales else ("purchase", "VIVc", f"{number}:{number}")
    title = text("title_" + kind, number=number)
    if sales:
        docs = read(reg, _HEAD + " InvType UpdStockFlag OrderNr QTNr SVONr PRCode COCUSerNr", period=key, lines="ArtCode OrdNr")
        rows = docs and docs[0]
    else:
        docs = rows = read(reg, _HEAD, period=key)
    if docs is None or docs and rows[0].get("SerNr") != number:
        return title, [], [text("unread_" + kind, number=number)]
    if not docs:
        return title, [], [text("missing_" + kind, number=number)]
    head = rows[0]
    confirmed, cancelled = _on(head, "OKFlag"), _on(head, "Invalid")
    if not confirmed and not cancelled:
        return title, [], [text("open", number=number)]
    if cancelled:
        finding = text("cancelled"), "", text("cancelled_means"), text("cancelled_do")
        return title, [finding], [text("cancelled_note", number=number), text("rights")]

    sure, probable, good, unread, stocked = [], [], [], [], []

    def add(group, key, numbers="", **values):
        group.append((key, numbers, text(key), numbers, text(key + "_means", **values), text(key + "_do")))

    # Confirmed receipts, ordered payments and ledger transactions.
    paid = read("IPrsVc", "IVNr TransType TransNr", period=key) if sales else read("OPrsVc", "VINr TransType TransNr", period=key)
    if paid is None:
        unread.append("receipts" if sales else "payments")
    settled = _numbers(r.get("TransNr") for r in paid or [] if r.get("TransType") == "1")
    drafts = []
    if not sales:                       # this list holds draft payments too
        firm = []
        for n in settled:
            payment = read("OPVc", "SerNr OrderedFlag DoneFlag Invalid RejectedFlag", period=f"{n}:{n}")
            if payment is None:
                unread.append("payments")
                break
            for r in payment:
                if not _on(r, "Invalid", "RejectedFlag"):
                    (firm if _on(r, "OrderedFlag", "DoneFlag") else drafts).append(n)
        settled = firm
    if settled:
        add(sure, "receipt" if sales else "payment", ", ".join(settled))

    linked = _linked(reader, read, number) if sales else None
    if linked:
        credits, waiting = linked
    else:
        credits = read(reg, "CredInv SerNr OKFlag Invalid", period=key)
        waiting = unconfirmed_payments.documents(
            lambda reg, fields, span, lines="": read(reg, fields, period=span, lines=lines), False) if sales else []
    if credits is None:
        unread.append("credits")
    if waiting is None:
        unread.append("waiting")
    credits = [r for r in credits or [] if r.get("CredInv") == number and not _on(r, "Invalid")]
    done, undone = (_numbers(r.get("SerNr") for r in credits if _on(r, "OKFlag") == ok) for ok in (True, False))
    if done:
        add(sure, "credited", ", ".join(done))

    lock = read("DBLockBlock", "SLLock" if sales else "PLLock")
    if lock is None:
        unread.append("lock")
    for r in lock or []:
        day = r.get("SLLock" if sales else "PLLock", "")
        if _valid(day) and _valid(head.get("TransDate")) and head["TransDate"] <= day:
            add(sure, "locked", day=_show(day), date=_show(head["TransDate"]))

    if moved := _numbers(r.get("TransNr") for r in paid or [] if r.get("TransType") == "2"):
        add(probable, "ledger", ", ".join(moved))
    if sales and _on(head, "UpdStockFlag"):
        stocked, complete = _stocked(read, rows, text("stock_more"))
        if not complete:
            unread.append("items")
        if stocked:
            add(probable, "stock", ", ".join(stocked))

    sent = False
    if sales:
        queue = read("EInvoiceQueVc", "RecSerNr FileName Comment Status", period=key)
        if queue is None:
            unread.append("queue")
        sent = any(r.get("FileName") == "estIVVc" and r.get("Comment") == "SENT" and r.get("Status") == "18" for r in queue or [])
        if sent:
            add(good, "sent")
    on_waiting = _numbers(r.get("SerNr") for r in waiting or [] if r.get("InvoiceNr") == number)
    if on_waiting:
        add(good, "receipt_open", ", ".join(on_waiting))
    if drafts:
        add(good, "payment_open", ", ".join(drafts))
    if undone:
        add(good, "credit_open", ", ".join(undone))
    credit_of = head.get("CredInv", "0")
    if credit_of != "0":
        add(good, "is_credit", credit_of)
    if sales and (origin := _origins(rows, text)):
        add(good, "made_from", origin)

    # A missed reason makes "nothing else" a guess. An unread item adds nothing to a stocked one.
    unsure = not sure and ({"receipts", "payments", "credits", "lock"}.intersection(unread)
                           or "items" in unread and not stocked)
    names = ", ".join(text("check_" + k) for k in dict.fromkeys(unread))
    reasons = sure or probable
    named = "; ".join(label[0].lower() + label[1:] + (f" ({n})" if n else "") for _, n, label, *_ in reasons)
    verdict = "sure" if sure else "probable" if probable else "free"
    said = text("unsure", names=names) if unsure else text(verdict, **({"reasons": named} if reasons else {}))
    notes = [text("confirmed_sale" if sales else "confirmed", number=number) + " " + said]
    if sales:
        notes.append(text("still_open"))
    way = ("way_is_credit" if credit_of != "0" else "way_credited" if done else "way_credit_open" if undone
           else "" if unsure else "way_buy" if not sales and reasons else "way_buy_free" if not sales
           else "way_stock" if any(k == "stock" for k, *_ in probable) else "way_credit" if reasons or sent else "way_free")
    notes += [text(way), text("rights")] if way else [text("rights")]
    if unread and not unsure:
        notes.append(text("unread", names=names))
    return title, [row[2:] for row in [*sure, *probable, *good]], notes
