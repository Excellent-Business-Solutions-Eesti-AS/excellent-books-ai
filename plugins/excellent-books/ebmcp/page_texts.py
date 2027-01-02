"""Local approval copy. Every page follows the browser's Accept-Language (language_from_header);
English is default.

Customer words only: no protocol, program or field names (review 2026-11-17). The Estonian is
Teie (Task 53; buttons stay one-word commands); Kaupo reads it before release.
"""

from . import apps as _apps
from . import claims as _claims
from . import lang_fi, lang_lt, lang_lv, lang_nb, lang_sv

DEFAULT_LANGUAGE = "en"
TRANSLATIONS = {"fi": lang_fi.TEXTS, "lv": lang_lv.TEXTS, "lt": lang_lt.TEXTS,
                "nb": lang_nb.TEXTS, "sv": lang_sv.TEXTS}
LANGUAGES = ("en", "et", *TRANSLATIONS)
SIGNIN_KEYS = ("company", "company_number_heading", "company_name_heading", "company_number",
               "company_name", "company_invalid", "writes_help")

_REFUSAL_CHECK_ET = ("Tavaliselt ei salvesta Excellent Books sel juhul midagi, kuid ühendus ei "
                     "saanud seda kinnitada. Enne uuesti proovimist kontrollige Excellent Booksis, "
                     "kas muudatus salvestati.")
ACCESS_REFUSED_ET = ("Excellent Books lükkas muudatuse tagasi. Teie kasutajal pole selleks õigust. "
                     + _REFUSAL_CHECK_ET)
CHANGED_AFTER_WRITE_ET = ("Books või teine kasutaja muutis pärast salvestamist neid välju: {fields}. "
                          "Kontrollige neid Booksis.")
QUOTATION_UPDATE_REFUSED_ET = (
    "Excellent Books lükkas muudatuse tagasi (viga 1142), sest pakkumise senist kehtivuskuupäeva "
    "loetakse vormingus, mis muutub päevast päeva. " + _REFUSAL_CHECK_ET
    + " Muudatus tuleb teha Excellent Booksis."
)

REASONS_ET = {
    "reason.general.1547": "Booksi teatel on see juba registreeritud, näiteks varem sisestatud tarnija arve number. Kontrollige, kas see on juba sisestatud.",
    "reason.field.1547.DocNr": "See tšekk on juba kulutusel: selle number on Booksis olemas. Otsige see kulutus üles, enne kui tšeki uuesti sisestate.",
    "reason.field.1265.VECode": "Books keeldus, sest tarnija on suletud või ootel. Kontrollige tarnija kontaktikaarti Excellent Booksis.",
    "reason.field.1266.ArtCode": "Books keeldus, sest artikkel on suletud. Kontrollige artiklikaarti Excellent Booksis.",
    "reason.field.26200.TransDate": "Books ei luba seda kuupäeva kasutada, sest samal artiklil on hilisem laokanne. Valige hilisem kuupäev või kontrollige artikli ajalugu Excellent Booksis.",
    "reason.general.1985": "Books peab lao üle arvet kuupäevade järjekorras: varasemad laosissetulekud ootavad kinnitamist. Kontrollige need ja kinnitage Excellent Booksis. Need võivad oodata hindu või arvet. Kinnitust ei saa selle ühenduse kaudu tagasi võtta.",
    "reason.general.1256": "Books vajab tasumistingimust.",
    "reason.general.1125": "Books vajab kliendi koodi.",
    "reason.general.1010": "Booksi teatel on konto puudu.",
    "reason.general.1011": "Books lükkas kande tagasi, sest deebet ja kreedit ei ole tasakaalus.",
    "reason.general.1053": "Puudu on kuupäev, mida Books vajab. Sisestage kuupäev, mida Books küsib.",
    "reason.general.1557": "Books vajab dokumendi numbrit numbriseeriast, mis hõlmab seda kuupäeva. Kontrollige numbriseeriat Booksis ja valige sealt number.",
    "reason.general.1142": "Books ei võtnud kuupäeva vastu. Kontrollige selle dokumendi kuupäevi.",
    "reason.general.1202": "Tasumine peab enne kinnitamist olema tellitud. Tellige see kõigepealt Excellent Booksis.",
    "reason.general.1102": "Books ei lubanud kinnitatud kirjet niimoodi muuta. Vaadake Booksist, kuidas seda parandada.",
    "reason.general.20852": "Books ei võtnud kuupäeva vastu: see on varasem kui selle dokumendi kuupäev, millele viidatakse.",
    "reason.general.1289": "Arveta makserida on ettemakse: märkige müügitellimus, mille eest see on (OrderNr), või ettemakse number (CUPNr) koos käibemaksukoodiga (VATCode).",
    "reason.general.1252": "Books ei leidnud tellimust, millele viidatakse. Kontrollige tellimuse numbrit.",
    "reason.field.1010.AccNumber": "Ühel real on konto puudu.",
    "reason.field.1053.PayDate": "Books vajab makse kuupäeva. Sisestage makse kuupäev.",
    "reason.field.1142.ValidUntilDate": "Books ei võtnud vastu pakkumise kehtivuskuupäeva. Kui pakkumise kehtivuskuupäev on määratud API kaudu (see on kujul 2027-01-31), ei saa seda pakkumist API kaudu enam muuta: tehke see muudatus või määrake kuupäev Excellent Booksis.",
    "reason.field.1102.OKFlag": "Books ei lubanud kinnitust tagasi võtta. Vaadake Booksist, kuidas kirjet parandada.",
    "reason.field.20852.InvoiceNr": "Laekumise kuupäev on varasem kui arve kuupäev. Kasutage päeva, mil raha laekus (TransDate). See ei saa olla arve kuupäevast varasem.",
    "reason.field.1120.CustCode": "Books ei leidnud selle makserea klienti. Ettemakse real kontrollige kliendi koodi.",
    "reason.field.1252.CUPNr": "Selles ettevõttes on ettemakse numbriks müügitellimuse number: märkige selle asemel väljale OrderNr olemasolev müügitellimus.",
    "reason.field.2130.SerNr": "Books ei saa seda kinnitada: isikukaardil puudub vajalik konto (kulutuse puhul aruandva isiku konto). Määrake see Excellent Booksis isikukaardil ja kinnitage siis uuesti.",
    "reason.field.1028.Person": "Booksis ei ole sellise koodiga kasutajat.",
    "reason.field.1075.SerNr": "Books ei tee kandeid väljaspool arvestusaastaid: see kuupäev ei ole ühegi selle ettevõtte arvestusaasta sees (moodul Finants, Arvestusaastad). Kasutage kuupäeva, mis jääb arvestusaasta sisse, või lisage see aasta kõigepealt Excellent Booksis.",
    "reason.field.1058.VATCode": "Books vajab sellel real käibemaksukoodi (VATCode). Ettemakse puhul on see selle müügi käibemaksukood, mille eest ettemakse tehakse.",
    "reason.field.1120.ArtCode": "Books ei tunne sellel real olevat artikli koodi.",
    "reason.field.1574.Quant": "Books ei luba sellel real negatiivset kogust. Kreeditarvele märgitakse positiivsed kogused. Koostage see registris IVVc (InvType 3, krediteeritava arve number väljal CredInv) või kasutage algsel arvel käsku „Kreeditarve“.",
    "reason.field.2072.OrdRow": "Väljal CredInv märgitud arve peab enne krediteerimist olema Excellent Booksis kinnitatud.",
    "reason.field.2072.CredInv": "Väljal CredInv märgitud arve peab enne krediteerimist olema Excellent Booksis kinnitatud.",
    "reason.field.1119.OrdRow": "Books ei leidnud krediteeritavat arvet. Märkige selle arve number väljale CredInv.",
    "reason.field.1119.CredInv": "Books ei leidnud krediteeritavat arvet. Märkige selle arve number väljale CredInv.",
    "reason.field.1218.OrdRow": "Väljal CredInv märgitud arve kuulub teisele kliendile. Kasutage sama kliendi koodi (CustCode) mis sellel arvel.",
    "reason.field.1218.CredInv": "Väljal CredInv märgitud arve kuulub teisele kliendile. Kasutage sama kliendi koodi (CustCode) mis sellel arvel.",
    "reason.field.2210.ArtCode": "Selles ettevõttes peab igal real, kus on kogus või hind, olema artikli kood. Ainult tekstiga (Spec) real pole artiklit vaja.",
    "reason.field.1120.VATCode": "Books ei tunne sellel real olevat käibemaksukoodi. Kasutage käibemaksukoodi, mis selles ettevõttes on olemas, näiteks varasematel dokumentidel. Artiklireal jätke VATCode tühjaks, siis võtab Books artikli enda koodi.",
    "reason.field.1007.AccNumber": "Books ei tunne sellel real olevat kontot.",
    "reason.field.1120.VECode": "Books ei tunne seda tarnija koodi.",
    "reason.field.20872.VECode": "Books keeldus, sest tarnija on suletud. Kontrollige tarnija kontaktikaarti Excellent Booksis.",
    "reason.field.20869.VECode": "Books keeldus, sest tarnija on ootel. Selgitage välja, kes tarnija ootele pani.",
    "reason.field.1030.PayVal": "Books keeldus, sest dokumendil pole summasid ja midagi pole kandesse panna. Sisestage kõigepealt summad dokumendi ridadele.",
    "reason.field.1256.PayDeal": "Books vajab tasumistingimust, mis on Booksis olemas.",
    "reason.field.1501432.RegNr1": "Selles ettevõttes peab ettevõtte kontaktikaardil olema registrikood (RegNr1). Lisage ettevõtte registrikood; eraisikul pole seda vaja.",
    "reason.field.1582.CurncyCode": "Books ei tunne seda valuutakoodi. Kasutage valuutat, mis selles ettevõttes on olemas, näiteks varasematel dokumentidel (nt EUR või USD).",
    "reason.field.30229.eMail": "Books ei võtnud e-posti aadressi vastu. Sisestage üks aadress, näiteks name@example.com.",
    "reason.field.1120.CountryCode": "Books ei tunne seda riigi koodi. Kasutage koodi Booksi enda riikide loendist (näiteks EE, LV või FI).",
    "reason.field.1120.Group": "Books ei tunne seda klassi koodi.",
    "reason.field.1951.VATCode": "Booksi teatel on käibemaksukood puudu või Books ei tunne seda. Kasutage käibemaksukoodi, mis selles ettevõttes on olemas, näiteks varasematel dokumentidel või artiklitel.",
    "reason.field.1120.PLCode": "Books ei tunne seda hinnakirja koodi.",
    "reason.field.25601.CustCode": "Books ei tunne seda kliendi koodi.",
    "reason.field.1931.SalesAcc": "Books ei tunne seda müügikontot.",
    "reason.field.1290.PLReplCode": "Books ei tunne väljal PLReplCode märgitud hinnakirja.",
    "reason.field.1058.PLReplCode": "Kuupäevadega hinnakiri asendab nendel kuupäevadel teist hinnakirja: märkige selle hinnakirja kood väljale PLReplCode.",
    "reason.field.43020.StartDate": "Alguskuupäev on lõpukuupäevast hilisem. Sisestage kuupäevad õiges järjekorras.",
    "reason.field.1075.Number": "Books ei tee kandeid väljaspool arvestusaastaid: see kuupäev ei ole ühegi selle ettevõtte arvestusaasta sees (moodul Finants, Arvestusaastad). Kasutage kuupäeva, mis jääb arvestusaasta sisse, või lisage see aasta kõigepealt Excellent Booksis.",
    "reason.field.1043.Objects": "Books ei tunne sellel real olevat objekti.",
    "reason.field.1545.Code": "Booksi teatel on see kood juba kasutusel (üks hinnakirja kood tähistab ühte hinnakirja, olenemata kuupäevadest). Kasutage teist koodi või muutke olemasolevat.",
    "reason.field.2242.EndTime": "Lõpuaeg on varasem kui algusaeg. Sisestage lõpuaeg, mis on pärast algusaega (StartTime), või jätke see tühjaks.",
    "reason.field.1058.EndDate": "Books vajab lõpukuupäeva (EndDate), mis on alguskuupäevaga (TransDate) sama või hilisem. Sama teate annab Books siis, kui lõpukuupäev on alguskuupäevast varasem.",
    "reason.field.1028.MainPersons": "Booksis ei ole sellise koodiga kasutajat.",
    "reason.field.1969.ActType": "Books ei tunne seda tegevuse tüüpi.",
    "reason.header.1120.CustCode": "Books ei tunne seda kliendi koodi.",
    "reason.header.1120.ArtCode": "Books ei tunne seda artikli koodi.",
    "reason.named.1010": "Books vajab väljal {field} kontot.",
    "reason.named.1053": "Books vajab väljal {field} kuupäeva. Sisestage see kuupäev.",
    "reason.named.1142": "Books ei võtnud väljal {field} olevat kuupäeva vastu. Kontrollige seda kuupäeva.",
}

