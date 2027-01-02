"""Find reports and registers in the signed catalogue already held by this connector."""

# Ported from excellent-knowledge-mcp-server/books/books_catalog.py at 2c1e491.
# Follow-up: Knowledge should import this copy so both connectors share one search.

from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from threading import Lock

from . import comparisons, records, remote_catalog, reports, supplier_prepayments

_WORD = re.compile(r"\w+", re.UNICODE)
_TARGET = re.compile(r"(?:→|->)\s*([A-Za-z0-9_]+/[a-z0-9-]+|REST\b.*)$")
_MIN_STEM = 4           # "line" must reach "lines"; three letters would match far too much
_WEAK = 0.55            # below this the top match gets a hint instead of confidence
_ROUTING = 0.5          # a not_for line must clearly match before it moves anything
_ROUTE_TO = 1.5         # routing nudges; it must never outweigh answering the question
_ROUTE_AWAY = 2.0
_HAND_OVER = 2.0        # a refused match below this is noise, not a question to hand over
RUN_CARDS = 2           # the top runnable reports carry what running them needs

_STOPWORDS = frozenset("""
a an and are as at be by do does did for from give had has have how i in is it its me my of on
or our show tell that the their them there these this to us was we were what when which who why
with you your
ja ning või kas kui see selle seda need on oli ei mis kes kus palju mul meil meie oma
""".split())

# Older catalogues name countries in the titles without declaring country_words.
_COUNTRIES = frozenset("""
argentina australia belarus bolivia britain croatia denmark estonia finland france
germany guatemala honduras hungary italy kenya latvia lithuania malaysia mexico namibia
nicaragua norway panama paraguay philippines poland portugal russia salvador serbia slovenia
spain sweden uae uk ukraine uruguay zimbabwe
argentiina austraalia valgevene boliivia suurbritannia horvaatia taani eesti soome prantsusmaa
saksamaa ungari itaalia keenia läti leedu malaisia mehhiko namiibia norra paraguai filipiinid
poola venemaa sloveenia hispaania rootsi ukraina uruguai meremaa
""".split())
_COUNTRY_PHRASES = ({"new", "zealand"}, {"uus", "meremaa"}, {"el", "salvador"}, {"costa", "rica"},
                    {"south", "africa"}, {"lõuna", "aafrika"}, {"united", "kingdom"},
                    {"united", "states"}, {"united", "arab", "emirates"})


# Match whole English nouns and Estonian stems. A module supplies the subject
# omitted from short titles such as "Disposals Journal" in Fixed Assets.
_TOPICS = {
    "project": ("ts", r"projects?\b|jobs?\b|projekt"),
    "object": ("", r"objects?\b|tags?\b|objekt"),
    "asset": ("at2", r"assets?\b|depreciation\b|põhivara|amortisatsioon"),
    "quote": ("qt", r"quotes?\b|quotations?\b|(?:hinna)?pakkumi"),
    "purchase order": ("po", r"(?:purchase|supplier) orders?\b|ostutellimu"),
    "sales order": ("so", r"(?:sales|customer) orders?\b|müügitellimu"),
    "delivery": ("", r"deliver(?:y|ies)\b|lähetus|saateleh"),
    "goods receipt": ("", r"goods receipts?\b|(?:lao)?sissetulek"),
    "stocktaking": ("", r"stock[ -]?(?:taking|count)|inventuur"),
    "price list": ("", r"price[ -]?lists?\b|hinnakir"),
    "discount": ("", r"discounts?\b|allahind|hinnaaland|soodustu"),
    "contract": ("co", r"contracts?\b|leping"),
    "payment": ("", r"payments?\b|tasumis|tasumine|makse(?:d|te|id|\b)"),
    "receipt": ("", r"(?<!goods )receipts?\b|laekumi"),
    "vat": ("", r"vat\b|käibemaks|km\b|kmd\b"),
    "supplier": ("pl po", r"suppliers?\b|vendors?\b|purchases?\b|payables?\b|tarnija|hankija|ostu"),
    "customer": ("sl so", r"customers?\b|clients?\b|sales?\b|receivables?\b|klien|müük|müügi(?!mees|esindaja|inim)"),
}
_TOPIC_PATTERNS = [(name, modules.split(), re.compile(r"\b(?:" + pattern + ")"))
                   for name, (modules, pattern) in _TOPICS.items()]
_SIDES = {"supplier", "customer"}
_TITLE_ALIASES = {"salesman": "salesperson", "quotation": "quote", "quotations": "quotes"}


def _topics(text, module=""):
    text = text.casefold()
    code = (module or "").casefold().removeprefix("mod")
    return frozenset(name for name, modules, pattern in _TOPIC_PATTERNS
                     if code in modules or pattern.search(text))


def _topic_factor(asked, offered):
    subjects = asked - _SIDES
    sides = asked & _SIDES
    factor = 1.0
    if subjects:
        if subjects & offered:
            factor += len(subjects & offered) / len(subjects)
        else:
            factor = 0.45 if offered - _SIDES else 0.75
    if sides and offered & _SIDES:
        if not sides & offered:
            return factor * 0.2
        factor *= 1.3 if sides <= offered else 1.0
    return factor


# What customers ask about that Excellent Books does not have.
_PAYROLL = ("payroll", "salary", "salaries", "wages", "payslip", "palga", "palgad", "töötasu")
NOT_IN_BOOKS = [
    {"words": ("opportunit", "müügivõimalus", "pipeline", "müügitoru", "müügitsük"),
     "say": ("Excellent Books has no sales-opportunities register. A sales pipeline is usually "
             "kept as Activities with the Company Workflow view (in Estonian Töövoo vaade, the "
             "müügitoru — https://www.excellent.ee/kasutajatugi/muugitoru-ehk-muugitsukli-"
             "ulevaate-seadistamine/). Answer the rest of the question and say this part plainly; "
             "do not look further for an opportunities register.")},
    {"words": _PAYROLL,
     "say": ("HR and payroll are not available through this connector. Say so and point the person to "
             "Excellent Books itself.")},
]

