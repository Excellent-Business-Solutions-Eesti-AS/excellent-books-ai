"""One Profit & Loss per object and period. A comma in ObjStr would ask for the intersection."""
import re
from collections import Counter, defaultdict
from datetime import date
from functools import partial
from itertools import product

from . import item_overview, month_overview, profit_change, records, reports, vat_check
from .comparison_texts import amount_text, say
from .ledger_check import _ZERO, _printed
from .year_check import _read, _valid, time_limit

ID = "MCP/object-result"
_LEDGER = "NL/nominal-ledger-object-result"
_INCOME, _COST = "3", "4"
_ONE, _ALL, _MONTHS = 10, 45, 20
_LISTED = 40                # codes named for each type
_OBJECT = r"\b(objects?|tags?|departments?|cost cent(?:er|re)s?|kulukoh[at]\w*|objekt\w*|osakon\w*|silt\w*|sildid|sildi|märgend\w*)\b"
_RESULT = (r"\b(results?|profit|loss|income|costs?|expenses?|revenue|compare|comparison|how did|"
           r"tulem\w*|kasum\w*|kahjum\w*|tulu\w*|kulu\w*|võrdle\w*|kuidas lä(ks|heb))\b")
_OTHER = (r"\b(projects?|projekt\w*|fixed (?:objects?|assets?)|põhivara\w*|postings?|ledger|transactions?|budget\w*|balance sheet|gross profit|"
          r"kulum(?:i|it|ile|iga)?|simulatsioon\w*|depreciation|simulations?|kontokontroll\w*|account control|"
          r"pearaamat\w*|kande\w*|kanne|eelarve\w*|bilans\w*|müügikat\w*)\b")
_LABELS = {"object": "object.spec", "type": "object.type", "month": "late.spec.month", "months": "object.months",
           "from": "post.start", "until": "post.end", "previous_year": "excel.previous_year"}


def related_report(question, keywords):
    """The project and fixed asset reports carry the scope a ledger tag cannot express."""
    q = (question or keywords or "").casefold()
    if re.search(r"\bfixed (?:objects?|assets?)\b", q) and re.search(r"\b(sales?|sold|disposals?)\b", q):
        return "AT2", "disposals journal"
    if re.search(r"\b(projects?|projekt\w*)\b", q) and re.search(_RESULT, q):
        if re.search(rf"\b({month_overview._PERIOD}|days?|weeks?|quarters?|years?|q[1-4]|today|yesterday|"
                     r"päev\w*|nädal\w*|kvartal\w*|aasta\w*|mullu|täna|eile|(?:19|20)\d\d)\b", q):
            return "TS", "project transactions"
        return "TS", "project profit loss"


def matches(question, keywords):
    q = (question or keywords or "").casefold()
    if re.search(_OTHER, q):
        return False
    if re.search(r"\b(which|what|list|how many|millised|mis|mitu)\b", q) and re.search(r"\b((object|tag) types?|objektitüü\w*)\b", q):
        return True
    if re.search(_OBJECT, q):
        return bool(re.search(_RESULT, q))
    return bool(question and keywords and not re.search(_RESULT, q) and matches(keywords, ""))


def _text(language, key, **values):
    return say(language, "cmp.object." + key, **values)


def excel_spec(field, value, language):
    if isinstance(value, (list, tuple)):
        value = ", ".join(map(str, value))
    if field == "previous_year":
        value = reports._typed(value, "boolean")
    return say(language, "cmp." + _LABELS[field]), value


def entry(make, rid):
    types = {"from": "date", "until": "date", "previous_year": "boolean"}
    spec = {k: dict(type=types.get(k, "string"), label=" / ".join(say(lang, "cmp." + v) for lang in ("en", "et")))
            for k, v in _LABELS.items()}
    doc = make(rid, "modNL", *(_text(lang, k) for k in ("title", "question") for lang in ("en", "et")), _OBJECT, spec)
    doc["run_hint"] = ("Give object codes or names, or one type. Leave both out for counts and up to 40 codes "
                       "and names per type, including closed objects. "
                       "Use month or from and until. Default is year to date. For 2 to 12 months give months "
                       "as a list of YYYY-MM values. previous_year defaults to false for that list and true otherwise. "
                       "Use TS reports for projects.")
    return doc


def _periods(spec, today):
    from . import comparisons as cmp

    if "month" in spec:
        if spec.keys() & {"from", "until"} or not re.fullmatch(r"[0-9]{4}-[0-9]{2}", str(spec["month"])):
            raise ValueError
        start, end = vat_check._month(spec, today)
    elif spec.keys() & {"from", "until"}:
        if not all(_valid(spec.get(k)) for k in ("from", "until")):
            raise ValueError
        start, end = (date.fromisoformat(spec[k]) for k in ("from", "until"))
    else:
        start, end = today.replace(month=1, day=1), today
    if end < start or start > today or end == date.max:
        raise ValueError
    spans = [(start, end)]
    if cmp._previous(spec):
        spans.append((date.fromisoformat(cmp._last_year(start)), date.fromisoformat(cmp._last_year(end, end=True))))
    return spans


