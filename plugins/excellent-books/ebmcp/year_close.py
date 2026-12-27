"""Close one fiscal year. The closing entry changes the Balance Sheet but leaves Profit & Loss intact."""
import re
from collections import defaultdict
from datetime import date, timedelta
from functools import partial

from . import control, dates, erp, postings, profit_change, remote_catalog, reports, vat_check, year_check
from .comparison_texts import amount_text, say
from .ledger_check import _ZERO, _printed, _value

ID = "MCP/year-close"
_CHART = "NL/chart-of-accounts"
_ASKED = (r"\b(close (?:the )?(?:(?:fiscal |financial )?year|20\d\d(?![-./]\d))|year[- ]end closing|closing entry|"
          r"(?:mov(?:e[ds]?|ing)|transfer(?:s|red|ring)?)\b.*?\bto (?:retained earnings|(?:the )?(?:previous|prior|earlier) (?:years?|periods?)\b.{0,3}(?:profits?|results?|earnings))|"
          r"(?:current|this) year\W{0,2}s? result (?:line )?.*\b(?:not|isn.t) zero|"
          r"(?:lõpetus|lõpetamis|(?:majandus)?aasta lõpetamise )kan(?:net?|de\w*)|(?:sulge|lõpeta)(?:da)? (?:majandus)?aasta|"
          r"(?:majandus)?aasta lõpetamine|"
          r"eelmiste perioodide (?:jaotamata )?(?:kasum|kahjum)(?:isse|i kontole)|aruandeaasta (?:kasum|kahjum)\w*\b.*\b(?:üle )?kan(?:da|dmata|tud)|"
          r"(?:kanna|kanda|kantud)\b.*?\beelmiste perioodide (?:jaotamata )?(?:kasum|kahjum))\b")
_OTHER = (r"\b(month|payroll|customers?|orders?|projects?|sales|kuu|palga\w*|palk|klien\w*|tellimus\w*|projekt\w*|"
          r"laoseis\w*|inventuur\w*|müügiarve\w*)\b")


def matches(question, keywords):
    for text in (question, keywords):
        text = (text or "").casefold()
        if re.search(_OTHER, text):
            return False
        if re.search(_ASKED, text):
            return True
        # A question about the closing entry can mention the annual report or the Balance Sheet.
        if re.search(r"\b(ready for (?:the )?new year|add (?:a )?fiscal year|annual report|balance|"
                     r"uueks aastaks|(?:majandus)?aasta ?aruanne|saldo)\b", text):
            return False
    return False


def _text(language, key, **values):
    return say(language, "cmp.year_close." + key, **values)