# Short questions where words shared with other entries outweigh the right one. A ready answer still goes before these.
_INVOICE_NUMBER = r"(?:no\.? |nr\.? |number )?(?=[\w/-]*\d)[\w/-]+"
_ADVANCE = r"\b(?:pre[ -]?payments?|advances?|ettemaks\w*|avanss\w*)\b"
_REVERSAL = (r"^(?!.*\b(?:reverse charge|pöördmaks|arve|invoice|payment|receipt|order|tellimus|laekumi|tasumi))"
             r"(?=.*\b(?:reverse|reversal of|undo|take back|tühista|võta\b.*\btagasi|tee\b.*\b(?:tagasikanne|storno)|storneeri)\b)"
             r"(?=.*\b(?:[0-9]+/|\w+\.)[0-9]+\b)")
_FULL_HISTORY = r"\b(?:full (?:\w+ ){0,2}history|(?:kogu|täielik) (?:\w+ ){0,2}ajalugu)\b"
_SUPPLIER = r"\b(?:suppliers?\b|vendors?\b|tarnija|hankija)"
_UNPAID_ADVANCE = (r"^(?!.*\b(?:customers?\b|clients?\b|klien))(?=.*" + _SUPPLIER + r").*\b"
                   r"(?:(?:unpaid|outstanding) (?:(?:supplier|vendor) )?(?:advance|prepayment) invoices?\b"
                   r"|(?:tasumata|maksmata) (?:(?:tarnija|hankija)\w* )?ettemaksuarv\w*)")
_OPEN_ADVANCE = r"\b(?:unused|remaining|available|balances?|open|outstanding|kasutamata|avatud|alles|(?:ettemaksu)?jää[kg]\w*)\b"
_BALANCE_WORD = (r"suppliers?|vendors?|list|much|there|any|still|remain|right|now|today|"
                 r"tarnija\w*|hankija\w*|millis\w*|summas|näita|veel|juures|tehtud|makstud|praegu")
_CREDIT = r"\b(?:credit (?:notes?|memos?)|kreeditarv\w*)\b"
_RETURN = r"\b(?:return(?:s|ed)?|(?:kauba|kliendi)?tagasta?\w*)\b"


def _supplier_advance(text):
    """A supplier mentioned elsewhere in the question does not make it a supplier balance."""
    subject = text.partition(" as of ")[0]
    return (re.search(_ADVANCE, subject) and re.search(_SUPPLIER, subject)
            and ((re.search(_FULL_HISTORY, subject) and "customer" not in _topics(subject))
                 or all(re.fullmatch(_BALANCE_WORD + "|" + _OPEN_ADVANCE, word)
                        for word in _tokens(re.sub(_ADVANCE, "", subject)) - {"history"})))


def _balance_day(text, today):
    """Only a standalone balance question may replace the movement report."""
    subject, as_of, day = text.strip(" ?!.").partition(" as of ")
    if not re.search(_OPEN_ADVANCE, subject) or "history" in _tokens(subject):
        return
    if not as_of:
        return str(today)
    period = comparisons.postings.example(day, today)
    if (match := re.fullmatch(r"(\d{1,2}) \w+ \d{4}", day)) and "month" in period:
        day = f"{period['month']}-{int(match[1]):02d}"
    elif re.fullmatch(r"\d{4}-\d\d-\d\d|\d\d\.\d\d\.\d{4}", day):
        day = period["from"]
    try:
        return str(comparisons.date.fromisoformat(day))
    except ValueError:
        return None


def _prepayment_card(card, text, today):
    """Keep the history example unless the person asks for what is still available."""
    spec = card["example_spec"]
    number = re.search(_ADVANCE + r"\s+(?:(?:number|no|nr)\.?\s*|#\s*)?(\d+)\b", text)
    if number:
        spec["long1"] = int(number[1])
        text = text[:number.start()] + text[number.end():]
    elif _supplier_advance(text) and (day := _balance_day(text, today)):
        card["example_spec"] = supplier_prepayments.spec(day)
        return True
    period = comparisons.postings.example(text, today)
    if "month" in period:
        try:
            start, end = comparisons.vat_check._month(period, today)
            spec.update(sStartDate=str(start), sEndDate=str(end))
        except (ValueError, OverflowError):
            pass
    elif "from" in period:
        onwards = re.search(r"\b(?:from|since|alates)\s+\d{4}[.?!]?$", text)
        spec.update(sStartDate=period["from"], sEndDate=str(today) if onwards else period["until"])
    elif re.search(_FULL_HISTORY, text):
        spec.update(sStartDate=records.LOWEST_DATE, sEndDate=str(today))


# The status answer takes one order number. The report prints a run of them, line by line.
_SEVERAL_ORDERS = re.compile(
    r"^(?!.*(?:\bpurchase|ostutellimus|\b(?:create|make|change|confirm|loo|muuda|kinnita)\b))"
    r"(?=.*(?:\b(?:status|stock|deliver\w*|outstanding|rows?|lines?)\b|\b(?:seis|lao|lähet|tarni|täitm|rida|read)))"
    r".*(?:\borders?|tellimus\w*)\D{0,12}\d+\s*(?:-|–|:|,|\bto\b|\bkuni\b|\band\b|\bja\b)\s*\d+", re.I | re.S)


def _credit_target(text):
    if re.search(_CREDIT, text):
        if re.search(r"\b(?:customer " + _CREDIT + r"|kreeditarv\w* klient\w*)", text):
            return "IVVc"
        if re.search(r"\b(?:supplier|vendor|purchase|ostu|tarnija\w*|hankija\w*) " + _CREDIT +
                     r"|\b(?:from (?:our |the )?(?:suppliers?|vendors?)|esitasid? (?:meile )?(?:tarnijad|hankijad))\b", text):
            return "PL/purchase-invoice-journal"
        if re.search(_RETURN, text):
            return "IVVc"


