"""Compare counts with the quantities saved on the same stocktaking."""
import re
from decimal import Decimal
from functools import partial

from . import reports
from .comparison_texts import decimal_sign, say
from .stock_answers import _number
from .year_check import _read, _show, _valid, time_limit

ID = "MCP/stocktaking-differences"
_REG = "StockTakeVc"
_NUMBER = re.compile(r"[1-9][0-9]*")
_HEAD = "SerNr TransDate OKFlag Location"
_LINES = "ArtCode Qty InStock SerialNr Location"
_ASKED = r"\b(stock[ -]?taking|stock count|inventory count|count differ\w* from (?:the )?books|inventuur\w*|lugemata artiklid)\b"
DOCUMENTS = (r"\b(stock[ -]?takings|(?:stock|inventory) counts|stocktaking (?:list|documents?)|inventuur(?:e|id)|"
             r"inventuur\w* (?:nimekir\w*|loetelu|dokumendid))\b")
_OTHER = (r"\b(unconfirmed|pending|unapproved|not (?:yet )?confirmed|history|fixed assets?|how (?:to|do|can)|"
          r"create|enter|count sheets?|inventuuriks leht\w*|lugemisleh\w*|millise kuupäevaga|"
          r"kinnitamata|ajalugu|põhivara\w*|kuidas|koosta|sisesta)\b|" + DOCUMENTS)


def matches(question, keywords):
    return bool(re.search(_ASKED, f"{question or ''} {keywords or ''}", re.I)
                and not re.search(_OTHER, question or keywords or "", re.I))


def text(language, key, **values):
    return say(language, "cmp.stocktaking." + key, **values)


def entry(make, rid):
    label = " / ".join(text(lang, "number") for lang in ("en", "et"))
    return make(rid, "modIN", *(text(lang, key) for key in ("name", "question") for lang in ("en", "et")),
                _ASKED, {"number": dict(type="integer", label=label)})


def check_spec(spec, language, today):
    if "number" in spec and not _NUMBER.fullmatch(str(spec["number"])):
        raise reports.SpecError(text(language, "bad"))


def headings(language, spec):
    return [say(language, "cmp.column.item"), say(language, "cmp.column.warehouse"), text(language, "serial"),
            text(language, "counted"), text(language, "books"), say(language, "cmp.column.difference"),
            say(language, "cmp.lasts.remark")]


def excel_spec(field, value, language):
    return text(language, "number"), value


def _quantity(row, field):
    if field in row:
        try:
            value = Decimal(row[field])
            if value.is_finite():
                return value
        except ArithmeticError:
            pass


def _compare(rows, language):
    t = partial(text, language)
    counted = any("Qty" in row for row in rows)
    differences, uncertain, equal = [], [], []
    for row in rows:
        qty, stock = _quantity(row, "Qty"), _quantity(row, "InStock")
        line = [row.get(k, "") for k in ("ArtCode", "Location", "SerialNr")]
        line.extend(float(v) if v is not None else "" for v in (qty, stock))
        if stock is None or qty is None:
            remark = ""
            if stock is None:
                remark = t("unknown")
            elif "Qty" in row:
                remark = t("invalid")
            elif counted:
                remark = t("zero", difference=decimal_sign(language, _number(-stock)))
            uncertain.append(line + ["", remark])
        else:
            difference = qty - stock
            (differences if difference else equal).append(line + [float(difference), ""])
    differences.sort(key=lambda row: -abs(row[5]))
    if uncertain and len(uncertain) == len(rows):
        notes = [t("all_unknown", n=len(rows))]
    else:
        notes = [t("counts", different=len(differences), unknown=len(uncertain), same=len(equal))]
    if rows and not counted:
        notes.append(t("none" if rows[0].get("OKFlag") == "1" else "pending"))
    return differences + uncertain + equal, notes


def run(reader, spec, language, hr_gate, today):
    t = partial(text, language)
    read = partial(_read, reader, _REG, _HEAD, spec, language, hr_gate)

    def incomplete():
        reader.unread = [_REG]
        notes = [t("incomplete", source=_REG)]
        if "number" not in spec:
            notes.append(t("specify"))
        return t("name"), [], notes

    with time_limit(reader, 20):
        if "number" in spec:
            number = str(spec["number"])
        else:
            headers = read(record_cap=5000)
            if headers is None or any(not _valid(h.get("TransDate")) or not _NUMBER.fullmatch(h.get("SerNr", ""))
                                      for h in headers):
                return incomplete()
            if not headers:
                return t("name"), [], [t("empty")]
            number = max(headers, key=lambda h: (h["TransDate"], int(h["SerNr"])))["SerNr"]
        documents = read(number, lines=_LINES, record_cap=1)
        if not documents:
            if documents is None or "number" not in spec:
                return incomplete()
            return t("name"), [], [t("missing", number=number)]
        head = documents[0][0]
        if head.get("SerNr") != number or not _valid(head.get("TransDate")):
            return incomplete()

    status = t("confirmed" if head.get("OKFlag") == "1" else "draft")
    title = t("title", number=number, date=_show(head["TransDate"]), status=status)
    # A document without lines yields its header alone.
    rows = [r for r in documents[0] if any(k in r for k in ("ArtCode", "SerialNr", "Qty", "InStock"))]
    values, notes = _compare(rows, language)
    return title, values, [*notes, t("effect")]