WRITE_SUMMARY = {
    "saved": ("Saved.", "Salvestatud."),
    "unconfirmed": ("Saved, not confirmed.", "Salvestatud, kinnitamata."),
    "confirmed": ("Confirmed.", "Kinnitatud."),
    "unsaved": ("Not saved.", "Salvestamata."),
    "changed": ("Not saved: this record was changed in Excellent Books after the preview.",
                "Salvestamata: seda kirjet muudeti Excellent Booksis pärast eelvaadet."),
    "confirmation_changed": ("This approval did not confirm the record because it changed after the preview — check it in Excellent Books.",
                             "See kinnitus kirjele ei rakendunud, sest seda muudeti pärast eelvaadet. Kontrollige kirjet Excellent Booksis."),
    "partial": ("Some changes were not saved.", "Osa muudatusi jäi salvestamata."),
    "uncertain": ("The save could not be confirmed. Check in Excellent Books before trying again.",
                  "Salvestamist ei õnnestunud kinnitada. Enne uuesti proovimist kontrollige Excellent Booksis."),
    "check": ("Check in Excellent Books.", "Kontrollige Excellent Booksis."),
    "receipt_unapproved": ("Saved. Approve the receipt in Excellent Books.",
                           "Salvestatud. Kinnitage laosissetulek Excellent Booksis."),
    "awaiting_approval": ("Waiting for approval.", "Ootab kinnitamist."),
    "approved": ("Approved. Waiting to save.", "Kinnitatud. Ootab salvestamist."),
    "executing": ("Saving the change.", "Muudatust salvestatakse."),
    "already": ("Already up to date.", "Juba ajakohane."),
}

# Hosted-only copy, per language in HOSTED_TEXTS below. What the AI reads (a tool's "why") stays
# English (hosted_text(key) with no language); the pages follow Accept-Language (hosted_copy).
_HOSTED_EN = {
    "gone": (
        "This change is no longer waiting. It may have expired, been declined, or been lost "
        "when the service restarted. If you pressed Approve, check Excellent Books before "
        "asking the assistant to prepare it again."
    ),
    "hosted_inbox": "Changes waiting for your review",
    "hosted_empty": "No previews are waiting for your approval.",
    "hosted_open_where_connected_title": "Open the link where you connected",
    "hosted_open_where_connected": (
        "Open this link in the browser where you connected Excellent Books. It works there until the "
        "service restarts. If the service restarted or you want to approve in a different browser, "
        "disconnect the connector in your AI service and connect it again. If you already pressed "
        "Approve, check Excellent Books first. The change may already be saved. After reconnecting, "
        "ask the assistant to prepare the change again. If you turned on chat approval, it keeps "
        "working after a restart."
    ),
    "signin_personal_data": "Personal data",
    "signin_changes": "Changes",
    "signin_done_signout": "To sign out, tell your AI: “Sign me out of Excellent Books.”",
    "signout_title": "How to sign out",
    "signout_help": (
        "Tell your AI: \u201cSign me out of Excellent Books.\u201d You are signed out at once. "
        "Removing the connector from your AI app alone does not sign you out. You can also "
        "withdraw access in MyStandard; that takes effect within an hour."
    ),
    "hosted_client": "AI app (as the app names itself)",
    "hosted_client_unknown": "No app name given",
    "hosted_signin_time": "Signed in",
    "signed_in_now": "Just now",
    "signed_in_one": "1 minute ago",
    "signed_in_many": "{minutes} minutes ago",
    "preview_one": "Preview valid for 1 more minute",
    "preview_many": "Preview valid for {minutes} more minutes",
    "approval_one": "Approval valid for 1 more minute",
    "approval_many": "Approval valid for {minutes} more minutes",
    "hosted_preview_until": "Preview valid until",
    "hosted_approval_until": "Approval valid until",
    "hosted_approved": "Approved. Go back to the chat to continue.",
    "hosted_approval_expired": "The approval expired. Nothing was written. Make a new preview.",
    # Opus review of 45f, N6: a restart loses every plan, so it says to prepare it again.
    "hosted_draining": "The service is restarting. If you already approved this change, check "
                       "Excellent Books first. When the service is back, sign in again and ask "
                       "the assistant to prepare the change again.",
    "hosted_audit_unavailable": "The write audit is unavailable. Ask the assistant to prepare "
                                "this change again before approving it.",
    "hosted_audit_notice": "Excellent keeps a write audit trail for about 90 days, including the "
                           "document number. The preview stays in memory.",
}

# Task 53, Teie. Checked with the Estonian NLP tools 2026-11-19 (spelling, object case,
# officialese, compounds); only Excellent's own names were flagged. Kaupo reads it before release.
_HOSTED_ET = {
    "gone": (
        "See muudatus ei oota enam kinnitamist. Võib-olla see aegus, sellest loobuti või see "
        "kadus teenuse taaskäivitamisel. Kui vajutasite Kinnita, kontrollige enne Excellent "
        "Booksist, kas muudatus on tehtud, ja alles siis paluge tehisintellektil see uuesti ette "
        "valmistada."
    ),
    "hosted_inbox": "Teie kinnitust ootavad muudatused",
    "hosted_empty": "Ühtegi eelvaadet ei oota Teie kinnitust.",
    "hosted_open_where_connected_title": "Avage link seal, kus ühenduse lõite",
    "hosted_open_where_connected": (
        "Avage link brauseris, kus ühendasite Excellent Booksi. Link töötab seal kuni teenuse "
        "taaskäivitamiseni. Kui teenus on taaskäivitunud või soovite kinnitada teises brauseris, "
        "eemaldage oma tehisintellekti rakendusest Excellent Booksi ühendus ja looge see uuesti. "
        "Kui vajutasite juba nupule Kinnita, kontrollige kõigepealt Excellent Booksist, kas "
        "muudatus on salvestatud. Pärast ühenduse taastamist paluge tehisintellektil muudatus "
        "uuesti ette valmistada. Kui lülitasite vestluses kinnitamise sisse, töötab see ka pärast "
        "taaskäivitust."
    ),
    "signin_personal_data": "Isikuandmed",
    "signin_changes": "Muudatused",
    "signin_done_signout": ("Väljalogimiseks kirjutage oma tehisintellektile: "
                            "„Logi mind Excellent Booksist välja.“"),
    "signout_title": "Kuidas välja logida",
    "signout_help": (
        "Kirjutage oma tehisintellektile: \u201eLogi mind Excellent Booksist välja.\u201c Teid "
        "logitakse kohe välja. Kui eemaldate ühenduse ainult oma tehisintellekti rakendusest, "
        "jääte endiselt sisse logituks. Juurdepääsu saate tühistada ka MyStandardis. "
        "See jõustub tunni jooksul."
    ),
    "hosted_client": "Tehisintellekti rakendus (rakenduse enda antud nimi)",
    "hosted_client_unknown": "Rakendus ei andnud oma nime",
    "hosted_signin_time": "Sisse logitud",
    "signed_in_now": "Äsja",
    "signed_in_one": "1 minut tagasi",
    "signed_in_many": "{minutes} minutit tagasi",
    "preview_one": "Eelvaade kehtib veel 1 minut",
    "preview_many": "Eelvaade kehtib veel {minutes} minutit",
    "approval_one": "Kinnitus kehtib veel 1 minut",
    "approval_many": "Kinnitus kehtib veel {minutes} minutit",
    "hosted_preview_until": "Eelvaade kehtib kuni",
    "hosted_approval_until": "Kinnitus kehtib kuni",
    "hosted_approved": "Kinnitatud. Jätkamiseks minge tagasi vestlusse.",
    "hosted_approval_expired": "Kinnitus aegus. Midagi ei salvestatud. Koostage uus eelvaade.",
    "hosted_draining": "Teenus taaskäivitub. Kui olete selle muudatuse juba kinnitanud, "
                       "kontrollige kõigepealt Excellent Booksi. Kui teenus töötab jälle, logige "
                       "uuesti sisse ja paluge tehisintellektil muudatus uuesti ette valmistada.",
    "hosted_audit_unavailable": "Salvestatud muudatuste auditijälg ei ole kättesaadav. Enne "
                                "kinnitamist paluge tehisintellektil see muudatus uuesti ette "
                                "valmistada.",
    "hosted_audit_notice": "Excellent hoiab salvestatud muudatuste auditijälge umbes 90 päeva, "
                           "koos dokumendi numbriga. Eelvaadet hoitakse mälus.",
}