_FIRST = (
    ("APVc", _UNPAID_ADVANCE),
    ("PRVc", r"\b(?:(?:which|what|list|show) projects\b.*\b(?:start|started|starting|began)|"
             r"(?:millis\w*|näita|loetle) projekt(?:id|e)\b.*\b(?:alga|alust)\w*)\b"),
    ("PLDefVc", r"\b(?:price lists|hinnakirj\w*)\b.*\b(?:names?|called|codes?|nim\w*|kood\w*)\b|"
                r"\b(?:names?|codes?)\b.*\bprice lists\b"),
    ("ExcAEVc", r"^(?:expenses awaiting reimbursement|hüvitamata kulud)\W*$|"
                r"^(?=.*\b(?:employees?|staff|claims?|töötaja\w*|kulutus\w*)\b)"
                r"(?=.*\b(?:expenses?|reimbursements?|kulu(?:tus\w*|d|sid))\b)"
                r"(?=.*\b(?:unpaid|unreimbursed|outstanding|due|owe|awaiting reimbursement|hüvitamata|maksmata)\b)"),
    ("PRVc", r"^(?:(?:list projects|(?:(?:give|show) me the )?project list)(?: with customers? and start dates?)?|"
             r"project codes|projektijuht|"
             r"(?:näita )?projekt(?:id|ide nimekir\w*)(?: koos klien\w* ja alguskuupäev\w*)?)\W*$"),
    ("SL/prepayment-history-s-l", r"\b(?:customer prepayment history|customer (?:advance|prepayment) (?:cash )?refunds?|"
                                  r"klient\w* ettemaksete ajalugu|klient\w* ettemakse\w* .*tagasi)\b"),
    ("ARPayVc", r"\b(?:unused customer advances|open customer prepayments|customers\b.*\bunused prepayments|"
                r"ettemaksust alles|klient\w* (?:on veel )?(?:kasutamata ettemakse\w*|ettemaksujää\w*))\b"),
    ("PLDefVc", r"^(?:(?:which|what) price lists do we have|(?:list|show) (?:our |all )?price lists|"
                r"millised hinnakirjad meil on|näita hinnakirju)\W*$"),
    ("SL/item-price-list-statistics", r"^price list\W*$"),
    ("RetPUVc", r"\b(?:(?:supplier|vendor) returns|returns? to (?:suppliers?|vendors?)|tagastused (?:tarnija|hankija)\w*)\b"),
    ("RetVc", r"\b(?:customer returns|customers return\b|returned by item and customer|"
              r"kliendid\b.*\btagastasid|tagastused artiklite ja klientide kaupa)\b"),
    ("StockTakeVc", comparisons.stocktaking.DOCUMENTS),
    ("SO/outstanding-orders",
     r"^\W*(?:(?:show|list|give)(?: me| us)? |what are )?(?:all |the |our )*(?:open|outstanding) sales orders\W*$|"
     r"^\W*(?:(?:näita|loetle) )?(?:mulle |meile |kõi(?:k|ki) |meie )*(?:avatud|täitmata) müügitellimus(?:i|ed|te nimekir\w*)\W*$"),
    ("IPVc", r"\bwhen (?:was|did)\b(?!.*\b(?:purchase|supplier|vendor|we|our)\b).*\binvoice " + _INVOICE_NUMBER + r"\b.*\bpaid\b|"
             r"\bmillal\b(?!.*\b(?:tarnija\w*|me|meie)\b).*\b(?:müügi)?arve " + _INVOICE_NUMBER + r" (?:tasu(?:ti|tud|s)|maks(?:ti|tud|is)|laekus)\b"),
    ("VIVc", r"^\W*(?:is|was) (?:(?:the )?(?:purchase |supplier )?invoice )?" + _INVOICE_NUMBER + r" already (?:entered|registered|in books)\b|"
             r"^\W*kas (?:(?:ostu|tarnija )?arve )?" + _INVOICE_NUMBER + r" on juba (?:sisestatud|registreeritud|booksis)\b"),
    ("ERVc", r"\b(?:last|latest|newest) (?!vat\b|tax\b)(?:[a-z]{3}|\w+ (?:dollar|krona|krone|zloty|pound)) (?:exchange )?rate\b(?! (?:change|difference))"),
)

_ELSEWHERE = "For questions about how Excellent Books works, use the optional Excellent Knowledge connector if available."
_MODULES = ("Nominal Ledger answers account-level questions; sales by customer or item live in "
            "the Sales Ledger module.")


_ROUTE_CALL = re.compile(r'find_records\(register="(\w+)", sort="(\w+)"(?:, range="([\w:-]*)")?\)')
_INDEXES = {}
_INDEX_LOCK = Lock()


_ESTONIAN = re.compile(r"[õäöü]|\b(?:kas|kui|mis|kuidas|milli\w+|kes|ja|kust|kelle\w*|palju)\b")
_COMMON_ET = frozenset("""
näita palun anna tahan tahaks saada vajan välja koos eraldi kokku need järgi kaupa rohkem kõik igal iga
millised millist milline millistel selle kellel kui kust kuidas mida miks kõige eelmise eelmisel seda siis
meie me alles ajal vaja mulle näha
""".split())


def _et_words(words):
    return {w for w in words if not w.isdigit() and w not in _COMMON_ET}


def _grams(word):
    text = "^" + word
    return {text[i:i + 4] for i in range(max(1, len(text) - 3))}