def _groups(spec, today):
    """Keep the caller's month order and the existing rules for last year's dates."""
    if "months" not in spec:
        return [("", _periods(spec, today))]
    months = spec["months"]
    if (not isinstance(months, list) or not 2 <= len(months) <= 12
            or not all(isinstance(m, str) for m in months) or len(set(months)) != len(months)
            or not spec.keys() & {"object", "type"} or spec.keys() & {"month", "from", "until"}):
        raise ValueError
    return [(m, _periods(dict(month=m, previous_year=spec.get("previous_year", False)), today)) for m in months]


def check_spec(spec, language, today):
    if str(spec.get("previous_year", True)).strip().lower() not in ("yes", "no", "true", "false", "1", "0", "on", "off"):
        raise reports.SpecError(_text(language, "previous"))
    try:
        _groups(spec, today)
    except (ValueError, TypeError, OverflowError):
        raise reports.SpecError(_text(language, "bad_months" if "months" in spec else "dates")) from None
    if spec.keys() & {"object", "type"}:
        value = spec.get("object", spec.get("type"))
        many = isinstance(value, (list, tuple))
        if (("type" in spec and ("object" in spec or many))
                or not all(isinstance(v, (str, int)) and not isinstance(v, bool) for v in (value if many else [value]))
                or not 1 <= len(item_overview._asked(value)) <= (1 if "type" in spec else item_overview.MOST)):
            raise reports.SpecError(_text(language, "choose"))


def headings(language, spec):
    if spec.keys() & {"object", "type"}:
        keys = ["column.code", "column.name", "object.income", "object.cost", "object.result"]
        if "months" in spec:
            keys.insert(2, "column.month")
        if reports._typed(spec.get("previous_year", "months" not in spec), "boolean"):
            keys += ["column.last_period", "column.change"]
        keys += ["lasts.remark"]
    else:
        keys = ["object.type", "column.name", "object.count"]
    return [say(language, "cmp." + k) for k in keys]


def _find(cards, typed):
    """Prefer a code to a name, and a full name to a unique prefix."""
    key = typed.casefold()
    return ([r for r in cards if r["Code"] == typed]
            or [r for r in cards if r["Code"].casefold() == key]
            or [r for r in cards if r.get("Comment", "").casefold() == key]
            or [r for r in cards if len(typed) >= 4 and r.get("Comment", "").casefold().startswith(key)])


def _call(report, code, span):
    """Keep the code with the call until the visible rows are known."""
    field = "ObjStr" if report == profit_change._REPORT else "f19"
    spec = {field: code, "sStartDate": str(span[0]), "sEndDate": str(span[1])}
    return code, dict(id=report, spec=spec)


def _figures(statements, accounts, kinds, unclear):
    """Keep reversals in their own class. A matching subtotal cannot vouch for a different final result."""
    lines = [final for _, final in statements]
    if len(lines) == 1:
        lines.append(None)
    if len({line[0] for line in lines if line}) > 1:
        return None
    if unclear:
        now, old = (line[1] if line else _ZERO for line in lines)
        values = ["", ""]
        totals = tuple(sum(pair, _ZERO) for pair in zip(*accounts.values()))
        if not profit_change._proof(*lines, totals) and not all(profit_change._named_result(v) for v in lines if v):
            return None
        if totals != (now, old):
            accounts = {}  # Do not explain a printed result with figures that disagree.
    else:
        income = sum((pair[0] for c, pair in accounts.items() if kinds[c] == _INCOME), _ZERO)
        cost = -sum((pair[0] for c, pair in accounts.items() if kinds[c] == _COST), _ZERO)
        now, old = income - cost, sum((pair[1] for pair in accounts.values()), _ZERO)
        if any(lines) and not profit_change._proof(*lines, (now, old)):
            return None
        values = [_printed(income + _ZERO), _printed(cost + _ZERO)]
    results = (now, old, now - old) if len(statements) == 2 else (now,)
    return values + [_printed(v + _ZERO) for v in results], accounts


def _detail(language, statements, accounts):
    word = partial(say, language)
    labels = [word("cmp.post.account"), word("cmp.result.now")]
    if len(statements) == 2:
        labels += [word("cmp.column.last_period"), word("cmp.column.change")]
    yield " · ".join(labels)
    for code in sorted(accounts, key=lambda c: (-abs(accounts[c][0] - accounts[c][1]), c))[:10]:
        name = next(side[code][0] for side, _ in statements if code in side)
        now, old = accounts[code]
        values = (now, old, now - old) if len(statements) == 2 else (now,)
        yield " · ".join([f"{code} {name}", *(amount_text(language, v + _ZERO) for v in values)])