HOSTED_TEXTS = {"en": _HOSTED_EN, "et": _HOSTED_ET}

TEXTS = {
    "en": {
        "title": "Review the change before saving",
        "server": "Server",
        "company": "Company",
        "books_user": "Books user",
        "target": "Target",
        "operation": "Operation",
        "fields": "Fields and document preview",
        "col_field": "Field",
        "col_before": "Before",
        "col_after": "After",
        "col_value": "Value",
        "lines": "Lines",
        "line": "Line",
        "new_line": "new line",
        "record_type": "Record type",
        "chat_record": "Record",
        "chat_new_record": "new record",
        "chat_code": "Approval code",
        "details": "Other details",
        "document_now": "The document as it is now (open to see every field and line)",
        "line_now": "The whole line as it is now",
        "warning": "Warning",
        "note": "Note",
        "result": "Result",
        "ledger": "Approval acknowledgement",
        "ack": "I understand what approving this does and that it cannot be undone here",
        "ack_required": "Please acknowledge the warning before approving.",
        "attachments_busy": "Excellent Books is busy. Try again later.",
        "attachments_missing": "Choose a file for each attachment on the approval page.",
        "attachments_pick": "Choose a file for each name below. Then you can approve.",
        "attachments_limit": "Attach at most 10 files and 50 MB in one plan.",
        "attachments_duplicate": "Two files have the same name and size in KB. Rename one of them.",
        "attachments_ended": "Your Excellent Books session ended. Please reconnect.",
        "ledger_payment": "Payment acknowledgement",
        "ack_payment": "I understand this changes a payment and cannot be undone here",
        "ack_required_payment": "Please acknowledge the payment warning before approving.",
        "chat_warning": "Approving this change cannot be undone here.",
        "chat_warning_payment": "Approving changes the payment and cannot be undone here.",
        "unfinished_write": (
            "The earlier write of {description} to {register} at {time} may not have finished. "
            "Check it in Excellent Books before you approve."
        ),
        "unfinished_description_unknown": "an unknown change",
        "unfinished_description_goods_receipt_one": "a goods receipt, {count} line",
        "unfinished_description_goods_receipt_many": "a goods receipt, {count} lines",
        "unfinished_description_items_one": "an item batch, {count} write",
        "unfinished_description_items_many": "an item batch, {count} writes",
        "unfinished_description_contacts_one": "a contact batch, {count} write",
        "unfinished_description_contacts_many": "a contact batch, {count} writes",
        "unfinished_description_record_change_one": "a record change, {count} write",
        "unfinished_description_record_change_many": "a record change, {count} writes",
        "unfinished_description_records_many": "several records, {count} writes",
        "unfinished_register_unknown": "an unknown register",
        "unfinished_time_unknown": "an unknown time",
        "unfinished_checked": "I checked Excellent Books",
        "unfinished_required": "Check Excellent Books and tick the box before approving.",
        "unfinished_unavailable": "The warning could not be cleared. If the earlier change is "
                                  "still being saved, wait for it to finish.",
        "approve": "Approve",
        "decline": "Decline",
        "decline_all": "Decline all",
        "queued": "Queued previews",
        "expired": "The preview expired. Make a new preview before approving.",
        "declined": "Declined. This preview will not be applied.",
        "approved": "Approved. Saving the change...",
        "done": "The result is shown below.",
        "executing": "This preview is being applied. Check the result in the chat.",
        "error": "The request could not be accepted.",
        "other_browser": ("This page opens only in the browser where it was first opened. "
                          "Use that browser, or ask the AI in the chat to prepare the change again."),
        "approval_unavailable": ("This approval link has already been used or has expired. "
                                 "Return to the chat. If you already clicked Approve, check "
                                 "Excellent Books before asking for a new preview."),
        "already_used": "This preview was already approved. Check its progress in the chat.",
        "connection_changed": ("This preview belongs to another Books connection than the one "
                               "saved now. Nothing was saved. Ask the AI to prepare it again."),
        "connection_changed_result": ("This change belongs to another Books connection than the "
                                      "one saved now. Check its result in the chat."),
        "settings_unreadable": ("The connection settings could not be read just now, so no "
                                "details are shown and nothing new is started. Reload this page "
                                "in a moment."),
        "consent_needed": ("Consent to share this data is switched off for this Books connection, "
                           "so no details are shown. Switch it on in the connection settings, "
                           "then reload this page."),
        "race_gap": (
            "If someone changes the same document in Books at the very moment it is saved, "
            "that cannot be prevented. You will be told after saving."
        ),
        "signin_title": "Sign in to Excellent Books",
        "signin_address": "Excellent Books server address",
        "signin_address_hint": ("For example https://yourcompany.excellent.ee:1234 — ask your Books "
                                "administrator if you are unsure."),
        "signin_company_hint": ("Enter the code from the Code column of the Companies list in Books, for example 1 or MED. "
                                "The same MyStandard sign-in is used for every company."),
        "signin_company_add": "+ Add company",
        "signin_company_remove": "Remove company",
        "signin_intro": ("Connect your AI service to your Excellent Books. You sign in with "
                         "MyStandard; this page never asks for a Books password."),
        "signin_client": "Sign-in requested by {client}.",
        "signin_client_unnamed": "an AI app",
        "signin_gdpr_scroll": "Scroll in the box to read the full text.",
        "signin_gdpr_tick": "I agree to share personal data with my AI service",
        "signin_writes_tick": "The AI may prepare changes. Each change waits for my approval",
        "signin_chat_tick": "Approve changes in the chat",
        "signin_chat_help": _claims.CHAT_APPROVAL,
        "signin_submit": "Sign in with MyStandard",
        # Sentences Kaupo approved 2026-11-27 (Sol review of 4fd2ddc: this still said disconnect).
        "signin_stay": ("You stay signed in until you sign out. To sign out, tell your AI: "
                        "“Sign me out of Excellent Books.”"),
        "signin_invalid": "Please start the sign-in again from your AI service.",
        "signin_address_refused": ("This server address is not on the list of Excellent Books "
                                   "servers. Check the address and the port, or ask your "
                                   "Excellent consultant."),
        "signin_company_from_address": ("The address you pasted names another company than the "
                                        "form did. The company code below is now the one "
                                        "from the address: check it and sign in again."),
        "signin_unreachable": "We cannot reach the Excellent Books server.",
        "signin_mystandard_cancelled": "The MyStandard sign-in was not finished. Try again.",
        "signin_mystandard_unavailable": "MyStandard did not answer. Try again in a minute.",
        "signin_mystandard_refused": ("Excellent Books did not accept this MyStandard sign-in. "
                                     "Your Books user needs your MyStandard e-mail as its login "
                                     "e-mail; ask your Books administrator."),
        "signin_connector_blocked": ("Excellent Books did not respond to this connection request. "
                                     "Check the server address. If it is correct, ask the server "
                                     "administrator to allow connections from 80.79.120.239."),
        "signin_rest_api_refused": ("Your Books user is not allowed to use the REST API. Ask your "
                                    "Books administrator to switch on the Rest API action for "
                                    "your user, then sign in again."),
        "signin_company_named": ("Company {company} did not open with this sign-in. Remove it from "
                                 "the list, or ask your Books administrator for access."),
        "signin_link_expired": ("This sign-in link was already used or has expired. Go back to your "
                                "AI app and connect Excellent Books again."),
        "signin_done_title": "You are signed in",
        "signin_done_companies": "Connected companies: {companies}.",
        "signin_done_back": "Taking you back to your AI service.",
        "signin_done_continue": "Continue",
        "signin_gdpr_required": "Please tick the personal data box.",
        "signin_company_invalid": "Enter each company code once, without spaces, for example 1 or MED.",
        "signin_limited": "There have been too many sign-in attempts. Please try again later.",
        "signin_busy": "Sign-in is busy. Please try again later.",
        "signin_in_progress": "Sign-in is already in progress.",
        "signin_unavailable": "Sign-in is unavailable right now. Please try again later.",
    },
    "et": {
        "title": "Vaadake muudatus enne salvestamist üle",
        "server": "Server",
        "company": "Ettevõte",
        "books_user": "Booksi kasutaja",
        "target": "Muudetav kirje",
        "operation": "Toiming",
        "fields": "Väljad ja dokumendi eelvaade",
        "col_field": "Väli",
        "col_before": "Enne",
        "col_after": "Pärast",
        "col_value": "Väärtus",
        "lines": "Read",
        "line": "Rida",
        "new_line": "uus rida",
        "record_type": "Kirje liik",
        "chat_record": "Kirje",
        "chat_new_record": "uus kirje",
        "chat_code": "Kinnituskood",
        "details": "Muud andmed",
        "document_now": "Dokument praegu (avage, et näha kõiki välju ja ridu)",
        "line_now": "Kogu rida praegu",
        "warning": "Hoiatus",
        "note": "Märkus",
        "result": "Tulemus",
        "ledger": "Kinnitamise hoiatus",
        "ack": "Mõistan, mida kinnitamine teeb, ja et seda ei saa siin tagasi võtta",
        "ack_required": "Enne kinnitamist märkige, et mõistate hoiatust.",
        "attachments_busy": "Excellent Books on praegu hõivatud. Proovige hiljem uuesti.",
        "attachments_missing": "Valige kinnituslehel iga manuse jaoks fail.",
        "attachments_pick": "Valige iga nime juurde fail. Seejärel saate kinnitada.",
        "attachments_limit": "Ühele muudatusele saate lisada kuni 10 faili kogumahuga kuni 50 MB.",
        "attachments_duplicate": "Kahel failil on sama nimi ja suurus kilobaitides. Muutke ühe faili nime.",
        "attachments_ended": "Teie Excellent Booksi seanss lõppes. Looge ühendus uuesti.",
        "ledger_payment": "Makse kinnitus",
        "ack_payment": "Mõistan, et see muudab makset ja seda ei saa siin tagasi võtta",
        "ack_required_payment": "Enne kinnitamist märkige, et mõistate makset puudutavat hoiatust.",
        "chat_warning": "Kinnitamist ei saa siin tagasi võtta.",
        "chat_warning_payment": "Kinnitamine muudab makset ja seda ei saa siin tagasi võtta.",
        "unfinished_write": (
            "Varasem salvestamine võis jääda pooleli ({description}, register {register}, "
            "aeg {time}). Kontrollige seda enne kinnitamist Excellent Booksis."
        ),
        "unfinished_description_unknown": "tundmatu muudatus",
        "unfinished_description_goods_receipt_one": "laosissetulek, {count} rida",
        "unfinished_description_goods_receipt_many": "laosissetulek, {count} rida",
        "unfinished_description_items_one": "artiklite partii, {count} salvestamine",
        "unfinished_description_items_many": "artiklite partii, {count} salvestamist",
        "unfinished_description_contacts_one": "kontaktide partii, {count} salvestamine",
        "unfinished_description_contacts_many": "kontaktide partii, {count} salvestamist",
        "unfinished_description_record_change_one": "kirje muudatus, {count} salvestamine",
        "unfinished_description_record_change_many": "kirje muudatus, {count} salvestamist",
        "unfinished_description_records_many": "mitu kirjet, {count} salvestamist",
        "unfinished_register_unknown": "teadmata",
        "unfinished_time_unknown": "teadmata",
        "unfinished_checked": "Kontrollisin Excellent Booksis",
        "unfinished_required": "Enne kinnitamist kontrollige Excellent Booksis ja märkige ruut.",
        "unfinished_unavailable": "Hoiatust ei õnnestunud eemaldada. Kui varasemat muudatust "
                                  "veel salvestatakse, oodake salvestamise lõppu.",
        "approve": "Kinnita",
        "decline": "Loobu",
        "decline_all": "Loobu kõigist",
        "queued": "Ootel eelvaated",
        "expired": "Eelvaade aegus. Enne kinnitamist koostage uus eelvaade.",
        "declined": "Loobusite. Seda muudatust ei salvestata.",
        "approved": "Kinnitatud. Muudatust salvestatakse...",
        "done": "Tulemus on allpool.",
        "executing": "Muudatust salvestatakse. Tulemust näete vestluses.",
        "error": "Päringut ei saanud vastu võtta.",
        "other_browser": ("See leht avaneb ainult brauseris, kus see esimest korda avati. "
                          "Kasutage seda brauserit või paluge tehisintellektil muudatus vestluses uuesti koostada."),
        "approval_unavailable": ("Seda kinnituslinki on juba kasutatud või see on aegunud. "
                                 "Pöörduge tagasi vestlusse. Kui vajutasite juba Kinnita, kontrollige "
                                 "enne uue eelvaate küsimist Excellent Booksis."),
        "already_used": "See eelvaade on juba kinnitatud. Selle edenemist näete vestluses.",
        "connection_changed": ("See eelvaade kuulub teisele Booksi ühendusele kui praegu "
                               "salvestatud ühendus. Midagi ei salvestatud. Paluge "
                               "tehisintellektil see uuesti koostada."),
        "connection_changed_result": ("See muudatus kuulub teisele Booksi ühendusele kui praegu "
                                      "salvestatud ühendus. Tulemust näete vestluses."),
        "settings_unreadable": ("Ühenduse seadeid ei õnnestunud praegu lugeda, seega ei näidata "
                                "siin üksikasju ega alustata midagi uut. Laadige leht hetke pärast "
                                "uuesti."),
        "consent_needed": ("Selle Booksi ühenduse andmete jagamise nõusolek on välja lülitatud, "
                           "seega ei näidata siin üksikasju. Lülitage nõusolek ühenduse seadetes "
                           "sisse ja laadige leht uuesti."),
        "race_gap": (
            "Kui keegi muudab sama dokumenti Booksis täpselt salvestamise hetkel, ei saa seda "
            "ära hoida. Sellest antakse teada pärast salvestamist."
        ),
        "signin_title": "Logige Excellent Booksi sisse",
        "signin_address": "Excellent Booksi serveri aadress",
        "signin_address_hint": ("Näiteks https://teieettevote.excellent.ee:1234 — kui Te pole kindel, "
                                "küsige oma Booksi administraatorilt."),
        "signin_company_hint": ("Sisestage ettevõtte kood Booksi ettevõtete loendi veerust Kood, näiteks 1 või MED. "
                                "Üks MyStandardi konto avab kõik loendis olevad ettevõtted."),
        "signin_company_add": "+ Lisa ettevõte",
        "signin_company_remove": "Eemalda ettevõte",
        "signin_intro": ("Ühendage oma tehisintellekti teenus Excellent Booksiga. Logige sisse "
                         "MyStandardiga. Sellel lehel ei küsita Teie Booksi parooli."),
        "signin_client": "Sisselogimise algatas {client}.",
        "signin_client_unnamed": "tehisintellekti rakendus",
        "signin_gdpr_scroll": "Kogu teksti lugemiseks kerige kasti sisu.",
        "signin_gdpr_tick": "Nõustun isikuandmete jagamisega oma tehisintellekti teenusega",
        "signin_writes_tick": ("Luban tehisintellekti teenusel muudatusi ette valmistada. "
                               "Iga muudatus ootab minu kinnitust"),
        "signin_chat_tick": "Luban muudatusi vestluses kinnitada",
        "signin_chat_help": _claims.CHAT_APPROVAL_ET,
        "signin_submit": "Logi sisse MyStandardiga",
        "signin_stay": ("Te jääte sisse logituks, kuni logite välja. Väljalogimiseks kirjutage "
                        "oma tehisintellektile: „Logi mind Excellent Booksist välja.“"),
        "signin_invalid": "Palun alustage sisselogimist uuesti oma tehisintellekti teenusest.",
        "signin_address_refused": ("Seda serveri aadressi ei ole Excellent Booksi serverite "
                                   "loendis. Kontrollige aadressi ja porti või küsige oma "
                                   "Excellenti konsultandilt."),
        "signin_company_from_address": ("Kleebitud aadressis on teine ettevõte kui vormil. "
                                        "Allpool on nüüd aadressis olev ettevõtte kood: "
                                        "kontrollige seda ja logige uuesti sisse."),
        "signin_unreachable": "Excellent Booksi serveriga ei õnnestu ühendust saada.",
        "signin_mystandard_cancelled": "MyStandardiga sisselogimine jäi pooleli. Proovige uuesti.",
        "signin_mystandard_unavailable": "MyStandard ei vastanud. Proovige minuti pärast uuesti.",
        "signin_mystandard_refused": ("Excellent Books ei lubanud MyStandardiga sisse logida. "
                                     "Teie Booksi kasutaja sisselogimise e-posti aadress peab olema "
                                     "sama mis MyStandardis. Pöörduge oma Booksi administraatori poole."),
        "signin_connector_blocked": ("Excellent Books ei vastanud Teie ühendustaotlusele. "
                                     "Kontrollige serveri aadressi. Kui aadress on õige, paluge "
                                     "serveri halduril lubada ühendused aadressilt 80.79.120.239."),
        "signin_rest_api_refused": ("Teie Booksi kasutajal pole lubatud REST API-t kasutada. "
                                    "Paluge Booksi administraatoril lubada Teie kasutajale "
                                    "tegevus „Rest API“ ja logige seejärel uuesti sisse."),
        "signin_company_named": ("Ettevõtet {company} ei õnnestunud selle kontoga avada. "
                                 "Eemaldage see loendist või küsige ligipääsu oma Booksi "
                                 "administraatorilt."),
        "signin_link_expired": ("See sisselogimislink on juba kasutatud või aegunud. Minge tagasi "
                                "oma tehisintellekti rakendusse ja looge uuesti ühendus Excellent Booksiga."),
        "signin_done_title": "Olete sisse logitud",
        "signin_done_companies": "Ühendatud ettevõtted: {companies}.",
        "signin_done_back": "Suuname Teid tagasi Teie tehisintellekti teenusesse.",
        "signin_done_continue": "Jätka",
        "signin_gdpr_required": "Palun märkige isikuandmete ruut.",
        "signin_company_invalid": "Sisestage iga ettevõtte kood üks kord ja tühikuteta, näiteks 1 või MED.",
        "signin_limited": "Sisselogimiskatseid on olnud liiga palju. Palun proovige hiljem uuesti.",
        "signin_busy": "Server on praegu hõivatud. Palun proovige hiljem uuesti.",
        "signin_in_progress": "Sisselogimine on juba pooleli.",
        "signin_unavailable": "Sisselogimine ei ole praegu saadaval. Palun proovige hiljem uuesti.",
    },
}