class _EstonianIndex:
    """Match inflections and compounds without storing any customer questions."""

    def __init__(self, rows):
        fields = defaultdict(dict)
        for row in rows:
            for weight, words in row.pop("et_fields"):
                for word in _et_words(words):
                    fields[word][row["id"]] = max(weight, fields[word].get(row["id"], 0))
        self.parts = defaultdict(list)
        self.weights = {}
        for word, entries in fields.items():
            grams = _grams(word)
            for part in grams:
                self.parts[part].append(word)
            idf = 1 - math.log(len(entries)) / math.log(len(rows) + 1)
            self.weights[word] = len(grams), [(rid, (0.2 + idf) * w) for rid, w in entries.items()]

    def bonus(self, wanted):
        words = _et_words(wanted)
        if len(words) < 4:
            return {}
        matches = defaultdict(list)
        for token in words:
            grams = _grams(token)
            overlap = Counter(w for part in grams for w in self.parts.get(part, ()))
            best = {}
            for word, count in overlap.items():
                size, entries = self.weights[word]
                similarity = count / max(size, len(grams))
                if similarity >= 0.46:
                    for rid, weight in entries:
                        best[rid] = max(best.get(rid, 0), weight * similarity)
            for rid, weight in best.items():
                matches[rid].append(weight)
        return {rid: 5 * math.fsum(values) ** 1.5 / len(words)
                for rid, values in matches.items() if len(values) >= 2}


class _Index:
    """Look up each question word once across titles, phrases, routes and search terms."""

    def __init__(self, rows):
        self.rows = rows
        self.has_find = any(row["terms"] for row in rows)
        self.estonian = _EstonianIndex(rows)
        self.prefixes = defaultdict(lambda: defaultdict(set))
        frequency = Counter()
        for row in rows:
            fields = [row["search_title"], row["answer_words"], row["terms"], row["description"]]
            frequency.update(frozenset.union(*fields))
            fields.append(row["title_words"])
            fields.append(row["cue"])
            fields.extend(words for _, words in row["answers"])
            fields.extend(words for words, _ in row["routing"])
            for field in fields:
                for word in field:
                    self.prefixes[word[:_MIN_STEM]][word].add(field)
        # A unique term gets full credit. Common terms retain some weight.
        self.weights = {w: 1 - math.log(n) / math.log(len(rows) + 1) for w, n in frequency.items()}

    def hits(self, wanted):
        hits = defaultdict(dict)
        for token in wanted:
            for word, fields in self.prefixes.get(token[:_MIN_STEM], {}).items():
                if _present(token, (word,)):
                    weight = self.weights.get(word, 0)
                    if word != token:
                        weight *= min(len(word), len(token)) / max(len(word), len(token))
                    for field in fields:
                        matched = hits[field]
                        matched[token] = max(weight, matched.get(token, 0))
        return hits


def index(catalogue: remote_catalog.Catalogue) -> _Index:
    """Cache term and routing data by version and signed digest. Gate decisions stay per call."""
    key = catalogue.version, catalogue.sha256
    with _INDEX_LOCK:
        if key not in _INDEXES:
            if len(_INDEXES) >= remote_catalog.KEEP:
                _INDEXES.pop(next(iter(_INDEXES)))
            _INDEXES[key] = _build_index(catalogue)
        return _INDEXES[key]


def _build_index(catalogue: remote_catalog.Catalogue) -> _Index:
    rows = []
    for rid, doc in sorted((catalogue.reports | comparisons.ENTRIES).items()):
        try:
            last = doc.get("last_run") or {}
            timed_out = last.get("ok") is False and "timeouterror" in str(last.get("error", "")).lower()
            rows.append(_index_row(rid, doc, module=doc.get("module"), status=doc.get("status"),
                                   replaced_by=doc.get("replaced_by"),
                                   seconds=(doc.get("verified") or {}).get("seconds"),
                                   timed_out_at=last.get("timeout") if timed_out else None))
        except (AttributeError, TypeError, ValueError):
            continue
    for name, entry in sorted(catalogue.registers.items()):
        try:
            examples = (entry.get("measured") or {}).get("examples") or []
            seconds = max((e["seconds"] for e in examples if e.get("seconds") is not None), default=None)
            rows.append(_index_row(name, entry, kind="register", status=entry.get("status") or "described",
                                   keys=sorted(entry.get("keys") or {}), route_sort=entry.get("route_sort"),
                                   route_call=entry.get("route_call"), cost_note=entry.get("typical_cost"),
                                   seconds=seconds))
        except (AttributeError, TypeError, ValueError):
            continue
    return _Index(rows)


def _index_row(row_id: str, entry: dict, **fields) -> dict:
    title = entry.get("title")
    if not isinstance(title, dict) or not title or any(not isinstance(t, str) for t in title.values()):
        raise ValueError("invalid title")
    for key in ("answers", "answers_et", "not_for", "pitfalls", "country_words"):
        lines = entry.get(key, [] if key != "answers" else None)
        allowed = (str, dict) if key == "not_for" else str
        if not isinstance(lines, list) or any(not isinstance(line, allowed) for line in lines):
            raise ValueError(key)
    country_words = tuple(entry.get("country_words", ()))
    if any(not _WORD.fullmatch(word) or word != word.casefold() for word in country_words):
        raise ValueError("country_words")
    for key in ("module", "replaced_by", "route_call", "route_sort", "cost_note", "status"):
        if not isinstance(fields.get(key), (str, type(None))):
            raise ValueError(key)
    for key in ("seconds", "timed_out_at"):
        if not isinstance(fields.get(key), (int, float, type(None))):
            raise ValueError(key)
    for field in (entry.get("spec") or {}).values():
        if any(not isinstance(field.get(key), (str, type(None))) for key in ("type", "label")):
            raise ValueError("invalid spec field")
    answers = [(text, frozenset(_tokens(text))) for lang in ("answers", "answers_et")
               for text in (entry.get(lang) or [])]
    routes = [_split_not_for(item) for item in (entry.get("not_for") or [])]
    find = entry.get("find")
    if not isinstance(find, dict) or not all(isinstance(find.get(k, ""), str) for k in ("en", "et", "cue")):
        find = {}
    cue = frozenset(_tokens(find.get("cue")))
    if not cue:
        find = {}
    names = " ".join(title.values())
    title_words = frozenset(_tokens(names))
    description = entry.get("description")
    return {"id": row_id, "title": title, "title_words": title_words,
            "search_title": title_words.union(_TITLE_ALIASES[w] for w in title_words if w in _TITLE_ALIASES),
            "topics": _topics(names, fields.get("module")),
            "description": frozenset(_tokens(description if isinstance(description, str) else "")),
            "answers": answers, "answer_words": frozenset().union(*(words for _, words in answers)),
            "routing": [(frozenset(_tokens(text)), target) for text, target in routes],
            "terms": frozenset(_tokens(find.get("en")) | _tokens(find.get("et"))),
            "et_fields": ((0.8, _tokens(" ".join(entry.get("answers_et", [])))),
                          (1.0, _tokens(find.get("et"))), (1.3, _tokens(title.get("et")))),
            "cue": cue, "rare": find.get("rare") is True,
            "country_words": country_words, **fields}


