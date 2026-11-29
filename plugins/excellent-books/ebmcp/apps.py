"""Select the app that uses the Connect page and its per-app settings."""

import os
from collections.abc import Mapping

from . import claims, config, privacy


FOLDER = {
    "codex": "ExcellentBooksMCP-Plugin",
    "claude-desktop": "ExcellentBooksMCP",
}

_TEXTS = {
    "codex": {
        "gdpr": privacy._GDPR_BY_APP["codex"],
        "app_name": {"en": "the Codex app", "et": "Codexi rakendus"},
        "app_genitive": {"et": "Codexi rakenduse"},
        "ai_company": {"en": "OpenAI", "et": "OpenAI"},
        "ai_company_to": {"et": "OpenAI-le"},
        "assistant": {"en": "Codex", "et": "Codex"},
        "request_app": {"et": "Codexiga"},
        "request_install": {"en": "the Excellent Books plugin", "et": "Excellent Booksi plugin"},
        "back_to": {"en": "go back to Codex", "et": "Minge tagasi Codexisse"},
        "restart": {"en": "close the Codex app and open it again",
                    "et": "sulgege Codexi rakendus ja avage see uuesti"},
        "connect_page": {"en": "Connect Excellent Books page"},
        "tested_client": {"en": "Codex desktop app on Windows"},
        "disclosure": claims._DISCLOSURE_BY_APP["codex"],
    },
    "claude-desktop": {
        "gdpr": privacy._GDPR_BY_APP["claude-desktop"],
        "app_name": {"en": "Claude Desktop", "et": "Claude Desktopi rakendus"},
        "app_genitive": {"et": "Claude Desktopi rakenduse"},
        "ai_company": {"en": "Anthropic", "et": "Anthropic"},
        "ai_company_to": {"et": "Anthropicule"},
        "assistant": {"en": "Claude", "et": "Claude"},
        "request_app": {"et": "Claude'iga"},
        "request_install": {"en": "the Excellent Books extension", "et": "Excellent Booksi laiendus"},
        "back_to": {"en": "go back to Claude", "et": "Minge tagasi Claude'i"},
        "restart": {"en": "quit Claude Desktop and open it again",
                    "et": "väljuge Claude Desktopist ja avage see uuesti"},
        "connect_page": {"en": "Connect Excellent Books page"},
        "tested_client": {"en": "Claude Desktop on Windows"},
        "disclosure": claims._DISCLOSURE_BY_APP["claude-desktop"],
    },
}


def from_env(env: Mapping[str, str]) -> str:
    """Validate the app in the supplied startup environment."""
    app = env.get("EBMCP_APP", "codex")
    if app not in FOLDER:
        raise config.ConfigError("EBMCP_APP must be codex or claude-desktop.")
    return app


def current() -> str:
    return from_env(os.environ)


def text(key: str, language: str = "en") -> str:
    return _TEXTS[current()][key][language]


def format_text(template: str, language: str = "en", *, app: str | None = None) -> str:
    """Fill an app-specific template. An explicit app allows a fixed reference rendering."""
    copy = _TEXTS[current() if app is None else app]
    return template.format_map({key: forms[language] for key, forms in copy.items()
                                if language in forms})