# The Connect Excellent Books page in plugin mode (slice 3). The Estonian strings were
# approved by Kaupo 2026-11-24 (spell and officialese checked); the product facts in the consultant request come from Excellent
# Knowledge (Rest API setup KKK: the web port; the Companies register; access group action Rest API).
_SETTINGS_TEMPLATES = {
    "en": {
        "title": "Connect Excellent Books",
        "intro": "Connect {assistant} to your Excellent Books. These details stay on this computer.",
        "server": "Server address",
        "server_hint": "For example a123.excellent.ee:1502",
        "company": "Companies in Books",
        "company_number_heading": "Code",
        "company_name_heading": "Name (optional)",
        "company_number": "Company code",
        "company_name": "Company name (optional)",
        "company_add": "+ Add company",
        "company_remove": "Remove company",
        "company_hint": ("Enter the code from the Code column of the Companies list in Books, for example 1 or MED. "
                         "The same Books user and password are used for every company. "
                         "For several companies we strongly recommend a global user."),
        "user": "Books user",
        "password": "Password",
        "password_keep": ("Leave empty to keep the saved password. If you change the server or "
                          "user, type the password again."),
        "destination": "Test connection and save signs in to:",
        "consent_heading": "Personal data",
        "consent_yes": ("I have read this text and agree that personal data from my Excellent "
                        "Books may be sent to {ai_company} as described."),
        "save": "Test connection and save",
        "dont_know": "I don't know these details",
        "dont_know_help": ("Copy this request and send it to your Excellent consultant or Books "
                           "administrator. Nothing is sent from this page."),
        "copy_request": "Copy the request",
        "copied": "Copied.",
        "request_text": (
            "Hello,\n\nI am connecting Excellent Books to {assistant} ({request_install}). "
            "Please send me these details:\n"
            "1. The Excellent Books server address with its web port, for example "
            "a123.excellent.ee:1502. A Books administrator sets the web port in the Technics "
            "module, register Program Settings, field Web port.\n"
            "2. Our company code in Books (its code in the Companies register).\n"
            "3. My Books user name, and that my access group allows the action Rest API.\n\n"
            "I will type my password myself.\n\nThank you."),
        "connected": "Connected - {back_to} and type continue.",
        "credentials": "Excellent Books refused the user or password. Nothing was saved.",
        "unreachable": ("The Excellent Books server could not be reached. Check the server "
                        "address and try again. Nothing was saved."),
        "connector_blocked": ("Excellent Books did not respond to this connection request. "
                              "Check the server address. If it is correct, ask the server administrator "
                              "to allow connections from this computer's address. Nothing was saved."),
        "company_missing": "Company {company} does not exist on that Books server. Nothing was saved.",
        "company_access": ("Could not reach company {company}. Use a global user with access to "
                           "every listed company. Nothing was saved."),
        "company_timeout": "Sign-in timed out at company {company}. Nothing was saved.",
        "company_timeout_after_sign_in": ("Sign-in timed out at company {company}. "
                                          "Earlier companies signed in. Nothing was saved."),
        "not_books": ("That address does not answer like an Excellent Books server. Check the "
                      "server address. Nothing was saved."),
        "rest_off": ("This Books user may not use the Rest API. A Books administrator can allow "
                     "it in the user's access group (action Rest API). Nothing was saved."),
        "unavailable": ("The connection could not be tested just now. Nothing was saved. Try "
                        "again in a few minutes."),
        "control_unreachable": ("The connection could not be tested: this computer got no "
                                "confirmation from knowledge.excellent.ee. Check the internet "
                                "connection and that this computer can reach "
                                "knowledge.excellent.ee (a firewall may block it), then try "
                                "again. Nothing was saved."),
        "missing": "Fill in the server address, company code, Books user and password.",
        "address_invalid": ("That server address cannot be used. Enter it like "
                            "a123.excellent.ee:1502."),
        "https_only": ("This connection uses https only. Enter the address without http://, for "
                       "example a123.excellent.ee:1502."),
        "company_invalid": ("Enter each company code once, without spaces, for example 1 or MED. "
                            "Company names cannot contain commas or semicolons."),
        "user_invalid": "The Books user cannot contain a colon.",
        "password_needed": ("Type the password: the server or user is new, so the saved "
                            "password is not used. Nothing was sent."),
        "password_invalid": "The password cannot contain a line break.",
        "gdpr_required": "Tick the personal data box to connect. Nothing was sent.",
        "stale": ("The settings changed since this page was loaded, so nothing was saved or "
                  "sent. The page now shows the saved settings: repeat your change."),
        "stale_after_test": ("The settings changed while the connection was being tested, so "
                             "nothing was saved. The page now shows the saved settings: repeat "
                             "your change."),
        "consent_failed": ("The personal data consent could not be recorded, so nothing was "
                           "saved. Press Test connection and save again."),
        "save_failed": "The settings could not be saved. Nothing was changed. Try again.",
        "forget_failed": ("The saved login could not be removed. Nothing was changed: the personal "
                          "data consent is still in force. Press Remove saved login again."),
        "forget_consent_failed": ("The saved login was removed, so {assistant} can no longer read your "
                                  "Books, but withdrawing the personal data consent could not be "
                                  "recorded. Contact Excellent support."),
        "consent_kept": ("The settings could not be saved, and the personal data consent just "
                         "given could not be taken back. If this computer already had a saved "
                         "login for this connection, it is in use again. Try again, or use "
                         "Remove saved login."),
        "connected_to": "Connected to {host}, company {company}, user {user}.",
        "connected_to_companies": "Connected to {host}, companies {company}, user {user}.",
        "consent_given": "Personal data consent given.",
        "consent_show": "Show the personal data text",
        "unreadable": "The saved settings could not be read just now. Reload this page in a moment.",
        "in_progress": "This save is still running. Reload the page in a moment to see the result.",
        "error": "The request could not be accepted. Reload this page.",
        "more_heading": "More settings",
        "writes": "Allow saving changes",
        "writes_help": _claims.ONE_SWITCH,
        "chat": "Approve in chat",
        "chat_help": _claims.CHAT_APPROVAL,
        "restart_note": ("Turning saving changes or chat approval on takes effect after {assistant} "
                         "restarts the connector: {restart}. Turning "
                         "them off takes effect at once."),
        "options_save": "Save these choices",
        "options_saved": ("Saved. Anything you turned on takes effect after {app_name} "
                          "restarts; anything you turned off is off now."),
        "forget_heading": "Remove saved login",
        "forget_help": ("Removes the saved server, company, user and password from this computer "
                        "and withdraws the personal data consent for this connection."),
        "forget_confirm": "Yes, remove the saved login",
        "forget": "Remove saved login",
        "forget_needs_confirm": "Tick the box to confirm, then press Remove saved login.",
        "forgotten": "The saved login was removed and the personal data consent withdrawn.",
        "forgotten_login": ("The saved login was removed. There was no active personal data "
                            "consent to withdraw."),
        "support_heading": "Support details",
        "support_help": ("For Excellent support: the version and the last step only, with no "
                         "server name, user or password."),
        "copy_support": "Copy support details",
        "language": "Language",
    },
    "et": {
        "title": "Excellent Booksi ühendamine",
        "intro": "Ühendage {assistant} oma Excellent Booksiga. Need andmed jäävad sellesse arvutisse.",
        "server": "Serveri aadress",
        "server_hint": "Näiteks a123.excellent.ee:1502",
        "company": "Ettevõtted Booksis",
        "company_number_heading": "Kood",
        "company_name_heading": "Nimi (soovi korral)",
        "company_number": "Ettevõtte kood",
        "company_name": "Ettevõtte nimi (soovi korral)",
        "company_add": "+ Lisa ettevõte",
        "company_remove": "Eemalda ettevõte",
        "company_hint": ("Sisestage ettevõtte kood Booksi ettevõtete loendi veerust Kood, näiteks 1 või MED. "
                         "Kõigi ettevõtete jaoks kasutatakse sama Booksi kasutajat ja parooli. "
                         "Mitme ettevõtte puhul soovitame tungivalt kasutada globaalset kasutajat."),
        "user": "Booksi kasutaja",
        "password": "Parool",
        "password_keep": ("Jätke tühjaks, et salvestatud parool alles jääks. Kui muudate serverit "
                          "või kasutajat, sisestage parool uuesti."),
        "destination": "Ühenduse kontroll logib sisse serverisse:",
        "consent_heading": "Isikuandmed",
        "consent_yes": ("Olen selle teksti läbi lugenud ja nõustun, et minu Excellent Booksi "
                        "isikuandmeid võib saata {ai_company_to} nii, nagu siin on kirjeldatud."),
        "save": "Kontrolli ühendust ja salvesta",
        "dont_know": "Ma ei tea neid andmeid",
        "dont_know_help": ("Kopeerige see palve ja saatke see oma Excellenti konsultandile või "
                           "Booksi administraatorile. Sellelt lehelt ei saadeta midagi."),
        "copy_request": "Kopeeri palve",
        "copied": "Kopeeritud.",
        "request_text": (
            "Tere!\n\nÜhendan Excellent Booksi {request_app} ({request_install}). Palun saatke "
            "mulle need andmed:\n"
            "1. Excellent Booksi serveri aadress koos veebipordiga, näiteks "
            "a123.excellent.ee:1502. Veebipordi määrab Booksi administraator Tehnika moodulis "
            "registris Programmi seadistus, väljal Veebi port.\n"
            "2. Meie ettevõtte kood Booksis (selle kood ettevõtete registris).\n"
            "3. Minu Booksi kasutajanimi ja kinnitus, et minu ligipääsugrupis on lubatud tegevus "
            "Rest API.\n\n"
            "Parooli sisestan ise.\n\nAitäh!"),
        "connected": "Ühendatud. {back_to} ja kirjutage „jätka“.",
        "credentials": "Excellent Books ei aktsepteerinud kasutajat või parooli. Midagi ei salvestatud.",
        "unreachable": ("Excellent Booksi serveriga ei saadud ühendust. Kontrollige serveri "
                        "aadressi ja proovige uuesti. Midagi ei salvestatud."),
        "connector_blocked": ("Excellent Books ei vastanud Teie ühendustaotlusele. "
                              "Kontrollige serveri aadressi. Kui aadress on õige, paluge serveri "
                              "halduril lubada ühendused selle arvuti aadressilt. Midagi ei salvestatud."),
        "company_missing": "Ettevõtet {company} selles Booksi serveris ei ole. Midagi ei salvestatud.",
        "company_access": ("Ettevõttele {company} puudub ligipääs. Kasutage globaalset kasutajat, "
                           "kellel on ligipääs kõigile loetletud ettevõtetele. Midagi ei salvestatud."),
        "company_timeout": "Ettevõtte {company} sisselogimine aegus. Midagi ei salvestatud.",
        "company_timeout_after_sign_in": ("Ettevõtte {company} sisselogimine aegus. "
                                          "Eelmistesse ettevõtetesse õnnestus sisse logida. "
                                          "Midagi ei salvestatud."),
        "not_books": ("Sellel aadressil ei vasta Excellent Booksi server. Kontrollige serveri "
                      "aadressi. Midagi ei salvestatud."),
        "rest_off": ("Sellel Booksi kasutajal ei ole lubatud Rest API-t kasutada. Booksi "
                     "administraator saab selle lubada kasutaja ligipääsugrupis (tegevus Rest "
                     "API). Midagi ei salvestatud."),
        "unavailable": ("Ühendust ei õnnestunud praegu kontrollida. Midagi ei salvestatud. "
                        "Proovige mõne minuti pärast uuesti."),
        "control_unreachable": ("Ühendust ei õnnestunud kontrollida: see arvuti ei saanud "
                                "kinnitust aadressilt knowledge.excellent.ee. Kontrollige "
                                "internetiühendust ja seda, et see arvuti pääseb aadressile "
                                "knowledge.excellent.ee (tulemüür võib seda takistada), ning "
                                "proovige uuesti. Midagi ei salvestatud."),
        "missing": "Täitke serveri aadress, ettevõtte kood, Booksi kasutaja ja parool.",
        "address_invalid": ("Seda serveri aadressi ei saa kasutada. Sisestage see nii: "
                            "a123.excellent.ee:1502."),
        "https_only": ("See ühendus kasutab ainult https-i. Sisestage aadress ilma http:// osata, "
                       "näiteks a123.excellent.ee:1502."),
        "company_invalid": ("Sisestage iga ettevõtte kood üks kord ja tühikuteta, näiteks 1 või MED. "
                            "Ettevõtte nimes ei tohi olla koma ega semikoolonit."),
        "user_invalid": "Booksi kasutaja nimes ei tohi olla koolonit.",
        "password_needed": ("Sisestage parool: server või kasutaja on uus, seega "
                            "salvestatud parooli ei kasutata. Midagi ei saadetud."),
        "password_invalid": "Paroolis ei tohi olla reavahetust.",
        "gdpr_required": "Ühendamiseks märkige isikuandmete ruut. Midagi ei saadetud.",
        "stale": ("Seaded muutusid pärast selle lehe avamist, seega midagi ei salvestatud ega "
                  "saadetud. Leht näitab nüüd salvestatud seadeid: tehke muudatus uuesti."),
        "stale_after_test": ("Seaded muutusid ühenduse kontrollimise ajal, seega midagi ei "
                             "salvestatud. Leht näitab nüüd salvestatud seadeid: tehke muudatus "
                             "uuesti."),
        "consent_failed": ("Isikuandmete nõusolekut ei õnnestunud salvestada, seega midagi ei "
                           "salvestatud. Vajutage uuesti nuppu Kontrolli ühendust ja salvesta."),
        "save_failed": "Seadeid ei õnnestunud salvestada. Midagi ei muudetud. Proovige uuesti.",
        "forget_failed": ("Salvestatud sisselogimist ei õnnestunud eemaldada. Midagi ei muudetud: "
                          "isikuandmete nõusolek kehtib endiselt. Vajutage uuesti nuppu Eemalda "
                          "salvestatud sisselogimine."),
        "forget_consent_failed": ("Salvestatud sisselogimine eemaldati, seega {assistant} ei saa enam "
                                  "Teie Booksi andmeid lugeda, kuid isikuandmete nõusoleku "
                                  "tagasivõtmist ei õnnestunud salvestada. Võtke ühendust "
                                  "Excellenti toega."),
        "consent_kept": ("Seadeid ei õnnestunud salvestada ja äsja antud isikuandmete nõusolekut "
                         "ei õnnestunud tagasi võtta. Kui selles arvutis oli selle ühenduse "
                         "sisselogimine juba salvestatud, on see taas kasutusel. Proovige uuesti "
                         "või kasutage nuppu Eemalda salvestatud sisselogimine."),
        "connected_to": "Ühendatud: server {host}, ettevõte {company}, kasutaja {user}.",
        "connected_to_companies": "Ühendatud: server {host}, ettevõtted {company}, kasutaja {user}.",
        "consent_given": "Isikuandmete nõusolek on antud.",
        "consent_show": "Näita isikuandmete teksti",
        "unreadable": ("Salvestatud seadeid ei õnnestunud praegu lugeda. Laadige leht hetke "
                       "pärast uuesti."),
        "in_progress": ("Salvestamine alles käib. Laadige leht hetke pärast uuesti, et tulemust "
                        "näha."),
        "error": "Päringut ei saanud vastu võtta. Laadige leht uuesti.",
        "more_heading": "Muud seaded",
        "writes": "Luba muudatuste salvestamine",
        # claims.ONE_SWITCH in Estonian.
        "writes_help": ("Üks lüliti hõlmab kõiki muudatusi. Tarnijale tehtav tasumine salvestatakse "
                        "ainult mustandina: tehisintellekt ei saa märkida ruutu „Tellitud“ "
                        "ega saata tasumist panka."),
        "chat": "Kinnita vestluses",
        "chat_help": _claims.CHAT_APPROVAL_ET,
        "restart_note": ("Kui lülitate sisse muudatuste salvestamise või vestluses kinnitamise, "
                         "hakkab see kehtima pärast seda, kui {assistant} ühenduse taaskäivitab: "
                         "{restart}. Kui lülitate need välja, "
                         "kehtib see kohe."),
        "options_save": "Salvesta need valikud",
        "options_saved": ("Salvestatud. Sisse lülitatud valik hakkab kehtima, kui olete "
                          "{app_genitive} uuesti avanud. Välja lülitatud valik on juba väljas."),
        "forget_heading": "Eemalda salvestatud sisselogimine",
        "forget_help": ("Eemaldab sellest arvutist salvestatud serveri, ettevõtte, kasutaja ja "
                        "parooli ning võtab tagasi selle ühenduse isikuandmete nõusoleku."),
        "forget_confirm": "Jah, eemalda salvestatud sisselogimine",
        "forget": "Eemalda salvestatud sisselogimine",
        "forget_needs_confirm": ("Kinnitamiseks märkige ruut ja vajutage nuppu Eemalda "
                                 "salvestatud sisselogimine."),
        "forgotten": "Salvestatud sisselogimine eemaldati ja isikuandmete nõusolek võeti tagasi.",
        "forgotten_login": ("Salvestatud sisselogimine eemaldati. Tagasi võtta ei olnud ühtegi "
                            "kehtivat isikuandmete nõusolekut."),
        "support_heading": "Tugiinfo",
        "support_help": ("Excellenti toe jaoks: ainult versioon ja viimane samm, ilma serveri "
                         "nime, kasutaja ja paroolita."),
        "copy_support": "Kopeeri tugiinfo",
        "language": "Keel",
    },
}

