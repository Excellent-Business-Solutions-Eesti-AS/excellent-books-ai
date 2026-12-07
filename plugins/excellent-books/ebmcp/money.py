"""Books money field names and lossless display padding."""

from decimal import MAX_PREC, Decimal, localcontext


FIELD_KEYS = frozenset({
    "price", "uprice", "exvatprice", "baseprice", "unitprice", "bankfeeval", "bankval",
    "payval", "curpayval", "recval", "sum", "sum0", "sum1", "sum2", "sum3", "sum4", "basesum",
    "basesum4", "suminccom", "vatval", "vatsum", "calcvatval", "debval", "credval",
    "curdebval", "curcredval",
})


def pad(value, *, decimal_comma=False):
    if type(value) not in (str, int, float):
        return value
    text = str(value).strip()
    if decimal_comma:
        text = text.replace(",", ".")
    try:
        amount = Decimal(text)
    except ArithmeticError:
        return value
    # Leave exceptional values and unreasonably large exponents untouched.
    if not amount.is_finite() or amount.adjusted() > 99:
        return value
    if amount.as_tuple().exponent <= -2:
        return text
    whole, _, fraction = format(amount, "f").partition(".")
    return f"{whole}.{fraction.ljust(2, '0')}"


def total(values):
    """Sum finite decimal inputs without the default 28-digit precision limit."""
    with localcontext(prec=MAX_PREC):
        return sum(values, Decimal(0))
