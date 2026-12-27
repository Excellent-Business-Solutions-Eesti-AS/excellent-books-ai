"""A change of exchange rate can leave a base balance after the last dollar is spent."""
import re
from collections import defaultdict
from decimal import Decimal

from . import control, erp, remote_catalog, report_html
from .comparison_texts import say

ID = "PL/prepayment-history-p-l"


def spec(day):
    return {"sStartDate": day, "sEndDate": day, "flags[1]": 0, "flags[4]": 0, "flags[5]": True}


def selected(doc, sent):
    return (doc.get("id") == ID and sent.get("sStartDate") == sent.get("sEndDate")
            and sent.get("flags[1]") == 0 and sent.get("flags[4]") in (0, 1) and sent.get("flags[5]"))


def headings(language):
    return [say(language, "cmp." + k) for k in
            ("pay.spec.supplier", "way.supplier", "pay.currency", "post.balance", "supplier.unused")]


def _amount(cell):
    value = report_html.to_amount(cell)
    if value is None:
        raise report_html.ReportError("Unreadable prepayment balance.")
    return Decimal(str(value))


def _numbers(report, base):
    """Check each currency separately. The grand total can include exchange differences."""
    rows = iter(report.rows)
    row = next(rows, None)
    while row and len(row) == 2:
        row = next(rows, None)
    numbers, totals = {}, defaultdict(Decimal)
    while row and len(row) == 3:
        label, code, name = row
        number = re.fullmatch(r"(\d+)\s*\(([^()]+)\)", label)
        labels, opening = next(rows, []), next(rows, [])
        if not (number and code and len(labels) == 5 and len(opening) == 4 and not opening[0]):
            raise report_html.ReportError("Unreadable prepayment heading.")
        currency = number[2]
        key = code, number[1], currency
        closing = opening[2]
        row = next(rows, None)
        while row and len(row) == 5:
            closing = row[-1]
            row = next(rows, None)
        if key in numbers:
            raise report_html.ReportError("Repeated prepayment number.")
        value = _amount(closing)
        numbers[key] = name, value
        totals["" if base else currency] += value
    while row and len(row) == 4 and not row[0] and row[3] and not base:
        totals[row[3]] -= _amount(row[2] or "0,00")
        row = next(rows, None)
    if not row or len(row) != 4 or row[0] or not row[1] or row[3] or next(rows, None):
        raise report_html.ReportError("Missing prepayment total.")
    total = _amount(row[2] or "0,00")
    if base or not numbers:
        totals[""] -= total
    if any(totals.values()):
        raise report_html.ReportError("Prepayment balances disagree with the printed totals.")
    return numbers, row


def language_of(report, language):
    from .reports import LANGUAGES

    language = language or next((k for k, code in LANGUAGES.items() if code == report.lang), "en")
    return "nb" if language == "no" else language


def balances(doc, session, sent, timeout, language, options):
    """Skip the base printout only when every open number is already in base currency."""
    from . import comparisons, records, reports

    reader = comparisons._Reader(session, records._now(), seconds=timeout)
    reader.margin = 0  # The caller already reserved time to return the answer.
    seconds = 0

    def printed(mode):
        nonlocal seconds
        if mode and (stop := reports.dispatch_refusal(doc, session)):
            raise control.Stopped(stop)
        if (left := reader.remaining()) <= 0:
            raise TimeoutError
        response = session.run_report(doc["window_class"], doc["repname"], sent | {"flags[4]": mode},
                                      timeout=left, **options)
        if response.status != 200:
            raise report_html.ReportError(f"The ERP answered HTTP {response.status}")
        seconds += response.seconds
        return report_html.parse_report(response.body, keep_cells=True)

    report = printed(0)
    own, footer = _numbers(report, False)
    opened = {key: pair for key, pair in own.items() if pair[1]}
    values = opened
    if opened:
        base = comparisons._base_currency(reader)
        if not base or any(currency != base for _, _, currency in opened):
            values, footer = _numbers(printed(1), True)
            if not opened.keys() <= values.keys():
                raise report_html.ReportError("Missing base value for an open prepayment.")
    totals, amounts, names = defaultdict(Decimal), defaultdict(Decimal), {}
    for key, (name, amount) in opened.items():
        code, _, currency = key
        names[code] = name
        totals[code, currency] += amount
        amounts[code, currency] += values[key][1]
    table = [[code, names[code], currency, f"{value:.2f}", f"{amounts[code, currency]:.2f}"]
             for (code, currency), value in totals.items()]
    total = sum(amounts.values(), Decimal(0))
    header = headings(language_of(report, language))
    if total != _amount(footer[2] or "0,00"):
        footer = ["", header[-1], f"{total:.2f}", ""]
    return report_html.Report("", report.lang, [], header, table, [footer], 5, layout="prepayments"), seconds


def read(reader, hr_gate, day, supplier=""):
    """Use the same report gates and deadline inside a comparison."""
    from . import reports

    doc = remote_catalog.report(ID)
    if not doc or hr_gate(doc=doc) or (left := reader.remaining()) <= 0:
        return None
    token = reports.propagate_stops.set(True)
    try:
        request = spec(day)
        if supplier:
            request["f1"] = supplier
        result = reports.run(doc, reader.session, request, raw=True, timeout=min(60, left), language="en")
    except (control.Stopped, erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    finally:
        reports.propagate_stops.reset(token)
    if result.get("id") != ID or "records" not in result:
        return None
    code, *_, amount = headings("en")
    totals = defaultdict(Decimal)
    for row in result["records"]:
        totals[row[code]] += Decimal(str(row[amount]))
    return totals
