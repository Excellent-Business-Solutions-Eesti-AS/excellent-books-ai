"""Shared customer claims for the three ways to use Excellent Books MCP."""

from collections.abc import Mapping

from .erp_fields import PROBED_VERSION as SUPPORTED_BUILD

TOOLS_READ = 6
TOOLS_DOWNLOAD = 1
TOOLS_WRITE = 5
TOOLS_HOSTED_EXTRA = 1  # sign_out
TOOLS_PLUGIN_EXTRA = 1  # open_settings
_TESTED_CLIENT_BY_MODE = {
    "local": "Claude Code",
    "hosted": "claude.ai",
}


class _TestedClients(Mapping[str, str]):
    def __getitem__(self, mode: str) -> str:
        if mode == "plugin":
            from . import apps

            return apps.text("tested_client")
        return _TESTED_CLIENT_BY_MODE[mode]

    def __iter__(self):
        return iter((*_TESTED_CLIENT_BY_MODE, "plugin"))

    def __len__(self):
        return len(_TESTED_CLIENT_BY_MODE) + 1


TESTED_CLIENT = _TestedClients()
WHOSE_RIGHTS = "your own Excellent Books user"

# Task 52 review fixes (Sol part B and Astra's blind read, 2026-11-20): one wording per promise,
# in every customer text that describes it (tests/test_claims.py checks where each must appear).
# The approval promise carries its condition in the same sentence (approval design section 3.5).
# Sol re-check 2026-11-20, MUST-FIX 2: the window is bound to a browser profile (the local page's
# cookie, the hosted approver cookies), not to a person, so whoever uses that profile can approve.
APPROVAL_PROMISE = (
    "With browser approval, nothing is saved until Approve is pressed in the approval window. "
    "Anyone using the browser profile that holds the approval window can press it, so approve "
    "only in a profile of your "
    "own. A chat-only AI client, with no tool that controls your browser, your screen or a "
    "command line on this computer, cannot press it."
)
CHAT_APPROVAL = (
    "If you switch on approval in the chat, a change is saved after you say yes in the chat. "
    "A change that posts to the ledger, moves stock or changes a payment says so before you "
    "answer. Your AI passes that yes on, and the connector cannot check that it came from you."
)
CHAT_APPROVAL_ET = (  # Kaupo approved this wording on 2026-11-23
    "Kui lülitate sisse vestluses kinnitamise, salvestatakse muudatus pärast seda, kui ütlete "
    "vestluses „jah“. Kui muudatus mõjutab pearaamatut, laoseisu või makset, on see kokkuvõttes "
    "kirjas enne, kui vastate. Teie tehisintellekt edastab selle vastuse ja ühendus ei saa "
    "kontrollida, kas vastus tuli Teilt."
)
HOSTED_APPROVAL = (
    "Chat approval is off by default, so you approve changes on the approval page unless you "
    "switch it on at sign-in and say yes in the chat."
)
HOSTED_APPROVAL_ET = (  # Kaupo approved this wording on 2026-11-26
    'Vestluses kinnitamine on vaikimisi välja lülitatud, seega kinnitate muudatusi kinnitamise '
    'lehel, kui Te just ei lülita seda sisselogimisel sisse ega ütle vestluses „jah“.')
AI_WITH_CONTROL = (
    "An AI with such a tool (a browser extension, computer use, or a command line as in Claude "
    "Code) acts as you and could press Approve too; the connector cannot tell its click from yours."
)
CLAUDE_CODE_WRITES = (
    "Claude Code can run commands on this computer, so with Claude Code, leave writing off."
)
# What approving does (changes.APPROVE_WARNING, changes.PAYMENT_STEPS, receipts: created OK'd).
# Not every OK is a ledger posting (Sol re-check 2026-11-20, SHOULD 5; write recipes 4 and 5).
APPROVAL_EFFECTS = (
    "Approving can do more than save a record. Approving (OK) a document does what approving it "
    "in Excellent Books does: an invoice is posted to the ledger, a delivery moves stock out, and "
    "an order changes the quantities on order. A goods receipt is saved already approved, so stock "
    "moves in at once. Confirming an incoming payment lowers the customer invoice's open amount. "
    "The preview warns about each of these, and none can be undone through the connector. "
    "A supplier payment is saved only as a draft; you order it in Excellent Books."
)
# The write switch and supplier payment limit shown on the Connect and hosted sign-in pages.
ONE_SWITCH = (
    "One switch covers every kind of write. A supplier payment is saved only as a draft: "
    "the AI cannot order it or send it to the bank."
)
# Scope of writing: changes.closed_reason, the field listings and Books' own rights decide.
WRITE_SCOPE = "supported registers and fields, within your Excellent Books rights"
CUSTOMER_CONTACT = "A sales invoice goes only to a contact marked as a customer."
SECRETS_SCOPE = (
    "Passwords, API tokens and private keys are hidden where Excellent Books keeps them: the "
    "registers that hold them are refused, fields named like a password, token or key are "
    "dropped, and recognisable private-key text is masked in every answer. In notes, the value after a "
    "word such as password or PIN is hidden, but one can slip through. A password typed into a comment or message can be shown."
)


def tool_count(mode: str, writes: bool) -> int:
    """Count the tools listed for the mode and its write switch."""
    if mode != "plugin" and mode not in _TESTED_CLIENT_BY_MODE:
        raise ValueError(f"unknown connector mode: {mode!r}")
    extra = {"hosted": TOOLS_HOSTED_EXTRA, "plugin": TOOLS_PLUGIN_EXTRA}.get(mode, 0)
    return TOOLS_READ + TOOLS_DOWNLOAD + (TOOLS_WRITE if writes else 0) + extra


MYSTANDARD_SIGN_IN = "You sign in with MyStandard. Excellent never sees your Books password."
