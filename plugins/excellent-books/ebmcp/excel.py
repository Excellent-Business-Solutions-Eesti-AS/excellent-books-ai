"""Write Excel downloads. Only fixed markup and cell references enter XML tags."""
import re
from datetime import date
from decimal import Decimal
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from .report_html import has_leading_zero, to_number


_NUMBER = re.compile(r"-?(?:[0-9]+|[0-9]{1,3}([ \xa0\u202f])[0-9]{3}(?:\1[0-9]{3})*)(?:[.,][0-9]+)?")
_AMBIGUOUS = re.compile(r"-?[0-9]{1,3}[.,][0-9]{3}")
_ISO = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_LOCAL = re.compile(r"[0-9]{2}\.[0-9]{2}\.[0-9]{4}")
_INVALID_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")
_EXCEL_ESCAPE = re.compile(r"_(?=x[0-9a-fA-F]{4}_)")


def _date(value: str) -> date:
    if value[2] == ".":
        value = value[6:] + "-" + value[3:5] + "-" + value[:2]
    return date.fromisoformat(value)


def _kind(value, declared_number=False) -> str:
    s = str(value)
    if isinstance(value, float) and "e" in s:
        # Count digits in the value, even when Python prints a small float as 1e-05.
        s = format(Decimal(s), "f")
    if len(s) == 10 and (_ISO.fullmatch(s) or _LOCAL.fullmatch(s)):
        try:
            if _date(s) >= date(1900, 3, 1):
                return "local" if s[2] == "." else "iso"
        except ValueError:
            pass
        return "text"

    # The report parser also understands accounting notation and mixed separators.
    # First check that this printed value is safe to convert.
    # At most 15 digits, four grouping spaces, a sign and a decimal separator.
    if len(s) > 21 or not _NUMBER.fullmatch(s):
        return "text"
    if not declared_number and isinstance(value, str) and _AMBIGUOUS.fullmatch(s):
        return "text"
    digits = s.lstrip("-").replace(" ", "").replace("\xa0", "").replace("\u202f", "")
    if has_leading_zero(digits) or len(digits.replace(".", "").replace(",", "")) > 15:
        return "text"
    return "number"


def _column_kind(column, rows, declared=None):
    if declared == "text":
        return "text"
    kind = None
    for row in rows:
        value = row.get(column)
        if value is None or value == "":
            continue
        current = _kind(value, declared == "number")
        if current == "text" or (kind and current != kind):
            return "text"
        kind = current
    return kind or "text"


def _text(value: str) -> str:
    s = _INVALID_XML.sub("", value)
    # Count supplementary characters twice. Cut before adding XML or Excel escapes.
    if len(s) > 16383:
        s = s[:32767].encode("utf-16-le")[:65534].decode("utf-16-le", errors="ignore")
    if "_x" in s:
        s = _EXCEL_ESCAPE.sub("_x005F_", s)
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\r", "&#13;")


def _letter(n: int) -> str:
    result = ""
    while n:
        n, remainder = divmod(n - 1, 26)
        result = chr(65 + remainder) + result
    return result


def _row(n, letters, kinds, values, heading=False):
    cells = []
    for letter, kind, value in zip(letters, kinds, values):
        if value is None or value == "":
            continue
        ref = f"{letter}{n}"
        if kind == "text":
            style = ' s="1"' if heading else ""
            cells.append(f'<c r="{ref}"{style} t="inlineStr"><is>'
                         f'<t xml:space="preserve">{_text(str(value))}</t></is></c>')
        elif kind == "number":
            number = to_number(value.replace("\u202f", " ")) if isinstance(value, str) else value
            # Keep the printed decimals: an item code 1.10 is not 1.1.
            # A float is a report's amount, already read from "1 234,50".
            decimals = (len(re.split("[.,]", value)[1]) if isinstance(value, str) and re.search("[.,]", value)
                        else 2 if isinstance(value, float) and round(value, 2) == value else 0)
            style = f' s="{2 + decimals}"' if decimals else ""
            cells.append(f'<c r="{ref}"{style}><v>{number}</v></c>')
        else:
            # The 1900 system counts a fictitious leap day before our earliest date.
            serial = (_date(value) - date(1899, 12, 30)).days
            cells.append(f'<c r="{ref}" s="2"><v>{serial}</v></c>')
    return f'<row r="{n}">{"".join(cells)}</row>'.encode("utf-8")