_APP_SETTINGS_KEYS = frozenset({
    "intro", "consent_yes", "request_text", "connected", "forget_consent_failed",
    "restart_note", "options_saved",
})


def settings_texts(language: str, *, app: str | None = None) -> dict[str, str]:
    """Render the app wording and leave connection-specific fields for the page to fill."""
    return {key: _apps.format_text(value, language, app=app) if key in _APP_SETTINGS_KEYS else value
            for key, value in _SETTINGS_TEMPLATES[language].items()}


# The default copy also supplies the app-neutral language and label lookups.
SETTINGS_TEXTS = {language: settings_texts(language, app="codex") for language in _SETTINGS_TEMPLATES}


def language_choice(value) -> str | None:
    if isinstance(value, str):
        value = value.strip().casefold()
        if value in ("et", "et-ee", "estonian", "eesti"):
            return "et"
        code = value.split("-", 1)[0]
        if code in ("no", "nn"):
            return "nb"
        if code in LANGUAGES:
            return code
    return None


def language_or_default(language) -> str:
    """A page language this module has, else English."""
    return language_choice(language) or DEFAULT_LANGUAGE


def language_from_header(accept_language, languages=LANGUAGES) -> str:
    """The page language for a browser's Accept-Language header: the highest-weighted language
    this page has, else English. One rule for the hosted and the local pages."""
    preferred = []
    for item in (accept_language or "").split(","):
        tag, _, quality = item.strip().lower().partition(";q=")
        language = language_choice(tag.split("-", 1)[0])
        if language in languages:
            try:
                weight = float(quality or "1")
            except ValueError:
                continue
            if 0 < weight <= 1:
                preferred.append((weight, language))
    return max(preferred, key=lambda item: item[0])[1] if preferred else DEFAULT_LANGUAGE