def not_in_books(*texts) -> list:
    text = " ".join(str(t or "") for t in texts).casefold()
    return [entry["say"] for entry in NOT_IN_BOOKS
            if any(re.search(r"\b" + word, text) for word in entry["words"])]


class _Ranking(list):
    """Keep the original order for the reply budget and the server's two-value rank API."""

    def __init__(self, scored, original, topics, first):
        super().__init__(scored)
        self.original = original
        self.topics = topics
        self.first = first


def _names_report(question, row):
    """A complete multi-word title in the person's own phrasing."""
    for title in row["title"].values():
        if len(_tokens(title)) >= 2 and re.search(r"(?<!\w)" + re.escape(title.strip().casefold()) + r"(?!\w)", question):
            return True
    return False


def rank(catalogue: remote_catalog.Catalogue, question: str, module: str, keywords: str) -> tuple:
    """Rank catalogue matches before checking the caller's Books connection."""
    catalog_index = index(catalogue)
    # Hidden reports still route questions to other reports through not_for.
    words = _WORD.findall(((question or "") + " " + (keywords or "")).casefold())
    exact = (question or "").strip().casefold()
    module_code = module.casefold().removeprefix("mod")
    eligible = {r["id"]: r for r in catalog_index.rows
                if (not module_code or r.get("kind") == "register"
                    or (r.get("module") or "").casefold().removeprefix("mod") == module_code)
                and (r["id"] not in comparisons.ENTRIES or comparisons.matches(r["id"], question, keywords))
                and (not r["country_words"] or r["id"].casefold() == exact
                     or any(word.startswith(r["country_words"]) for word in words))}
    if any(word.startswith(_PAYROLL) for word in words):
        eligible.pop("ExcAEVc", None)
    supplier = _supplier_advance(exact or (keywords or "").casefold())
    if supplier:
        eligible.pop("ARPayVc", None)
    phrasings = [frozenset(_tokens(question))]
    extra = frozenset(_tokens(keywords))
    if extra and extra != phrasings[0]:
        phrasings.append(extra)

    asked = _topics(f"{question} {keywords}")
    original, best = {}, {}
    evidence = defaultdict(set)
    for wanted in phrasings:
        base, weighted = _scores(catalog_index, wanted, asked, evidence)
        for scores, values in ((original, base), (best, weighted)):
            for rid, score in values.items():
                if rid not in scores or score > scores[rid][0]:
                    scores[rid] = score, wanted

    first = next((rid for text in (question, keywords) for rid, asked in _FIRST
                  if rid in eligible and re.search(asked, (text or "").casefold())), None)
    if first == "RetPUVc" and re.search(r"\b(?:fifo|costs?|reasons?|omahind\w*|põhjus\w*)\b", f"{question} {keywords}", re.I):
        first = None
    own = comparisons.own_words(question, keywords)
    if own in eligible:
        first = own
    elif comparisons.ENTRIES.keys() & eligible.keys():
        first = None
    elif supplier and supplier_prepayments.ID in eligible:
        first = supplier_prepayments.ID
    if comparisons.returns_credit.ID in eligible:
        first = comparisons.returns_credit.ID
    elif (credit := _credit_target(exact)) in eligible:
        first = credit
    if "SO/order-status" in eligible and _SEVERAL_ORDERS.search(exact):
        first = "SO/order-status"

    # A caller can request a card for an id from more, with the same gates.
    first = next((rid for rid in eligible if rid.casefold() == exact), first)

    def order(scores):
        if first:
            scores[first] = max(1.0, max(scores[i][0] for i in eligible)), scores[first][1]
        scored = [(row, *scores[i]) for i, row in eligible.items() if scores[i][0] > 0]
        # Keep the original tie-break for the compatibility order.
        scored.sort(key=lambda t: (t[0]["id"] != first, -t[1],
                                   -_precision(t[0], t[2]) if scores is original else 0, t[0]["id"]))
        return scored

    old = order(original)
    if not first and old and old[0][0]["id"] in comparisons.ENTRIES:
        first = old[0][0]["id"]
    if not first and old and any(words == old[0][2] for _, words in old[0][0]["answers"]):
        first = old[0][0]["id"]
    scored = order(best)
    if not first and old and scored and not catalog_index.has_find:
        # Without curated terms keep established answers unless the question
        # names a subject missing from the old winner.
        winner = old[0][0]
        challenger, score, wanted = scored[0]
        distinctive = any(catalog_index.weights.get(w, 0) >= 0.75
                          for w in challenger["title_words"] & wanted)
        subject = asked & challenger["topics"]
        stronger = score > old[0][1] and subject and (distinctive or subject - winner["topics"])
        if winner != challenger and not stronger:
            scored = [old[0]] + [t for t in scored if t[0] != winner]
    if not first and scored and scored[0][0]["rare"]:
        scored = _prefer_general(scored, evidence)
    named = False
    if not first and scored:
        # Keep a named report from the original cards ahead of an answer on a
        # different subject. A more specific version of the same title can still win.
        winner = scored[0][0]
        for candidate in old[:RUN_CARDS]:
            row, _, wanted = candidate
            if row["id"] in catalogue.reports and _names_report(exact, row):
                named = True
                if row["title_words"].isdisjoint(winner["title_words"] & wanted):
                    scored = [candidate] + [t for t in scored if t[0] != row]
                break
    if (catalog_index.has_find and not keywords and not first and not named and _ESTONIAN.search(exact)
            and comparisons.ENTRIES.keys().isdisjoint(eligible)):
        bonus = {rid: value for rid, value in catalog_index.estonian.bonus(phrasings[0]).items()
                 if rid in eligible and not eligible[rid]["rare"]}
        if bonus:
            scored = [(row, score + bonus.get(row["id"], 0), wanted) for row, score, wanted in scored]
            scored.extend((eligible[rid], bonus[rid], phrasings[0]) for rid in sorted(bonus) if best[rid][0] == 0)
            scored.sort(key=lambda t: -t[1])
    return _Ranking(scored, old, evidence, first), eligible