def entry(make, rid):
    spec = {k: dict(type="date" if k == "date" else "string", label=" / ".join(_text(lang, k) for lang in ("en", "et")))
            for k in ("date", "result_account", "retained_account")}
    return make(rid, "modNL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)


def check_spec(spec, language, today):
    if "date" in spec and not year_check._valid(spec["date"]):
        raise reports.SpecError(_text(language, "bad_date"))
    for k in ("result_account", "retained_account"):
        if k in spec and (type(spec[k]) not in (str, int) or not re.fullmatch(r"[^,:\s]+", str(spec[k]))):
            raise reports.SpecError(_text(language, "bad"))


def headings(language, spec):
    return [_text(language, "year"), say(language, "cmp.object.result"), _text(language, "moved"),
            _text(language, "left"), say(language, "cmp.year.state"), _text(language, "entries")]


def excel_spec(field, value, language):
    return _text(language, field), value


class Unread(Exception):
    """A missing source must never turn into a zero balance."""


def _ledger(report, session, account, start, end):
    raw = report(postings._REPORT, dict(f4=account, sStartDate=start, sEndDate=end))
    amounts = defaultdict(lambda: _ZERO)
    try:
        for code, _, _, lines, _ in postings._blocks(raw):
            if code != account:
                raise ValueError
            for number, day, _, debit, credit, _ in lines:
                day = dates.to_wire("TransDate", day, lambda: dates.erp_format(session), date_only=True)
                if not start <= day <= end:
                    raise ValueError
                amounts[day, number] += (debit or _ZERO) - (credit or _ZERO)
    except (ValueError, ArithmeticError):
        raise Unread(postings._REPORT) from None
    return amounts


def _detail(language, day, number, amount):
    return f"{number} · {year_check._show(day)} · {amount_text(language, amount)}"


def _entries(language, amounts):
    return " / ".join(_detail(language, day, number, v) for (day, number), v in sorted(amounts.items()))


def _journal(read, day):
    by_number = defaultdict(list)
    try:
        for group in read("TRVc", "TransDate Number IntYc", f"{day}:{day}", lines=vat_check._LEDGER_LINES):
            by_number[group[0].get("Number")].append(group)
    except (erp.SignInAgain, erp.RestApiNotAllowed, erp.CompanyAccessError, control.Stopped):
        raise
    except (Unread, OSError, erp.HTTPException, erp.ErpError):
        return {}
    return by_number


def _movements(read, amounts, year, account, kinds, language):
    """TRVc can add the other accounts, but only the ledger decides how much moved."""
    details, closing, net = {}, {}, defaultdict(lambda: _ZERO)
    last_day = None
    for (day, number), amount in sorted(amounts.items()):
        details[day, number] = _detail(language, day, number, amount)
        if day != last_day:
            last_day, by_number = day, _journal(read, day)
        prefix, _, serial = number.rpartition(".")
        manual = prefix == year.get("YearCode")
        matches = []
        for group in by_number.get(serial, ()):
            if manual and group[0].get("IntYc") != year.get("IntYc"):
                continue
            active = [r for r in group if r.get("stp", "1") == "1" and r.get("ovst", "0") in ("", "0") and r.get("AccNumber")]
            own = [r for r in active if r["AccNumber"] == account]
            try:
                if own and sum(_value(r, "DebVal") - _value(r, "CredVal") for r in own) == amount:
                    matches.append(active)
            except ArithmeticError:
                matches = []
                break
        if len(matches) != 1:
            continue
        others = sorted({r["AccNumber"] for r in matches[0]} - {account})
        if others:
            details[day, number] += " · " + ", ".join(others)
        if manual and day == year["EndDate"] and profit_change._closes(matches[0], {account}, kinds):
            closing.update(dict.fromkeys(others, number))
            for code in others:
                net[code] += amount
    return details, {c: n for c, n in closing.items() if net[c]}       # not an entry that was taken back


def _accounts(report, read):
    chart = report(_CHART, {"flags[2]": "1"})
    cards = {r["AccNumber"]: r for r in read("AccVc", "AccNumber Comment AccType blockedFlag") if r.get("AccNumber")}
    # The sixth cell lists report rows. Books prints the table again after a heading.
    refs = {}
    for row in chart:
        cells = list(row.values())
        code = str(cells[0]).strip() if cells else ""
        if code in cards and code not in refs and len(cells) == 8:
            refs[code] = {c.strip() for c in str(cells[5] or "").split(",") if c.strip()}
    if not refs:
        raise Unread(_CHART if cards else "AccVc")
    kinds = {c: r.get("AccType", "0") for c, r in cards.items()}
    opened = {c: r.get("Comment", "") for c, r in cards.items() if r.get("blockedFlag", "0") in ("", "0")}
    return refs, kinds, opened


def _result_account(result, accounts, refs, opened, kinds, text):
    """The chart mixes several reports. Only compare rows on the chosen result account."""
    voters = defaultdict(set)
    for code in accounts:
        for row in refs.get(code, ()):
            voters[row].add(code)
    majority = {row for row, codes in voters.items() if len(codes) * 2 > len(accounts)}
    inferred = not result
    if inferred:
        candidates = sorted(c for c in opened.keys() - accounts.keys() if not majority.isdisjoint(refs.get(c, ())))
        if len(candidates) > 1:     # a cost or income account starts at zero in the new year
            candidates = [c for c in candidates if kinds[c] in ("3", "4")] or candidates
        if len(candidates) != 1:
            return None, text("choose", codes=", ".join(candidates), n=len(candidates)).strip()
        result, = candidates
    shared = majority.intersection(refs.get(result, ()))
    if result not in opened or result in accounts or not shared:
        key = "invalid" if result not in opened else "income" if result in accounts else "unrelated"
        return None, text(key, code=result)
    most = max(len(voters[r]) for r in shared)
    best = sorted(r for r in shared if len(voters[r]) == most)
    row = best[0]
    if any(voters[r] != voters[row] for r in best[1:]):
        return None, text("unclear")
    missing = sorted(c for c, (_, amount) in accounts.items() if amount and c not in voters[row])
    if missing:
        return None, text("omitted", row=row, codes=", ".join(missing[:10]))
    key = "common" if most == len(accounts) else "majority"
    return result, text(key, code=result, row=row) if inferred else None


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, rows, notes = text("name"), [], []
    result, retained = (str(spec.get(k, "")) for k in ("result_account", "retained_account"))
    name = ""
    results = []
    previous_left = None

    def read(reg, fields, period=None, **options):
        data = year_check._read(reader, reg, fields, {}, language, hr_gate, period, **options)
        if data is None:
            raise Unread(reg)
        return data

    def report(rid, fields):
        doc = remote_catalog.report(rid)
        if not doc or hr_gate(doc=doc) or reader.remaining() <= 0:
            raise Unread(rid)
        try:
            got = reports.run(doc, reader.session, fields, raw=True, timeout=min(60, reader.remaining()))
        except (erp.SignInAgain, erp.RestApiNotAllowed, erp.CompanyAccessError, control.Stopped):
            raise
        except (OSError, erp.HTTPException, erp.ErpError):
            raise Unread(rid) from None
        if got.get("error") in ("not_runnable", "access_denied", "stopped"):
            raise control.Stopped(got)
        if "error" in got or "records" not in got:
            raise Unread(rid)
        return got["records"]

    try:
        years = sorted(read("YearBlock", "StartDate EndDate YearCode IntYc"), key=lambda r: r["EndDate"], reverse=True)
        day = spec.get("date") or next((y["EndDate"] for y in years if y["EndDate"] < today.isoformat()), "")
        chosen = year_check._active(years, day)
        if len(chosen) != 1:
            return title, [], [text("calendar")]
        year, = chosen
        year_code = name = year.get("YearCode") or year["EndDate"]
        lock = max((r.get("TRLock", "") for r in read("DBLockBlock", "TRLock")), default="")
        info = next(iter(read("CYBlock", "CalcResAcc LYResAcc")), {})
        for key, field in (("result_account", "CalcResAcc"), ("retained_account", "LYResAcc")):
            if key not in spec and info.get(field):
                notes.append(text("info", label=text(key), code=info[field]))
        result, retained = result or info.get("CalcResAcc"), retained or info.get("LYResAcc")
        previous = [y for y in years if y["EndDate"] < year["StartDate"]]
        following = next((y for y in reversed(years) if y["StartDate"] > year["EndDate"]), None)
        first_line, first_total = None, _ZERO
        for current in [year, *previous[:1]]:
            end = current["EndDate"]
            name = current.get("YearCode") or end
            if reader.remaining() <= 0:
                raise Unread(profit_change._REPORT)
            doc = remote_catalog.report(profit_change._REPORT)
            if doc and (refusal := reports.gate(doc, reader.session)):
                raise control.Stopped(refusal)
            statement = profit_change._statement(reader, date.fromisoformat(current["StartDate"]), date.fromisoformat(end), hr_gate, all_accounts=True)
            if isinstance(statement, dict):
                raise control.Stopped(statement)
            if not statement:
                raise Unread(profit_change._REPORT)
            accounts, line = statement
            if current is year:
                turned = profit_change._turned(reader, hr_gate)
                if turned is None:
                    raise Unread("CYBlock")
                refs, kinds, opened = _accounts(report, read)
            if not accounts.keys() <= kinds.keys():
                raise Unread("AccVc")
            effects = profit_change._effects(accounts, {}, kinds, turned)
            total = sum((v for v, _ in effects.values()), _ZERO)
            if not line or not profit_change._proof(line, first_line, (total, first_total)):
                if current is not year:
                    raise Unread(profit_change._REPORT)
                rows.append([name, "", "", "", text("unknown"), ""])
                return title, rows, notes + [text("sign", year=name)]
            account, note = _result_account(result, accounts, refs, opened, kinds, text)
            if not account:
                if current is not year:
                    raise Unread(_CHART)
                rows.append([name, _printed(total), "", "", text("unknown"), ""])
                return title, rows, notes + [note]
            result = account
            if note:
                notes.append(note)
            # Reuse the requested year's entries when checking the year before.
            through = end
            if current is year and following:
                through = (date.fromisoformat(following["EndDate"]) - timedelta(days=1)).isoformat()
            ledger = _ledger(report, reader.session, result, current["StartDate"], through)
            amounts = {k: v for k, v in ledger.items() if k[0] <= end}
            details, closing = _movements(read, amounts, current, result, kinds, language)
            if current is year:
                first_line, first_total, first_accounts = line, total, accounts
                following_moves = {k: v for k, v in ledger.items() if following and k[0] >= following["StartDate"]}
                earlier = {k: v for k, v in amounts.items() if k[0] < end}
                if not previous or not sum(earlier.values()):
                    earlier = {}
                if "retained_account" not in spec and len(closing) == 1:
                    if retained:
                        notes.remove(text("info", label=text("retained_account"), code=retained))
                    retained, = closing
                    notes.append(text("before", code=retained, number=closing[retained]))
            else:
                previous_left = total - sum(amounts.values(), _ZERO)
            results.append((current, total, amounts, details, closing))
    except control.Stopped as exc:
        refusal = exc.refusal
        if results and refusal.get("error") in ("not_runnable", "access_denied"):
            notes.append(text("unchecked", year=name))
        elif refusal.get("error") == "not_runnable":
            return dict(refusal, id=ID, why=refusal["why"] + " " + text("manual"))
        else:
            return refusal
    except (erp.SignInAgain, erp.RestApiNotAllowed, erp.CompanyAccessError):
        raise
    except (Unread, profit_change.StatementLayoutError, OSError, erp.HTTPException, erp.ErpError, ArithmeticError) as exc:
        if results:
            notes.append(text("unchecked", year=name))
        else:
            source = str(exc) if isinstance(exc, Unread) else profit_change._REPORT if isinstance(exc, profit_change.StatementLayoutError) else "Books"
            reader.unread = [source]
            if name:
                rows.append([name, "", "", "", text("unknown"), ""])
            return title, rows, notes + [text("failed", source=source)]

    # A closing entry posted in the following year belongs to the previous result only on an exact match.
    matched = bool(earlier) and sum(earlier.values()) == previous_left
    if earlier and previous_left and not matched:
        # A company that always closes on the first day of the next year: the year before holds the entry of an even earlier one.
        prior, total, amounts, details, _ = results[1]
        older = [k for k in amounts if k[0] < prior["EndDate"]]
        if [*earlier.values()] == [previous_left + sum(amounts[k] for k in older)]:     # one entry, the whole result
            matched = True
            for key in older:
                del amounts[key], details[key]
    for current, total, amounts, details, closing in results:
        end = current["EndDate"]
        name = current.get("YearCode") or end
        later = following_moves if current is year else earlier
        if current is year and matched:
            for key in earlier:
                del amounts[key], details[key]
        moved = sum(amounts.values(), _ZERO)
        left = total - moved
        state = ("review" if sum(later.values()) and left else "open" if end >= today.isoformat() else "done" if not left
                 else "locked" if end <= lock else "partly" if moved else "todo")
        rows.append([name, _printed(total), _printed(moved), _printed(left), text(state), " / ".join(details.values())])
        if state == "review":
            key = "match" if current is not year and matched else "later"
            notes.append(text(key, year=name, entries=_entries(language, later)))
        if state == "locked":
            notes.append(text("lock", year=name))
        if current is year:
            if state == "partly" and closing:
                notes.append(text("changed", year=name))
            difference = left if state in ("partly", "todo") else None
        else:
            if left and not later:
                notes.append(text("first", year=name))
            if not retained and moved and len(closing) == 1:
                retained, = closing
                notes.append(text("before", code=retained, number=closing[retained]))
    if earlier and previous_left != 0 and not matched:
        difference = None
        if previous_left is None:
            prior_name = previous[0].get("YearCode") or previous[0]["EndDate"]
            notes.append(text("later", year=prior_name, entries=_entries(language, earlier)))

    if kinds[result] not in ("3", "4"):
        notes.append(text("carry", code=result))
    if not retained:
        notes.append(text("ask") + " · " + " / ".join(
            f"{c} {opened[c]} ({say(language, 'cmp.ledger.yes' if refs.get(c) else 'cmp.ledger.no')})"
            for c in sorted(opened.keys() - {result}) if kinds[c] == "2"))
    elif retained == result:
        notes.append(text("same"))
    elif retained in first_accounts:
        notes.append(text("income", code=retained))
    elif retained not in opened:
        notes.append(text("invalid", code=retained))
    elif not refs.get(retained):
        notes.append(text("missing", code=retained))
    elif difference:
        debit, credit = (result, retained) if difference > 0 else (retained, result)
        value = f"{abs(difference):.2f}"
        comment = text("comment", year=year_code)
        call = dict(register="TRVc", fields=dict(TransDate=year["EndDate"], Comment=comment), language=language,
                    rows=[dict(AccNumber=debit, DebVal=value), dict(AccNumber=credit, CredVal=value)])
        reader.closing_entry = dict(why=text("why"), calls=[call])
    return title, rows, notes + [text("owners")]