def _one(reader, code, spans, kinds, turned, language, hr_gate):
    """Figures, statements, row remark and periods to inspect in the native report."""
    statements = []
    text = partial(_text, language)
    for span in spans:
        if reader.remaining() <= 0 or "," in code:
            return None, [], text("unread"), []
        try:
            statement = profit_change._statement(reader, *span, hr_gate, obj=code)
        except profit_change.StatementLayoutError:
            return None, [], text("unread"), [span]
        if isinstance(statement, dict):
            return None, [], profit_change._denied(ID, language, profit_change._REPORT, statement.get("why")), []
        if statement is None or reader.remaining() <= 0:
            return None, [], text("unread"), []
        statements.append(statement)
    # Books prints accounts without a figure too. They must not hide income and cost.
    codes = {c for side, _ in statements for c, (_, figure) in side.items() if figure}
    statements = [({c: v for c, v in side.items() if c in codes}, lines) for side, lines in statements]
    unclear = sorted(c for c in codes if kinds.get(c) not in (_INCOME, _COST))
    if codes and turned is None and not unclear:
        reason = say(language, "cmp.result.no_signs", name=say(language, "cmp.result.read_signs"))
        return None, [], reason, []
    effects = {}
    if turned is not None and codes <= kinds.keys():
        previous = statements[1][0] if len(statements) == 2 else {}
        effects = profit_change._effects(statements[0][0], previous, kinds, turned)
    figures = _figures(statements, effects, kinds, unclear)
    if figures is None:
        return None, [], text("mismatch"), spans
    remark = " ".join(text("classes" if c in kinds else "missing_account", code=c) for c in unclear)
    return figures, statements, remark, []


def _listing(cards, names, counts, language):
    """Keep whole object names and leave room for the number omitted."""
    grouped = defaultdict(list)
    closed = say(language, "cmp.column.closed").lower()
    for card in cards:
        group = grouped[card.get("OTCode", "")]
        if len(group) < _LISTED:
            label = " — ".join(filter(None, (card["Code"], card.get("Comment"))))
            group.append(label + (f" ({closed})" if card.get("TerminateFlag") == "1" else ""))
    left, remaining = 6000, len(cards)
    for kind in names:
        if not counts[kind]:
            continue
        labels = grouped[kind]
        after = remaining - counts[kind]
        tail = say(language, "cmp.way.more", n=after) if after else ""
        while True:
            omitted = counts[kind] - len(labels)
            more = [say(language, "cmp.way.more", n=omitted)] if omitted else []
            line = f"{kind or names[kind]}: " + ", ".join(labels + more)
            if len(line) + len(tail) <= left:
                yield line
                left -= len(line)
                remaining = after
                break
            if not labels:
                yield say(language, "cmp.way.more", n=remaining)
                return
            labels.pop()