def translated(language, key, pair=None):
    """Select only connector-owned text. Never look up a customer's value."""
    if pair is None:
        pair = EXTRA[key]
    if language == "et" and len(pair) > 1:
        return pair[1] or pair[0]
    return TRANSLATIONS.get(language, {}).get(key) or pair[0]


def page_copy(language):
    language = language_or_default(language)
    if language in TEXTS:
        return TEXTS[language]
    return {key: TRANSLATIONS[language].get("page." + key) or text for key, text in TEXTS["en"].items()}


def hosted_copy(language) -> dict:
    language = language_or_default(language)
    return {**page_copy(language),
            **{key: hosted_text(key, language) for key in HOSTED_TEXTS["en"]}}


def signin_copy(language):
    """Only these app-neutral Connect labels also appear on hosted sign-in."""
    return {key: translated(language, "signin." + key, (SETTINGS_TEXTS["en"][key], SETTINGS_TEXTS["et"][key]))
            for key in SIGNIN_KEYS}


def hosted_text(key: str, language=DEFAULT_LANGUAGE) -> str:
    """One hosted string. Without a language it is English: what the AI reads in a tool answer."""
    return translated(language_or_default(language), "hosted." + key,
                      (HOSTED_TEXTS["en"][key], HOSTED_TEXTS["et"][key]))


# Warnings also present in report tool results. Only the workbook copy is translated.
REPORT_NOTES = {
    "note.language_unavailable": (
        'The requested language was not applied. It requires Books 8.5.56.1381 or newer.'),
    "note.subtotal_warning": (
        'This report prints its own subtotal rows; they are in this sum. Read the printed total row, or '
        'filter to the rows with an account number.'),
    "note.title_only": (
        "This looks like the report's own title block rather than data: a narrow result with very few "
        'rows is what an unfilled report prints.'),
    "note.join": (
        'restricted to the {count} {register} records where {field} = {value}; {kept} of {total} rows '
        'matched.'),
    "note.join_limit": (
        ' The lookup hit its {limit}-record ceiling, so the filter may be incomplete — narrow it before '
        'trusting the total.'),
}