def _prefer_general(scored, topics, refusal=None):
    """A specialist needs a distinguishing word to beat a general answer on the same topic."""
    specific = topics[scored[0][0]["id"]]
    for i, (row, _, _) in enumerate(scored):
        if not row["rare"] and specific and specific <= topics[row["id"]] and not (refusal and refusal(row)):
            return [scored[i], *scored[:i], *scored[i + 1:]]
    return scored


def search(catalogue: remote_catalog.Catalogue, ranked: tuple, question: str, module: str,
           limit: int, keywords: str, report_refusal, register_refusal, *, company=None) -> dict:
    """Apply the caller's refusals, then add cards for the first two runnable reports."""
    scored, eligible = ranked
    refusals = {}

    def refusal(row):
        row_id = row["id"]
        if row_id not in refusals:
            if row.get("kind") == "register":
                refusals[row_id] = register_refusal(row_id) or _unverified_register(row)
            else:
                refusals[row_id] = report_refusal(comparisons.ENTRIES.get(row_id) or catalogue.reports[row_id])
        return refusals[row_id]

    def checked(order):
        order = _hand_over(order, eligible, refusal)
        if order and refusal(order[0][0]):
            runnable_at = next((i for i, (row, _, _) in enumerate(order) if not refusal(row)), None)
            if runnable_at is not None:
                order = list(order)
                order.insert(0, order.pop(runnable_at))
        if order and order[0][0]["id"] in comparisons.ENTRIES:
            # Only a literal catalogue title overrides a ready answer.
            exact = (question or "").strip()
            for i, (row, _, _) in enumerate(order):
                if row["id"] in catalogue.reports and exact in row["title"].values() and not refusal(row):
                    return [order[i], *order[:i], *order[i + 1:]]
        return order

    def answer(order):
        return _answer(catalogue, order, question, module, limit, keywords, refusal, company)

    new = checked(scored)
    if (new and new[0][0]["rare"] and new[0][0]["id"] != scored.first
            and not new[0][0].get("stands_in_for") and not refusal(new[0][0])):
        new = _prefer_general(new, scored.topics, refusal)
    old = checked(scored.original)
    close = not scored.first and len(new) > 1 and new[1][1] >= 0.6 * new[0][1]
    result = _bounded_answer(old[:limit], new[:limit], close, answer)
    if close:
        shown = {match["id"] for match in result["matches"]}
        more = []
        for row, _, _ in new:
            if row["id"] in shown or row.get("kind") == "register":
                continue
            if row.get("status") == "do-not-run" or refusal(row):
                continue
            title = row["title"].get("en") or next(iter(row["title"].values()))
            more.append(f"{row['id']}: {title}")
            if len(more) == 8:
                break
        if more:
            result["more"] = more
    return result


def _bounded_answer(old, new, close, answer):
    if not old or not new:
        return answer(new or old)
    original = answer(old)
    same = old[0][0]["id"] == new[0][0]["id"]
    if same and (not close or [r["id"] for r, *_ in old] == [r["id"] for r, *_ in new]):
        return original
    budget = len(json.dumps(original, ensure_ascii=False))
    result = _fit(answer(new), budget)
    if not result and not same:
        # A large runner-up can exceed the budget even when the winner
        # fits. Try it with the original alternatives and both cards.
        others = [t for t in old if t[0]["id"] != new[0][0]["id"]]
        result = _fit(answer([new[0], *others]), budget)
        if not result and len(others) == len(old):
            result = _fit(answer([new[0], *old[1:]]), budget)
    return result or original


def _fit(result, budget):
    """Keep complete cards and matches. Shorten optional prose first."""
    if len(json.dumps(result, ensure_ascii=False)) <= budget:
        return result
    for match in result["matches"]:
        if match["runnable"] and "in place of" not in match["why"]:
            match.pop("why")
        if not match["cost"]:
            match.pop("cost")
    if len(json.dumps(result, ensure_ascii=False)) <= budget:
        return result
    return None


