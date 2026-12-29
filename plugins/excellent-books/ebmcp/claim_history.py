"""Suggest accounts and VAT codes from lines of confirmed expense claims."""

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class Past:
    claim: int
    day: str
    person: str
    name: str
    supplier: str
    supplier_name: str
    text: str
    account: str
    vat: str


@dataclass(frozen=True)
class Rate:
    code: str
    # IncVatpr is the VAT share of the VAT-inclusive total (20% VAT gives 16.666667).
    # With only ExVatpr, the caller supplies 100 * ex / (100 + ex).
    percent: Decimal
    valid_from: str
    valid_until: str


@dataclass(frozen=True)
class Found:
    value: str
    claim: int | None  # None when only the printed VAT amount identifies the code.
    earlier: int


@dataclass(frozen=True)
class Choice:
    account: str
    vat: str
    times: int
    claim: int


def _fold(value: str) -> str:
    return " ".join(value.casefold().split())


def matching(past: list[Past], supplier: str, supplier_name: str, text: str) -> list[Past]:
    code = _fold(supplier)
    for field, value in (("supplier", supplier), ("supplier_name", supplier_name), ("text", text)):
        key = _fold(value)
        # The same name under another supplier code is another supplier.
        matches = [line for line in past if key and _fold(getattr(line, field)) == key
                   and (not code or _fold(line.supplier) in ("", code))]
        if matches:
            return matches
    return []


def _agreed(lines: list[Past], field: str) -> Found | None:
    """Use all claims for a shared supplier name or text, otherwise the newest three."""
    known = [line for line in lines if getattr(line, field).strip()]
    newest = sorted({(line.day, line.claim) for line in known}, reverse=True)[:3]
    shared = len({_fold(line.supplier) for line in lines if line.supplier.strip()}) > 1
    values = {getattr(line, field) for line in known if shared or (line.day, line.claim) in newest}
    if len(values) != 1:
        return None
    value = values.pop()
    return Found(value, newest[0][1], len({line.claim for line in known if getattr(line, field) == value}) - 1)


def account(lines: list[Past]) -> Found | None:
    return _agreed(lines, "account")


def valid_on(rate: Rate, day: str) -> bool:
    return rate.valid_from <= day and (not rate.valid_until or day <= rate.valid_until)


def vat_code(lines: list[Past], account: str, rates: list[Rate], day: str,
             total: Decimal | None, vat_sum: Decimal | None) -> Found | None:
    same = [line for line in lines if line.account == account]
    found = _agreed(same, "vat")
    valid = [r for r in rates if valid_on(r, day)]
    if found and any(r.code == found.value and (total is None or vat_sum is None or not vat_differs(r, total, vat_sum))
                     for r in valid):
        return found
    if total is None or vat_sum is None:
        return None
    used = {line.vat for line in same if line.vat.strip()}
    fits = {r.code for r in valid if r.code in used and not vat_differs(r, total, vat_sum)}
    if len(fits) == 1:
        return Found(fits.pop(), None, 0)
    return None


def vat_differs(rate: Rate, total: Decimal, vat_sum: Decimal) -> bool:
    expected = (total * rate.percent / 100).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return abs(expected - vat_sum) > Decimal("0.02")


def choices(lines: list[Past]) -> list[Choice]:
    pairs: dict[tuple[str, str], set[tuple[str, int]]] = {}
    for line in lines:
        if line.account.strip():
            pair = (line.account, line.vat if line.vat.strip() else "")
            pairs.setdefault(pair, set()).add((line.day, line.claim))
    ranked = sorted(pairs, key=lambda pair: (len(pairs[pair]), max(pairs[pair])), reverse=True)
    return [Choice(*pair, len(pairs[pair]), max(pairs[pair])[1]) for pair in ranked[:5]]