def run(reader, spec, language, hr_gate, today, *, report_offered=None, where=None):
    from . import comparisons as cmp

    text = partial(_text, language)
    title, rows, notes = text("title"), [], []
    reader.check_company_access = True
    reader.unread = []
    reader.report_calls = []
    asked = item_overview._asked(spec.get("object", spec.get("type", [])))
    started = records._now()
    monthly = "months" in spec
    groups = _groups(spec, today)
    reader.deadline = min(reader.deadline, started + (_MONTHS if monthly else _ALL))
    header = headings(language, spec)
    blanks = [""] * (len(header) - (4 if monthly else 3))

    def read(reg, fields):
        return _read(reader, reg, fields, {}, language, hr_gate)

    with time_limit(reader, _ONE):
        cards = read("ObjVc", "Code Comment OTCode TerminateFlag")
        types = read("OTVc", "Code Comment") if "object" not in spec else []
    failed = [reg for reg, data in (("ObjVc", cards), ("OTVc", types))
              if data is None or any(not r.get("Code") for r in data)]
    if failed:
        reader.unread = [f"{name} {month}" if month else name for month, _ in groups for name in (asked or failed)]
        if "object" in spec:
            rows = [(name, "", *([month] if month else []), *blanks, say(language, "cmp.wait.unread", source="ObjVc"))
                    for month, _ in groups for name in asked]
        return title, rows, [say(language, "cmp.asset.unread", names=", ".join(reader.unread))]
    if not asked:
        counts = Counter(c.get("OTCode", "") for c in cards)
        names = {t["Code"]: t.get("Comment", "") for t in types}
        names.update((k, "") for k in counts if k and k not in names)
        hint = text("choose")
        if counts[""]:
            names[""] = text("untyped")
            hint += " " + text("by_code")
        listed = _listing(cards, names, counts, language)
        return title, [(k, v, counts[k]) for k, v in names.items()], [hint, *listed]

    selected = {}
    for name in asked:
        found = _find(types if "type" in spec else cards, name)
        if not found and "object" in spec and re.fullmatch(r"[\w./-]+", name):
            # Books can put a contact code directly on ledger lines without an object card.
            selected[name] = {}
        elif not found:
            notes.append(say(language, "cmp.item.missing", items=name))
        elif len(found) > 1:
            choices = ", ".join(f"{r['Code']} {r.get('Comment', '')}" for r in found[:10])
            notes.append(text("several", name=name, choices=choices))
        elif "type" in spec:
            selected = {c["Code"]: c for c in cards if c.get("OTCode") == found[0]["Code"]}
            if not selected or len(selected) > item_overview.MOST:
                return title, [], [text("size", n=len(selected))]
        else:
            selected[found[0]["Code"]] = found[0]
    if not selected:
        return title, [], notes

    if monthly:
        fit = 60 // (len(selected) * len(groups[0][1]))
        if len(groups) > fit:
            raise reports.SpecError(text("month_limit", n=fit))
        notes.append(text("month_detail"))
    else:
        if len(selected) == 1:
            reader.deadline = min(reader.deadline, started + _ONE)
        title += " · " + " / ".join(profit_change._named(*span) for span in groups[0][1])
    notes.append(text("overlap"))
    with time_limit(reader, _ONE):
        turned = profit_change._turned(reader, hr_gate)
        chart = read("AccVc", "AccNumber AccType")
    if "AccVc" in reader.denied_registers:
        return profit_change._denied(ID, language, "AccVc")
    kinds = {r.get("AccNumber"): r.get("AccType", "0") for r in chart or []}
    empty, empty_last, nothing, denials = [], [], [], []
    for (month, spans), (code, card) in product(groups, selected.items()):
        label = f"{code} {month}" if month else code
        remarks = [say(language, "cmp.column.closed")] if card.get("TerminateFlag") == "1" else []
        with time_limit(reader, _ONE):
            figures, statements, reason, fallback = _one(reader, code, spans, kinds, turned, language, hr_gate)
            if not card and figures is not None and not any(side for side, _ in statements):
                nothing.append(code)
            if not card:
                remarks.append(text("no_card"))
            if isinstance(reason, dict):
                denials.append(reason)
                reason = reason["why"]
            if reason:
                remarks.append(reason)
            if figures is None:
                reader.unread.append(label)
                values = blanks
            else:
                values, accounts = figures
            row = (code, card.get("Comment", ""), *([month] if month else []), *values, " ".join(remarks))
            rows.append(row)
            if where:
                printed = dict(zip(header, row))
                if not cmp._exact([printed], where, code_fields=(header[0],))(printed):
                    continue
            if figures is None:
                room = 3 - len(reader.report_calls)
                if not monthly and room and fallback and report_offered and report_offered(profit_change._REPORT, reader.session):
                    reader.report_calls.extend(_call(profit_change._REPORT, code, s) for s in fallback[:room])
                continue
            if not statements[0][0]:
                empty.append(code)
            elif len(statements) == 2 and not statements[1][0]:
                empty_last.append(code)
            if not monthly and len(selected) == 1:
                if accounts:
                    notes.extend(_detail(language, statements, accounts))
                if report_offered and report_offered(_LEDGER, reader.session):
                    reader.report_calls.append(_call(_LEDGER, code, spans[0]))
                    if len(spans) == 2 and any(old and not now for now, old in accounts.values()):
                        reader.report_calls.append(_call(_LEDGER, code, spans[1]))
    if denials and len(denials) == len(rows):
        return denials[0]
    # Name what holds for the whole question. A single empty month shows its zeros in the row.
    nothing, empty, empty_last = ([c for c, n in Counter(codes).items() if n == len(groups)] for codes in (nothing, empty, empty_last))
    if nothing:                 # no card and no posting: a wrong code
        rows = [row for row in rows if row[0] not in nothing]
        empty = [c for c in empty if c not in nothing]
        notes.append(say(language, "cmp.item.missing", items=", ".join(nothing)))
    for key, codes in (("empty", empty), ("empty_last", empty_last)):
        if codes:
            notes.append(text(key, names=", ".join(codes)) if len(codes) <= 5 else text(key + "_count", n=len(codes)))
    if reader.unread:
        notes.append(say(language, "cmp.asset.unread", names=", ".join(reader.unread)))
    return title, rows, notes
