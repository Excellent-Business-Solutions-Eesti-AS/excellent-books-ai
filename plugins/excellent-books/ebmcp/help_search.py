"""The product_help tool's one outbound call: Excellent's public help search.

It POSTs the question to Excellent's knowledge server (never to Books, never a GET: a question in a
URL would land in a web server's access log). The answer keeps only public https pages.
"""
import json
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from . import config as config_mod

MAX_BYTES = 256 * 1024
MAX_QUESTION = 300        # the help server's own limit (knowledge server.py /books/help)
FIELDS = ("title", "url", "source", "language", "snippet")
UNAVAILABLE = "Excellent's product help could not be reached. Try again later."
BUSY = "Excellent's product help is busy right now. Try again in a minute."
NOTE = ("These are Excellent's public help pages: cite the url. A page tagged [DISCONTINUED: ...] "
        "describes a product that is no longer sold, never a current solution; [mentions "
        "discontinued: ...] only names one.")
# Live claude.ai tests 2026-12-02: English questions found API references and marketing pages,
# because the public how-to pages are Estonian (~3,500 FAQ articles; ~110 English pages, none
# how-to). A rule in the tool description was not followed; the result says it (1.0.19).
ESTONIAN_TIP = ("Excellent's how-to pages are in Estonian; the English pages are mostly API "
                "references. For a how-to question, ask again in Estonian with language=\"et\" "
                "and answer in the person's language.")


class _NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None     # a redirect must not carry the question to another address


OPENER = build_opener(_NoRedirects)


def search(question: str, language: str) -> dict:
    try:
        url = config_mod.help_url()
        if not urlsplit(url).hostname:
            raise ValueError("no host")
        body = json.dumps({"q": question, "lang": language, "max": 5}).encode("utf-8")
        request = Request(url, data=body, method="POST", headers={
            "Accept": "application/json", "Content-Type": "application/json"})
        with OPENER.open(request, timeout=10) as response:
            if response.status != 200:
                raise ValueError("status")
            raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("size")
        hits = json.loads(raw)["results"]
        if not isinstance(hits, list):
            raise ValueError("results")
        results = []
        for hit in hits:
            link = hit["url"]
            if not isinstance(link, str) or not link.startswith("https://"):
                continue
            result = {name: hit[name] for name in FIELDS}
            if not all(isinstance(value, str) for value in result.values()):
                raise ValueError("result")
            if isinstance(hit.get("tag"), str):
                result["tag"] = hit["tag"]
            results.append(result)
    except HTTPError as exc:
        # Only the status is used: the body can carry the question or the server's own text.
        if exc.code == 429:
            return {"error": "help_busy", "why": BUSY}
        return {"error": "help_unavailable", "why": UNAVAILABLE}
    except Exception:
        # HTTP and parsing errors can carry the question or the server's own text.
        return {"error": "help_unavailable", "why": UNAVAILABLE}
    answer = {"results": results, "note": NOTE}
    if language != "et" and not any(r["source"] == "excellent_faq" for r in results):
        answer["tip"] = ESTONIAN_TIP
    if results:
        answer["first_url"] = results[0]["url"]
    return answer