def _answer(catalogue, scored, question, module, limit, keywords, refusal, company):
    matches = [_match(row, score, wanted, refusal(row), company) for row, score, wanted in scored[:limit]]
    top = scored[0][1] if scored else 0.0
    result = {"matches": matches, "hint": _hint(matches, top, module)}
    if re.search(_REVERSAL, f"{question} {keywords}", re.I):
        result["hint"] = ('To reverse a manual entry use plan_record_change(register="TRVc", from_record="TRVc:<number as printed>", '
                          'fields={"TransDate": "<date>"}), not a report. Ask for the date.')
    text = (question or keywords or "").casefold()
    absent = not_in_books(question, keywords)
    if absent:
        result["not_in_books"] = absent
    _with_run_cards(matches, catalogue)
    company_arg = f", company={json.dumps(company)}" if company is not None else ""
    if matches and matches[0]["id"] == "APVc" and matches[0]["runnable"] and re.search(_UNPAID_ADVANCE, text):
        code = re.search(_SUPPLIER + r"\s+([a-z]*\d+)[.?!]?$", question or keywords, re.I)
        span = f"{code[1]}:{code[1]}" if code else "from:to"
        matches[0]["call"] = f'find_records(register="APVc", sort="VECode", range="{span}"{company_arg})'
        result["hint"] = ("Use VECode for the supplier. APVc lists all open purchase invoices. "
                          "Ask how to identify advance invoices before treating any as advances.")
    credit = _credit_target(text)
    for match in matches:
        if match["id"] == supplier_prepayments.ID and "run" in match:
            if _prepayment_card(match["run"], text, comparisons.date.today()):
                result["hint"] = ('Show each currency and its base value. If the balance is unavailable, say '
                                  '"I could not verify the outstanding balance of supplier prepayments."')
        if match["id"] == credit == "IVVc":
            match["call"] = ('find_records(register="IVVc", sort="InvDate", range="from:to", '
                             'where={"InvType":"3"}' + company_arg + ")")
        if match["id"] == credit == "PL/purchase-invoice-journal" and "run" in match:
            match["run"]["example_spec"].update({"flags[3]": False, "flags[4]": False, "flags[5]": True})
        if match["id"] == comparisons.ITEM_STOCK and "run" in match and comparisons.item_history(question, keywords):
            match["run"]["example_spec"]["history"] = "yes"
        if match["id"] == comparisons.quotations.RESULTS and "run" in match:
            if decision := comparisons.quotations.decision(question, keywords):
                match["run"]["example_spec"]["decision"] = decision
                if decision == "accepted" and comparisons.quotations.without_order(text):
                    match["run"]["where"] = {"Order": ""}
        if match["id"] == comparisons.postings.ID and "run" in match:
            match["run"]["example_spec"] = comparisons.postings.example(question or keywords, comparisons.date.today())
        if (match["id"] == comparisons.PAYMENTS and "run" in match
                and comparisons.unconfirmed_payments.suppliers(question, keywords)):
            match["run"]["example_spec"]["side"] = "suppliers"
    return result


def _hand_over(scored: list, eligible: dict, refusal) -> list:
    runnable_best = next((score for row, score, _ in scored if not refusal(row)), 0.0)
    for row, score, wanted in scored:
        if score < runnable_best or score < _HAND_OVER:
            break
        target = row.get("replaced_by")
        if not target or not refusal(row):
            continue
        stand_in = eligible.get(target)
        if stand_in is None or refusal(stand_in):
            return scored
        rest = [t for t in scored if t[0]["id"] != target]
        return [(dict(stand_in, stands_in_for=row["id"]), score, wanted)] + rest
    return scored


def _two_terms(matched, terms):
    # Two inflections of a single word are one hit. A short prefix of a
    # compound (sales in salesperson) is too weak to unlock a term bonus.
    return len(matched) >= 2 and sum(
        any(min(len(t), len(w)) * 2 > max(len(t), len(w)) and _present(t, (w,)) for w in matched)
        for t in terms) >= 2


def _scores(catalog_index: _Index, wanted: set, asked, evidence) -> tuple:
    hits = catalog_index.hits(wanted)
    subjects = {w for w in wanted if not w.isnumeric() and w not in _COUNTRIES}
    for country in _COUNTRY_PHRASES:
        if country <= wanted:
            subjects -= country
    n = len(wanted) or 1
    base, weighted, away, towards = {}, {}, {}, {}
    for row in catalog_index.rows:
        rid = row["id"]
        title = hits.get(row["title_words"], {})
        broad = hits.get(row["answer_words"], {})
        topic = subjects
        if row["country_words"]:
            topic = {w for w in subjects if not w.startswith(row["country_words"])}
        lines = [hits[words] for _, words in row["answers"] if words in hits]
        best_line = max(map(len, lines), default=0)
        base[rid] = 3 * (best_line / n) + 2 * (len(title) / n) + len(broad) / n
        title = hits.get(row["search_title"], {})
        terms = hits.get(row["terms"])
        if not (terms and row["cue"] in hits and _two_terms(terms, row["terms"])):
            terms = {}
        desc = hits.get(row["description"], {})
        if title or broad or terms or len(desc) >= 2:
            line = max((math.fsum(line.values()) for line in lines), default=0)
            score = (5 * math.fsum(title.values()) + 4 * math.fsum(terms.values())
                     + 2 * line + math.fsum(broad.values()) + math.fsum(desc.values()))
            # A single distinctive title word can identify a report on its own.
            if 1.0 in title.values():
                score += 10
            # Extra independent evidence matters more than repeated hits
            # on a single word in several fields.
            matched = title.keys() | broad.keys() | (terms.keys() & row["terms"])
            coverage = len(matched | desc.keys()) / n
            weighted[rid] = score * (0.6 + 0.4 * coverage) * _topic_factor(asked, row["topics"]) / n
            evidence[rid].update(matched)
            if row["country_words"]:
                evidence[rid].update(w for w in wanted if w.startswith(row["country_words"]))
        else:
            weighted[rid] = 0.0
        # A qualifier can distinguish reports on a topic, but cannot supply the topic.
        if len(topic) < len(wanted) and topic.isdisjoint(title) and topic.isdisjoint(broad):
            base[rid] = 0.0
            if topic.isdisjoint(terms) and topic.isdisjoint(desc):
                weighted[rid] = 0.0
        if rid in comparisons.ENTRIES:
            base[rid] += 6
            weighted[rid] = base[rid]
        for words, target in row["routing"]:
            overlap = len(hits.get(words, ())) / n
            if overlap < _ROUTING or topic.isdisjoint(hits[words]):
                continue
            if words == wanted:
                weighted[rid] = base[rid]
            away[rid] = max(away.get(rid, 0.0), _ROUTE_AWAY * overlap)
            towards[target] = max(towards.get(target, 0.0), _ROUTE_TO * overlap)
    for rid in base:
        change = towards.get(rid, 0.0) - away.get(rid, 0.0)
        base[rid] += change
        weighted[rid] += change
    return base, weighted