_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
_PACKAGE = "http://schemas.openxmlformats.org/package/2006"
_TYPE = "application/vnd.openxmlformats-officedocument.spreadsheetml"
_TYPES = f"""<Types xmlns="{_PACKAGE}/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="{_TYPE}.sheet.main+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="{_TYPE}.styles+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="{_TYPE}.worksheet+xml"/>
  <Override PartName="/xl/worksheets/sheet2.xml" ContentType="{_TYPE}.worksheet+xml"/>
</Types>"""
_ROOT_RELS = f"""<Relationships xmlns="{_PACKAGE}/relationships">
  <Relationship Id="rId1" Type="{_REL}/officeDocument" Target="xl/workbook.xml"/>
</Relationships>"""
_BOOK_RELS = f"""<Relationships xmlns="{_PACKAGE}/relationships">
  <Relationship Id="rId1" Type="{_REL}/worksheet" Target="worksheets/sheet1.xml"/>
  <Relationship Id="rId2" Type="{_REL}/worksheet" Target="worksheets/sheet2.xml"/>
  <Relationship Id="rId3" Type="{_REL}/styles" Target="styles.xml"/>
</Relationships>"""
_DECIMALS = range(1, 15)      # at most 15 digits, one of them before the separator
_STYLES = f"""<styleSheet xmlns="{_MAIN}">
  <numFmts count="{1 + len(_DECIMALS)}"><numFmt numFmtId="164" formatCode="yyyy-mm-dd"/>
    {"".join(f'<numFmt numFmtId="{164 + d}" formatCode="0.{"0" * d}"/>' for d in _DECIMALS)}</numFmts>
  <fonts count="2">
    <font><sz val="11"/><name val="Calibri"/></font>
    <font><b/><sz val="11"/><name val="Calibri"/></font>
  </fonts>
  <fills count="2"><fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill></fills>
  <borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="{3 + len(_DECIMALS)}">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/>
    <xf numFmtId="164" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>
    {"".join(f'<xf numFmtId="{164 + d}" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>'
             for d in _DECIMALS)}
  </cellXfs>
  <cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
</styleSheet>"""
_VIEWS = """<sheetViews><sheetView workbookViewId="0">
  <pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>
  <selection pane="bottomLeft" activeCell="A2" sqref="A2"/>
</sheetView></sheetViews>"""


def _book(last, end):
    names = ""
    if last:
        names = ('<definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">'
                 f"Data!$A$1:${last}${end}</definedName></definedNames>")
    return f"""<workbook xmlns="{_MAIN}" xmlns:r="{_REL}">
      <bookViews><workbookView/></bookViews>
      <sheets><sheet name="Data" sheetId="1" r:id="rId1"/>
        <sheet name="Info" sheetId="2" r:id="rId2"/></sheets>
      {names}
    </workbook>"""


def _widths(widths):
    cols = "".join(f'<col min="{i}" max="{i}" width="{width}" customWidth="1"/>'
                   for i, width in enumerate(widths, 1))
    return f"<cols>{cols}</cols>".encode()


def _width(column, sample):
    longest = max((len(str(row.get(column, ""))) for row in sample), default=0)
    return min(60, max(14, len(column) + 5, longest + 2))


def _part(path):
    entry = ZipInfo(path, (1980, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o600 << 16
    entry.compress_type = ZIP_DEFLATED
    return entry


def workbook(columns: list[str], rows: list[dict], info: list[tuple[str, str]], *,
             headings: dict[str, str] | None = None, kinds: dict[str, str] | None = None) -> bytes:
    """Return all rows or fail before writing if either worksheet would overflow."""
    end = len(rows) + 1
    if len(columns) > 16384 or end > 1048576 or len(info) > 1048576:
        raise ValueError("Excel worksheet limit exceeded (1,048,576 rows or 16,384 columns)")

    letters = [_letter(i) for i in range(1, len(columns) + 1)]
    last = letters[-1] if letters else ""
    kinds = [_column_kind(col, rows, (kinds or {}).get(col)) for col in columns]
    start = f'<worksheet xmlns="{_MAIN}">'.encode()
    result = BytesIO()
    with ZipFile(result, "w") as archive:
        archive.writestr(_part("[Content_Types].xml"), _TYPES)
        archive.writestr(_part("_rels/.rels"), _ROOT_RELS)
        archive.writestr(_part("xl/workbook.xml"), _book(last, end))
        archive.writestr(_part("xl/_rels/workbook.xml.rels"), _BOOK_RELS)
        archive.writestr(_part("xl/styles.xml"), _STYLES)
        with archive.open(_part("xl/worksheets/sheet1.xml"), "w") as sheet:
            sheet.write(start)
            if columns:
                sheet.write(_VIEWS.encode())
                sample = rows[:100]
                sheet.write(_widths(_width(col, sample) for col in columns))
            sheet.write(b"<sheetData>")
            if columns:
                # Books can print the same label above columns with distinct record keys.
                labels = [headings.get(k, k) for k in columns] if headings else columns
                sheet.write(_row(1, letters, ["text"] * len(columns), labels, heading=True))
                for n, row in enumerate(rows, 2):
                    sheet.write(_row(n, letters, kinds, map(row.get, columns)))
            sheet.write(b"</sheetData>")
            if columns:
                sheet.write(f'<autoFilter ref="A1:{last}{end}"/>'.encode())
            sheet.write(b"</worksheet>")
        with archive.open(_part("xl/worksheets/sheet2.xml"), "w") as sheet:
            label_width = max((len(label) + 3 for label, _ in info), default=24)
            sheet.write(start + _widths([min(100, max(24, label_width)), 60]) + b"<sheetData>")
            for n, pair in enumerate(info, 1):
                kind = "number" if type(pair[1]) in (int, float) else "text"
                sheet.write(_row(n, "AB", ("text", kind), pair))
            sheet.write(b"</sheetData></worksheet>")
    return result.getvalue()