EXTRA = {**{key: (text, text) for key, text in REPORT_NOTES.items()},
    "note.balances": (
        'Balances at {date}, in the base currency, confirmed transactions only.',
        'Saldod seisuga {date}, baasvaluutas, ainult kinnitatud kanded.'),
    "note.unknown": (
        'No balance was available for {names}. The total leaves them out.',
        'Saldot ei saadud kontodelt {names}. Kogusummas neid ei ole.'),
    "note.confirmed_invoices": (
        'The totals include confirmed invoices, cash notes and credit notes.',
        'Arvesse läksid kinnitatud arved, sularahaarved ja kreeditarved.'),
    "note.invoices": (
        'The totals include invoices, cash notes and credit notes.',
        'Arvesse läksid arved, sularahaarved ja kreeditarved.'),
    "note.payments": ('Only confirmed payments were counted.', 'Arvesse läksid ainult kinnitatud tasumised.'),
    "note.confirmed": ('Only confirmed records were counted.', 'Arvesse läksid ainult kinnitatud kirjed.'),
    "note.credit": ('Credit notes are subtracted.', 'Kreeditarvete summad on maha arvatud.'),
    "note.none": ('No records were excluded by the counting rule.', 'Ühtegi kirjet ei jäänud välja.'),
    "note.base": ('All amounts are in the base currency.', 'Kõik summad on baasvaluutas.'),
    "note.defaults": ('Default filters not applied', 'Rakendamata vaikefiltrid'),
    "note.details": (
        'The file omits {details} detail lines about contacts and activities.',
        'Failist jäi välja {details} rida kontaktide ja tegevuste andmetega.'),
    "note.ledger": (
        'Payments and credit notes have their own rows. When payments are listed under an invoice, '
        'the balance is a running one: do not add up the balance (the last amount column).',
        'Laekumistel, tasumistel ja kreeditarvetel on oma read. Kui arve all on näha ka maksed, on '
        'saldo jooksev: ärge liitke kokku saldot (viimane summaveerg).'),
    "note.subtotals": (
        'Subtotals and the grand total cover the whole printed report.',
        'Vahesummad ja lõppsumma käivad kogu trükitud aruande kohta.'),
    "preview.line": ('Line ', 'Rida '),
    "preview.saved": ('Saved', 'Salvestatud'),
    "preview.already_attached": ('Already there', 'Juba olemas'),
    "preview.unverified": ('Not confirmed', 'Kinnitamata'),
    "preview.not_attempted": ('Not sent', 'Saatmata'),
    "preview.attachments": ('Attachments', 'Manused'),
    "link.build": (
        "Attaching files here requires Excellent Books 8.5.56.1368 or newer. Offer the same plan without files.",
        "Siin saab faile lisada alates Excellent Booksi versioonist 8.5.56.1368. Pakkuge sama plaani ilma failideta."),
    "link.existing": (
        "Books cannot keep files on a new goods receipt or journal entry in this plan. Save it first. Then attach files to the existing record.",
        "Selles plaanis ei saa uuele laosissetulekule ega kandele faile lisada. Salvestage kõigepealt kirje. Seejärel lisage failid."),
    "link.claim_saved": (
        "The expense claim exists. Do not create it again. To add a missing file, make a new plan for this claim.",
        "Kulutus on olemas. Ärge looge seda uuesti. Puuduva faili lisamiseks koostage sellele kulutusele uus plaan."),
    "link.right": (
        "To attach files, you need full access to the {register} register.",
        "Failide lisamiseks vajate registris {register} kõiki õigusi."),
    "link.closed": (
        "Attach files to the target record with attach. You cannot change Attach2Vc directly.",
        "Lisage failid kirjele parameetriga attach. Registrit Attach2Vc ei saa otse muuta."),
    "purchase_item.change": (
        "You cannot change purchase items through this connector, so change them in Excellent Books.",
        "Muutke ostuartikleid Excellent Booksis, sest selle ühenduse kaudu ei saa neid muuta."),
    "approval.change_first": ("This register has an approval rule. Save the change first. Then confirm the document.",
                       "Selle registri kohta kehtib kooskõlastusreegel. Salvestage esmalt muudatus. Seejärel kinnitage dokument."),
    "approval.held": ("Record {index} of {total}: {kind} {number}: {reason}",
                       "Kirje {index}/{total}: {kind} {number}: {reason}"),
    "approval.incomplete": ("The list of approvers is incomplete.",
                       "Kooskõlastajate nimekiri pole täielik."),
    "approval.task": ("This is an approval task. To decide, name the document: you approve or reject it on the approval page.",
                       "See on kooskõlastusülesanne. Otsustamiseks nimetage dokument. Kinnituslehel saate selle kooskõlastada või tagasi lükata."),
    "approval.confirmed_books": ("Confirmed in Books",
                       "Kinnitatud Booksis"),
    "approval.send_books": ("Send it for approval in Excellent Books.",
                       "Saatke see kooskõlastamiseks Excellent Booksis."),
    "approval.pending_decision": ("Approve or reject the document on the approval page.",
                       "Kooskõlastage dokument kinnituslehel või lükake see seal tagasi."),
    "approval.send_only": ("Give the document type and number only. Choose approvers only from the list Books returned for this document.",
                       "Märkige ainult dokumendi liik ja number. Valige kooskõlastajad ainult nimekirjast, mille Books selle dokumendi kohta andis."),
    "approval.not_required": ("This document needs no approval.",
                       "See dokument ei vaja kooskõlastust."),
    "approval.approved": ("This document is already approved.",
                       "See dokument on juba kooskõlastatud."),
    "approval.send_preview": ("Approving this plan sends the document for approval to the approvers.",
                       "Kui kinnitate selle plaani, saadetakse dokument kooskõlastajatele."),
    "approval.not_yours": ("This document does not wait for your approval.",
                       "See dokument ei oota teie kooskõlastust."),
    "approval.waits_for": ("It waits for: {people}.",
                       "Dokument ootab järgmiste isikute kooskõlastust: {people}."),
    "approval.you_approved": ("You approved {document}.",
                       "Kooskõlastasite dokumendi „{document}“."),
    "approval.you_rejected": ("You rejected {document}.",
                       "Lükkasite dokumendi „{document}“ tagasi."),
    "approval.still_waits": ("It still waits for: {people}.",
                       "Dokument ootab veel järgmiste isikute kooskõlastust: {people}."),
    "approval.confirmed": ("It is confirmed.",
                       "Dokument on kinnitatud."),
    "approval.unconfirmed": ("It is not confirmed.",
                       "Dokument on kinnitamata."),
    "approval.send_to": ("Approving this plan sends the document for approval to {people}.",
                       "Kui kinnitate selle plaani, saadetakse dokument kooskõlastamiseks järgmistele isikutele: {people}."),
    "approval.choose": ("Nothing was sent. Choose approvers and make a new plan.",
                       "Dokumenti ei saadetud. Valige kooskõlastajad ja koostage uus plaan."),
    "approval.check_send": ("Could not verify the document for sending. Check it in Excellent Books.",
                       "Dokumenti ei saanud enne saatmist kontrollida. Kontrollige seda Excellent Booksis."),
    "approval.decision_title": ("Approve or reject this document",
                       "Kooskõlastage dokument või lükake see tagasi"),
    "approval.decide_as": ("You decide as",
                       "Teete otsuse kasutajana"),
    "approval.decide": ("Review the document and approve or reject it on this page.",
                       "Vaadake dokument üle ja kooskõlastage see või lükake see siin tagasi."),
    "approval.approve": ("Approve",
                       "Kooskõlasta"),
    "approval.reject": ("Reject",
                       "Lükka tagasi"),
    "invoice.only_contact": (
        "Only the contact person can change here. Leave out {fields}.",
        "Siin saate muuta ainult kontaktisikut. Jätke välja {fields}."),
    "invoice.sign_in": (
        "I could not verify your Books user code from this sign-in. Sign in again and plan the change again.",
        "Sisselogimisel ei õnnestunud teie Booksi kasutajakoodi kontrollida. Logige uuesti sisse ja koostage uus eelvaade."),
    "invoice.build": ("This requires Books 8.5.56.1381 or newer.",
                      "Selleks vajate Booksi versiooni 8.5.56.1381 või uuemat."),
    "invoice.right": (
        "Ask your administrator to grant full access to “Excellent Portal - show Invoices” in System, Settings, Access Groups. "
        "If that right is unset, Books checks for full access to “Excellent Portal - show Sales module”.",
        "Paluge administraatoril anda teile mooduli Üldine seadistuses „Kasutajagrupid“ täielik õigus „Excellent Portal - näita arveid“. "
        "Kui see õigus on määramata, kontrollib Books täielikku õigust „Excellent Portal - näita müügimoodulit“."),
    "approval.close": ("Close without deciding",
                       "Sulge otsustamata"),
    "approval.no_decision": ("I could not verify an open approval task for you on this document. Check it in Excellent Books.",
                       "Ma ei saanud kontrollida, kas see dokument ootab teie kooskõlastust. Kontrollige seda Excellent Booksis."),
    "approval.people": ("Other approvers",
                       "Teised kooskõlastajad"),
    "approval.auto_send": ("In this company Books approves the document at once if the sender may approve it.",
                           "Selles ettevõttes kooskõlastab Books dokumendi kohe, kui saatjal on õigus seda kooskõlastada."),
    "approval.send_button": ("Send for approval",
                             "Saada kooskõlastamiseks"),
    "approval.sent_approved": ("Sent for approval. Books approved it at once.",
                               "Dokument saadeti kooskõlastamiseks. Books kooskõlastas selle kohe."),
    "approval.rule_changed": ("The approval rule changed or could not be verified. Plan again.",
                              "Kooskõlastusreegel muutus või seda ei saanud kontrollida. Koostage uus plaan."),
    "approval.edit_approved": ("This document is already approved. The approval can stay although you change it.",
                               "See dokument on juba kooskõlastatud. Kooskõlastus võib jääda kehtima, kuigi te dokumenti muudate."),
    "approval.automatic": ("Approval can also confirm the document and create a ledger entry.",
                       "Kooskõlastamisel võib Books dokumendi ka kinnitada ja koostada finantskande."),
    "approval.selected": ("Decision selected. Return to the chat to finish saving it.",
                       "Otsus on valitud. Salvestamise lõpetamiseks naaske vestlusse."),
    "approval.unknown": ("Approval was not checked. Check it in Excellent Books before continuing.",
                       "Kooskõlastus jäi kontrollimata. Enne jätkamist kontrollige seda Excellent Booksis."),
    "approval.rule": ("An approval rule applies to this register. Check approval in Excellent Books before confirming.",
                       "Selle registri kohta kehtib kooskõlastusreegel. Enne kinnitamist kontrollige kooskõlastust Excellent Booksis."),
    "approval.save_first": ("This register has an approval rule. Save the document without confirming it first. Then send it for approval.",
                       "Selle registri kohta kehtib kooskõlastusreegel. Salvestage dokument esmalt kinnitamata. Seejärel saatke see kooskõlastamiseks."),
    "approval.not_sent": ("This document has not been sent for approval.",
                       "Dokumenti pole kooskõlastamiseks saadetud."),
    "approval.waiting": ("This document is waiting for approval.",
                       "Dokument ootab kooskõlastust."),
    "approval.rejected": ("The approver rejected this document.",
                       "Kooskõlastaja lükkas dokumendi tagasi."),
    "approval.send": ("Send the document for approval.",
                       "Saatke dokument kooskõlastamiseks."),
    "claim.lines": ("Lines", "Read"),
    "claim.and": ("and", "ja"),
    "claim.pair": ("account {account} and VAT code", "konto {account} ja käibemaksukood"),
    "claim.pair_given": ("Account and VAT code given in the chat{names}.", "Konto ja käibemaksukood on märgitud vestluses{names}."),
    "claim.way_list": ("Way list", "Sõiduleht"),
    "claim.by_amount": ("VAT code {value} chosen by the VAT amount on the receipt.", "Käibemaksukood {value} on valitud tšeki käibemaksusumma järgi."),
    "claim.unchecked": ("Line {line}. The VAT amount was not checked.", "Rida {line}. Käibemaksusumma jäi kontrollimata."),
    "claim.settings_unread": ("Line {line}. VAT settings were not read.", "Rida {line}. Käibemaksuseadistusi ei saanud lugeda."),
    "claim.today": ("The claim date defaults to today ({day}).", "Kulutuse kuupäevaks sai tänane kuupäev ({day})."),
    "claim.signed_in": (
        "{field} {value} (signed in).",
        "{field} {value} (sisse logitud)."),
    "claim.colleague": (
        "{field} {value} (for a colleague, given in the chat).",
        "{field} {value} (kolleegi eest, märgitud vestluses)."),
    "claim.given": (
        "{field} {value} (given in the chat).",
        "{field} {value} (märgitud vestluses)."),
    "claim.found": (
        "{field} {value} as on claim {claim}.",
        "{field} {value} nagu kulutusel {claim}."),
    "claim.earlier": (
        "{field} {value} as on claim {claim} (and {earlier} earlier).",
        "{field} {value} nagu kulutusel {claim} ja veel {earlier} varasemal kulutusel."),
    "claim.books_vat": (
        "No VAT amount was given. Excellent Books calculates it.",
        "Käibemaksusummat ei antud. Excellent Books arvutab selle."),
    "claim.no_date": (
        "Line {line} has no receipt date. The claim date {day} applies for VAT.",
        "Real {line} puudub tšeki kuupäev. Käibemaksu puhul kehtib kulutuse kuupäev {day}."),
    "claim.mismatch": (
        "Line {line}. The VAT amount on the receipt does not match the given VAT code.",
        "Rida {line}. Tšeki käibemaksusumma ei vasta antud käibemaksukoodile."),
    "claim.currency": (
        "Use one claim per currency. Set CurncyCode on the claim. Nothing was planned.",
        "Koostage iga valuuta kohta eraldi kulutus. Märkige CurncyCode kulutuse päisesse. Plaani ei koostatud."),
    "claim.unread": (
        "Line {line}. Claim history was not read.",
        "Rida {line}. Varasemaid kulutusi ei saanud lugeda."),
    "claim.empty": (
        "Line {line}. No history matches this receipt.",
        "Rida {line}. Varasematel kulutustel pole sellele tšekile vastavat rida."),
    "claim.mixed": (
        "Line {line}. Earlier claims used different accounts.",
        "Rida {line}. Varasematel kulutustel on eri kontod."),
    "claim.no_vat": (
        "Line {line}. No earlier VAT code matches this account.",
        "Rida {line}. Selle konto kohta ei leitud varasemat käibemaksukoodi."),
    "claim.mixed_vat": (
        "Line {line}. Earlier claims used different VAT codes for this account.",
        "Rida {line}. Sellel kontol on varem kasutatud eri käibemaksukoode."),
    "claim.invalid_vat": (
        "Line {line}. The earlier VAT code is not valid on this date.",
        "Rida {line}. Varasem käibemaksukood ei kehti sellel kuupäeval."),
    "claim.amount": (
        "Line {line}. The earlier VAT code does not match the receipt's VAT amount.",
        "Rida {line}. Varasem käibemaksukood ei vasta tšeki käibemaksusummale."),
    "claim.ask": (
        "Ask the person for the missing values before planning again. Do not guess.",
        "Küsige puuduvad andmed inimeselt ja koostage seejärel uus plaan. Ärge oletage."),
    "preview.more": (' and {more} more', ' ja veel {more}'),
    "preview.choose": ('Choose the file on the approval page', 'Valige fail kinnituslehel'),
    "column.code": ('Code', 'Kood'),
    "column.name": ('Name', 'Nimi'),
    "column.other": ('Other', 'Muu'),
    "note.language": (
        'Headings may be in English if this language is not installed on the Books server.',
        'Veerupealkirjad võivad olla inglise keeles, kui seda keelt Books serveris ei ole.'),
    "preview.blank": ('(blank)', '(tühi)'),
    "preview.yes": ('Yes', 'Jah'),
    "preview.no": ('No', 'Ei'),
    "preview.approved": ('approved', 'kinnitatud'),
    "preview.draft": ('draft', 'mustand'),
    "preview.total": ('total', 'kokku'),
    "file.title": ('Download file', 'Faili allalaadimine'),
    "file.download": ('Download', 'Laadi alla'),
    "file.unavailable": ('File unavailable.', 'Fail pole saadaval.'),
    "outcome.quotation": (
        'Excellent Books refused this change (error 1142), because it reads the present valid-until date '
        'of the quotation in a form that changes from day to day. Books normally saves nothing in this '
        'case, but the connector could not confirm it: check in Excellent Books before trying again. '
        'The change is made in Excellent Books itself.',
        QUOTATION_UPDATE_REFUSED_ET),
    "file.no_date": (
        'Records without this date are not in the file: {fields}.',
        'Failis ei ole kirjeid, millel see kuupäev puudub: {fields}.'),
    "file.period": (
        'Excellent Books did not confirm the period or range it used.',
        'Excellent Books ei kinnitanud, millist vahemikku ta kasutas.'),
    "file.secret": (
        'Passwords, keys and payment card data are left out.',
        'Paroolid, võtmed ja maksekaardi andmed on välja jäetud.'),
    "file.empty": ('Not filled in on any record: {fields}.', 'Ühelgi kirjel ei ole täidetud: {fields}.'),
    "file.notes_preview": ("Notes show the first 500 characters. Read one record for the full text.",
                           "Näed märkmete esimest 500 märki. Kogu teksti lugemiseks küsi üht kirjet."),
    "file.missing": (
        '{register} has no field {names} here, so that column is missing from this answer. Do not '
        'read it as empty.',
        'Registris {register} ei ole välja {names}, seega seda veergu siin ei ole. See ei tähenda, et'
        ' väärtus on tühi.'),
    "file.missing_many": (
        '{register} has no fields {names} here, so those columns are missing from this answer. Do not'
        ' read them as empty.',
        'Registris {register} ei ole välju {names}, seega neid veerge siin ei ole. See ei tähenda, et'
        ' väärtused on tühjad.'),
    "file.amounts": (
        '{inclusive} documents have prices that include VAT: their VAT was taken off Sum1 in the '
        'total.',
        '{inclusive} dokumendil on hinnad käibemaksuga: summas on Sum1 ilma käibemaksuta.'),
    "file.rows": (
        'In the rows shown, Sum1 includes VAT on documents with VAT-inclusive prices.',
        'Ridadel sisaldab Sum1 käibemaksu, kui dokumendi hinnad on käibemaksuga.'),
    "file.vat_one": (
        'Amounts include VAT for {inclusive} order with InclVAT 1. Other amounts are without VAT.',
        'Summad sisaldavad käibemaksu tellimustel, mille hinnad on käibemaksuga (neid on '
        '{inclusive}). Muud summad on käibemaksuta.'),
    "file.vat_many": (
        'Amounts include VAT for {inclusive} orders with InclVAT 1. Other amounts are without VAT.',
        'Summad sisaldavad käibemaksu tellimustel, mille hinnad on käibemaksuga (neid on '
        '{inclusive}). Muud summad on käibemaksuta.'),
    "file.vat_none": ('Amounts are without VAT.', 'Summad on käibemaksuta.'),
    "note.unconfirmed.one": ('Excluded {n} unconfirmed record.', 'Välja jäi {n} kinnitamata kirje.'),
    "note.invalidated.one": ('Excluded {n} invalidated record.', 'Välja jäi {n} tühistatud kirje.'),
    "note.of another kind.one": ('Excluded {n} record of another kind.', 'Välja jäi {n} muud liiki kirje.'),
    "note.currency.one": (
        '{other} of {total} {noun} is in another currency. Totals are in the base currency.',
        '{noun} on kokku {total}, neist {other} muus valuutas. Koondsummad on baasvaluutas.'),
    "note.unconfirmed.many": ('Excluded {n} unconfirmed records.', 'Välja jäi {n} kinnitamata kirjet.'),
    "note.invalidated.many": ('Excluded {n} invalidated records.', 'Välja jäi {n} tühistatud kirjet.'),
    "note.of another kind.many": ('Excluded {n} records of another kind.', 'Välja jäi {n} muud liiki kirjet.'),
    "note.currency.many": (
        '{other} of {total} {noun} are in another currency. Totals are in the base currency.',
        '{noun} on kokku {total}, neist {other} muus valuutas. Koondsummad on baasvaluutas.'),
    "preview.item_length": (
        "{key} ({field}) is {length} characters; an item's {field} in Excellent Books holds {limit}",
        '{field}: {length} märki (lubatud kuni {limit})'),
    "preview.vat": ('VAT number', 'käibemaksukohustuslase number'),
    "preview.registration": ('registration number', 'registrikood'),
    "file.credit": (
        ' {negative} of them are negative (credit), not a debt.',
        ' Neist {negative} on miinusega (ettemaks või kreeditarve), mitte võlg.'),
    "file.due_single": (
        'The 1 invoice here has no due date.{credit} They are in the file.',
        '{count} arvel {total}-st puudub tähtaeg.{credit} Need arved on failis.'),
    "file.due_all": (
        'All {count} invoices here have no due date.{credit} They are in the file.',
        '{count} arvel {total}-st puudub tähtaeg.{credit} Need arved on failis.'),
    "file.due_some_one": (
        '{count} of the {total} invoices here has no due date.{credit} They are in the file.',
        '{count} arvel {total}-st puudub tähtaeg.{credit} Need arved on failis.'),
    "file.due_some_many": (
        '{count} of the {total} invoices here have no due date.{credit} They are in the file.',
        '{count} arvel {total}-st puudub tähtaeg.{credit} Need arved on failis.'),
    "file.lines_invoice_one": (
        'find_records does not read the invoice line field {fields}. Line fields it reads on '
        '{register}: {available}. For sales and gross profit by item, use find_report.',
        'Registri {register} reaväljad {fields} ei ole selles failis. Ridade vaatamiseks ava aruanne '
        'või dokument.'),
    "file.lines_invoice_many": (
        'find_records does not read the invoice line fields {fields}. Line fields it reads on '
        '{register}: {available}. For sales and gross profit by item, use find_report.',
        'Registri {register} reaväljad {fields} ei ole selles failis. Ridade vaatamiseks ava aruanne '
        'või dokument.'),
    "file.lines_other_one": (
        'find_records does not read the line field {fields}. Line fields it reads on {register}: '
        '{available}. For the lines, run a report (find_report) or open one document with '
        'show_documents.',
        'Registri {register} reaväljad {fields} ei ole selles failis. Ridade vaatamiseks ava aruanne '
        'või dokument.'),
    "file.lines_other_many": (
        'find_records does not read the line fields {fields}. Line fields it reads on {register}: '
        '{available}. For the lines, run a report (find_report) or open one document with '
        'show_documents.',
        'Registri {register} reaväljad {fields} ei ole selles failis. Ridade vaatamiseks ava aruanne '
        'või dokument.'),
    "file.lines_header_one": (
        '{fields} is a line field of {register}. find_records reads only the header of {register}, so'
        ' these columns are not in this answer. For the lines, run a report (find_report) or open one'
        ' document with show_documents.',
        'Registri {register} reaväljad {fields} ei ole selles failis. Ridade vaatamiseks ava aruanne '
        'või dokument.'),
    "file.lines_header_many": (
        '{fields} are line fields of {register}. find_records reads only the header of {register}, so'
        ' these columns are not in this answer. For the lines, run a report (find_report) or open one'
        ' document with show_documents.',
        'Registri {register} reaväljad {fields} ei ole selles failis. Ridade vaatamiseks ava aruanne '
        'või dokument.'),
}