def _precision(row: dict, wanted: set) -> float:
    available = row["title_words"] | row["answer_words"]
    if not wanted:
        return 0.0
    total = 0.0
    for token in wanted:
        best = 0.0
        for other in available:
            if other == token:
                best = 1.0
                break
            if (len(other) >= _MIN_STEM and len(token) >= _MIN_STEM
                    and (other.startswith(token) or token.startswith(other))):
                best = max(best, min(len(other), len(token)) / max(len(other), len(token)))
        total += best
    return total / len(wanted)


def _overlap(wanted: set, available: set) -> float:
    if not wanted:
        return 0.0
    return sum(1 for token in wanted if _present(token, available)) / len(wanted)


def _present(token: str, available: set) -> bool:
    if token in available:
        return True
    if len(token) < _MIN_STEM:
        return False
    return any(len(other) >= _MIN_STEM and (other.startswith(token) or token.startswith(other))
               for other in available)


def _tokens(text: str) -> set:
    return {w for w in _WORD.findall((text or "").lower())
            if len(w) > 1 and w not in _STOPWORDS}


def _split_not_for(item) -> tuple:
    if isinstance(item, dict):
        return str(item.get("question") or ""), str(item.get("use") or "").strip()
    match = _TARGET.search(str(item))
    if not match:
        return str(item), ""
    return str(item)[:match.start()], match.group(1).strip()


def _unverified_register(row: dict) -> str:
    if row.get("status") not in ("described", "reviewed", "runs", "no-spec-window"):
        return "this entry is not verified yet (status: %s)" % row.get("status")
    return ""


def _match(row: dict, score: float, wanted: set, refusal: str, company) -> dict:
    kind = row.get("kind", "report")
    call = _call(row, kind)
    if company is not None:
        call = call[:-1] + f", company={json.dumps(company)})"
    return {"id": row["id"], "kind": kind, "call": call, "title": dict(row["title"]),
            "module": row.get("module"), "status": row.get("status"),
            "runnable": not refusal, "score": round(score, 3), "why": _why(row, wanted, refusal),
            "cost": _cost(row)}


def _call(row: dict, kind: str) -> str:
    name = json.dumps(row["id"])
    if kind == "report":
        return f"run_report(id={name}, spec={{...}})"
    route = row.get("route_call") or ""
    if row["id"] == "PLDefVc" and row.get("route_sort") == "Code":
        return 'find_records(register="PLDefVc", sort="Code", max_rows=200)'
    if (match := _ROUTE_CALL.fullmatch(route)) and match[1] == row["id"]:
        return route
    keys = row["keys"]
    sort = json.dumps(row.get("route_sort") or (keys[0] if keys else "SerNr"))
    return f'find_records(register={name}, sort={sort}, range="from:to")'


def _cost(row: dict) -> str:
    note = row.get("cost_note")
    if note:
        return note
    limit = row.get("timed_out_at")
    if limit:
        return ("last run gave up after %g s without finishing — narrow it with the report's "
                "own filters before running it" % limit)
    seconds = row.get("seconds")
    if seconds is None:
        return ""
    if seconds >= 30:
        return "took %g s when last measured; narrow the period if you can" % seconds
    return "took %g s when last measured" % seconds


def _why(row: dict, wanted: set, refusal: str) -> str:
    if row.get("stands_in_for"):
        return ("answers this in place of %s, the closest match, which Excellent Books' AI tools "
                "do not run" % row["stands_in_for"])
    if refusal:
        return "matches your question, but " + refusal
    best, _ = max(row["answers"], key=lambda pair: _overlap(wanted, pair[1]), default=("", set()))
    return ("answers questions like: %s" % best) if best else "title matches your question"


def _hint(matches: list, best: float, module: str) -> str:
    if not matches:
        return "No report in this catalogue matches that. %s %s" % (_MODULES, _ELSEWHERE)
    if best < _WEAK:
        return ("None of these is a close match. %s%s %s"
                % (_MODULES, "" if module else " Naming a module narrows the search.", _ELSEWHERE))
    return ""


def example_spec(doc: dict) -> dict:
    spec = dict((doc.get("verified") or {}).get("spec") or {})
    if doc.get("id") == supplier_prepayments.ID and spec.pop("flags[5]", False):
        today = comparisons.date.today()
        spec.update(sStartDate=f"{today.year}-01-01", sEndDate=str(today))
    return spec


def run_card(doc: dict) -> dict:
    """Required fields, a spec that ran, and the other available settings."""
    spec = doc.get("spec") or {}
    other = reports.setting_labels(doc)
    required = {}
    for name, field in spec.items():
        if name not in other or not (isinstance(field, dict) and field.get("required")):
            continue
        meaning = str(field.get("meaning") or "").strip()
        parts = [field.get("type") or "", other.pop(name),
                 "" if meaning.lower().startswith("unverified") else reports._first_sentence(meaning)]
        required[name] = " — ".join(p for p in parts if p)
    card = {"required": required, "example_spec": example_spec(doc),
            "other_fields": other}
    if doc.get("run_hint"):
        card["hint"] = str(doc["run_hint"])
    return card


def _with_run_cards(matches: list, catalogue: remote_catalog.Catalogue) -> None:
    runnable = [match for match in matches if match["kind"] == "report" and match["runnable"]]
    for match in runnable[:RUN_CARDS]:
        match["run"] = run_card(comparisons.ENTRIES.get(match["id"]) or catalogue.reports[match["id"]])
