"""App- und Spielekatalog – eine Datenquelle für DE und EN, für Startseite und Katalogseite.
python3 tools/catalog.py schreibt den Streifen „Jetzt verfügbar“ in index.html (zwischen den katalog-Markern)
und baut die Katalogseite apps/index.html; tools/build_en.py baut daraus en/index.html und en/apps/index.html.
Store-Links nur eintragen, wenn die Store-Seite live ist (alle Stores zuletzt geprüft 23.12.2026, siehe docs/LIVE_STATUS.md)."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://minh.systems/MinhNguyenStudios/"
S = "https://minh.systems/"
APPLE = "https://apps.apple.com/app/id"
MS = "https://apps.microsoft.com/detail/"
PLAY = "https://play.google.com/store/apps/details?id="
GUM = "https://michelpicker.gumroad.com/l/"

CATS = [
 ("spiele", "Spiele", "Games"),
 ("ordnung", "Ordnung &amp; Dateien", "Organising &amp; files"),
 ("finanzen", "Finanzen &amp; Belege", "Money &amp; receipts"),
 ("lernen", "Lernen &amp; Alltag", "Learning &amp; everyday"),
 ("kinder", "Für Kinder", "For kids"),
]
NOTE = {"finanzen": ("Zum Erfassen und Ordnen – keine Finanz- oder Steuerberatung.",
                     "For recording and organising – no financial or tax advice.")}

# id, Name, Kategorie, Plattformen, verfügbar?, Website, Stores [(Art, URL)], DE, EN
APPS = [
 ("kontor", "Kontor", "spiele", ["Windows"], True, S+"Kontor/", [("ms", MS+"9NHXXNR55XT6")],
  "Hamburg 1600: Handelskontor führen und die Versicherung erfinden.", "Hamburg, 1600: run a trading house and invent insurance."),
 ("tilebastion", "TileBastion", "spiele", ["Windows"], True, S+"tilebastion/", [("ms", MS+"9P6Z8G17C1JF")],
  "Tower-Defense-Roguelite: Messinggänge legen und mitten in der Welle die Weiche schalten.", "Tower-defense roguelite: lay brass passages and throw a switch mid-wave."),
 ("shelterfall", "Brinkhold", "spiele", ["iPhone", "Android"], True, "https://shelterfall.minh.systems/", [("apple", APPLE+"6759238842"), ("play", PLAY+"com.minhstudios.shelterfall")],
  "Endzeit-Strategie mit Ereignissen und wachsendem Überlebensdruck (früher Shelter Fall).", "Post-apocalyptic strategy with events and rising survival pressure (formerly Shelter Fall)."),
 ("nomad", "Nomad Kitchen Tycoon", "spiele", ["iPhone", "Android"], True, S+"NomadKitchenTycoon/", [("apple", APPLE+"6759504817"), ("play", PLAY+"com.minhstudios.nomadkitchen")],
  "Foodtruck-Management in zwei Städten.", "Food truck management across two cities."),
 ("signallost", "Signal Lost", "spiele", ["iPhone"], False, S+"SignalLost/", [],
  "Funkstationen bauen und die Verbindung durch die Wildnis wiederherstellen.", "Build relay stations and restore communication across the wilderness."),
 ("cogwisp", "Cogwisp", "spiele", ["Windows", "Android"], True, S+"Cogwisp/", [("ms", MS+"9NSRPBK9PL5N"), ("play", PLAY+"com.minhstudios.cogwisp")],
  "Entspannte Zahnrad-Rätsel ohne Werbung.", "Relaxing gear puzzles without ads."),
 ("littlekeepings", "Little Keepings", "spiele", ["Windows", "Android"], True, S+"LittleKeepings/", [("ms", MS+"9N1WQT29BF8W"), ("play", PLAY+"de.minhstudios.littlekeepings")],
  "Ruhiges Sortierrätsel ohne Zeitdruck.", "A calm sorting puzzle with no timer."),
 ("parlorgrid", "ParlorGrid", "spiele", ["Windows"], False, S+"ParlorGrid/", [],
  "Krimi-Logikrätsel in einem Hotel von 1927: 120 Fälle, die du ohne Raten lösen kannst.", "Detective logic puzzles in a 1927 hotel: 120 cases you can solve without guessing."),
 ("mycelia", "Mycelia", "spiele", ["iPhone"], False, S+"Mycelia/", [],
  "Ein Pilzgeflecht unter dem Waldboden wachsen lassen und Bäume mit Nährstoffen versorgen.", "Grow a fungal network beneath the forest floor and supply trees with nutrients."),
 ("folvane", "Folvane", "ordnung", ["Windows"], True, S+"Folvane/", [("ms", MS+"9NSDC58HLFRR"), ("buy", GUM+"folvane?wanted=true", ("Direkt kaufen · 9,99 €", "Buy direct · €9.99"))],
  "Ordner vergleichen, synchronisieren und Backups prüfen – mit Vorschau und Rückgängig.", "Compare and sync folders and check backups – with preview and undo."),
 ("pathrova", "Pathrova", "ordnung", ["Windows"], True, S+"Pathrova/", [("ms", MS+"9NJN21Z01WPM")],
  "Findet zu lange Pfade und ungültige Namen, bevor du nach OneDrive oder SharePoint synchronisierst.", "Finds overly long paths and invalid names before you sync to OneDrive or SharePoint."),
 ("docloft", "Docloft", "ordnung", ["Windows"], True, S+"Docloft/", [("ms", MS+"9NRVKF4456H6")],
  "Verträge, Rechnungen und Schreiben an einem Ort – mit Texterkennung und Fristen, offline.", "Contracts, invoices and letters in one place – with text recognition and deadlines, offline."),
 ("plainprint", "Plainprint", "ordnung", ["Windows"], True, S+"Plainprint/", [("ms", MS+"9PL3RT8GS1NX")],
  "Fotos und PDFs direkt an den WLAN-Drucker – ohne Treiber, ohne Hersteller-App, mit Tintenstand und Scannen.", "Photos and PDFs straight to your Wi-Fi printer – no drivers, no manufacturer app, with ink levels and scanning."),
 ("fotokehr", "SafeSort Photos", "ordnung", ["Windows"], True, S+"SafeSort-Photos/", [("ms", MS+"9P6WTFZ3XF96")],
  "Fotos und Videos lokal nach Datum sortieren – Originale bleiben unverändert.", "Sort photos and videos by date, locally – originals stay untouched."),
 ("plauderbuch", "Chatbound", "ordnung", ["Windows"], True, S+"Chatbound/", [("ms", MS+"9PJV28CQJV8K")],
  "Exportierte Chats durchsuchen, zusammenführen und als Buch-PDF setzen – lokal, ohne Konto.", "Search and merge exported chats and set them as a book PDF – local, no account."),
 ("scrivlens", "Scrivlens", "ordnung", ["Windows"], "bald", S+"Scrivlens/", [],  # nach Freigabe durch den Nutzer: True und [("ms", MS+"9MVDTXHP98R1")]
  "Scrivener-Projekte unter Windows lesen, durchsuchen und nach DOCX, PDF, Markdown oder HTML exportieren – nur lesend, lokal.", "Read and search Scrivener projects on Windows and export them to DOCX, PDF, Markdown or HTML – read-only, local."),
 ("cratemend", "CrateMend", "ordnung", ["Windows"], False, S+"CrateMend/", [],
  "Prüft deine Serato-DJ-Bibliothek und sucht fehlende Musikdateien. Bestehende Serato-Dateien bleiben unverändert.", "Checks your Serato DJ library and looks for missing music files. Existing Serato files stay untouched."),
 ("groovecast", "Groovecast", "ordnung", ["Windows"], False, S+"Groovecast/", [],
  "Platten und Kassetten aufnehmen, in Titel trennen und als FLAC, MP3 oder WAV speichern.", "Record vinyl and cassettes, split them into tracks and save as FLAC, MP3 or WAV."),
 ("appsweep", "AppSweep", "ordnung", ["Mac"], "off", S+"AppSweep/", [("off", None)],
  "Findet Updates für deine Mac-Apps und öffnet die offiziellen Update-Links.", "Finds updates for your Mac apps and opens the official update links."),
 ("diskloom", "DiskLoom", "ordnung", ["Mac"], True, S+"DiskLoom/", [("buy", GUM+"diskloom?wanted=true", ("Direkt kaufen", "Buy direct"))],
  "Laufwerksgesundheit, Langzeittrends und Time-Machine-Bereitschaft am Mac.", "Drive health, long-term trends and Time Machine readiness on the Mac."),
 ("shotsift", "ShotSift", "ordnung", ["iPhone", "Android"], True, S+"ShotSift/", [("apple", APPLE+"6758222349"), ("play", PLAY+"com.michelpicker.shotsift")],
  "Fotos aufräumen – Duplikate, Screenshots und Serien, alles auf dem Gerät.", "Tidy your photos – duplicates, screenshots and bursts, all on-device."),
 ("erechnung", "E-Rechnung Viewer", "finanzen", ["Windows"], False, S+"erechnung/", [],
  "XRechnung und ZUGFeRD lesbar anzeigen und nach den offiziellen Regeln prüfen, offline.", "View XRechnung and ZUGFeRD invoices and validate them against the official rules, offline."),
 ("scrivolo", "Scrivolo", "lernen", ["Windows"], True, S+"Scrivolo/", [("ms", MS+"9NV63LMD4RRV")],
  "Audio und Video offline in Text umwandeln – ohne Cloud, ohne Konto, ohne Abo.", "Turn audio and video into text offline – no cloud, no account, no subscription."),
 ("monatsklar", "Monatsklar", "finanzen", ["Windows"], True, S+"Monatsklar/", [("ms", MS+"9N6JM2J3LC27")],
  "Haushaltsbuch für Windows – offline und ohne Abo.", "Household budget book for Windows – offline, no subscription."),
 ("belegora", "Belegora", "finanzen", ["Windows"], True, S+"belegora/", [("ms", MS+"9NB7QSNC6MJQ")],
  "Belege, Geräte und Garantiefristen an einem Ort, offline.", "Receipts, devices and warranty dates in one place, offline."),
 ("bankrowcheck", "BankRowCheck", "finanzen", ["Windows"], True, S+"BankRowCheck/", [("ms", MS+"9NBHCBZ02NRZ")],
  "Liest PDF-Kontoauszüge lokal aus, prüft jede Buchung gegen den laufenden Saldo und exportiert sie als Tabelle.", "Reads PDF bank statements locally, checks every transaction against the running balance and exports it as a spreadsheet."),
 ("tastenflink", "Tenfingo", "lernen", ["Windows"], True, S+"Tenfingo/", [("ms", MS+"9MZKDKG0ZNL6")],
  "Zehnfingerschreiben lernen – Schritt für Schritt, ohne Konto.", "Learn to touch-type – step by step, no account."),
 ("speakanchor", "SpeakAnchor", "lernen", ["Windows"], True, S+"SpeakAnchor/", [("ms", MS+"9PF13FM93XSJ")],
  "Teleprompter mit Redner-Timer, beim Teilen in Teams, Zoom und OBS nicht zu sehen.", "Teleprompter with speaker timer, not visible when sharing in Teams, Zoom or OBS."),
 ("tasknook", "Tasknook", "lernen", ["Windows"], True, S+"Tasknook/", [("ms", MS+"9ND7XPC6CC7Q")],
  "Aufgabenliste mit Listen, Mein Tag, Schritten und Wiederholungen – offline, ohne Konto.", "To-do list with lists, My Day, steps and repeats – offline, no account."),
 ("vietnamese", "Chào nhà", "lernen", ["Browser"], True, S+"VietnameseTrainer/", [],
  "Freundlicher Browser-Trainer für vietnamesischen Alltag.", "A friendly browser trainer for everyday Vietnamese."),
 ("ridgefocus", "RidgeFocus", "lernen", ["iPhone"], True, S+"RidgeFocus/", [("apple", APPLE+"6758014649")],
  "Fokus-Timer mit festen Arbeits- und Pausenzeiten.", "A focus timer with set work and break times."),
 ("focusledger", "Focusledger", "lernen", ["Mac"], True, S+"Focusledger-Pro/", [("buy", GUM+"focusledger?wanted=true", ("Direkt kaufen", "Buy direct"))],
  "Privater Fokus-Timer mit Zielen, Journal und Notizen für den Mac.", "A private focus timer with goals, journal and notes for the Mac."),
 ("rootling", "Rootling", "lernen", ["iPhone"], True, S+"Rootling/", [("apple", APPLE+"6758851487")],
  "Stecklinge bewurzeln – mit Prognosen und Pflanzentagebuch.", "Root cuttings – with forecasts and a plant journal."),
 ("mushbloom", "MushBloom", "lernen", ["iPhone"], True, "https://mushbloom.minh.systems/", [("apple", APPLE+"6758917023")],
  "Begleiter für die Pilzzucht zu Hause – kostenlos, Premium optional als Abo oder Einmalkauf.", "A companion for growing mushrooms at home – free, with optional Premium as a subscription or one-time purchase."),
 ("horsehold", "Horsehold", "lernen", ["iPhone"], True, S+"Stable/", [("apple", APPLE+"6826688753")],
  "Stallbuch fürs Pferd: Pflege, Termine und Dokumente.", "A stable book for your horse: care, appointments and documents."),
 ("hutchbook", "Hutchbook", "lernen", ["Windows"], False, S+"Hutchbook/", [],
  "Zuchtbuch für Kaninchen: Tiere, Würfe und Stammbäume auf dem eigenen PC.", "Herd book for rabbit breeders: animals, litters and pedigrees on your own PC."),
 ("stampleaf", "Stampleaf", "lernen", ["Windows"], False, S+"Stampleaf/", [],
  "Albenblätter für Briefmarken gestalten und in echter Größe drucken.", "Design stamp album pages and print them at actual size."),
 ("wingrib", "Wing Rib Studio", "lernen", ["Windows"], False, S+"WingRibStudio/", [],
  "Flügelrippen für RC-Modelle zeichnen und für Laser, Fräse oder Drucker ausgeben.", "Draw wing ribs for RC models and export them for laser, CNC or printer."),
 ("violin", ("Violin-Stimmer", "Violin Tuner"), "lernen", ["Browser"], True, S+"Violinen-Stimmer/", [],
  "Die 1/16-Geige im Browser stimmen und die Quinten prüfen.", "Tune a 1/16-size violin in the browser and check the fifths (in German)."),
 ("summgarten", "Summgarten", "kinder", ["iPhone", "Mac", "Windows", "Android"], True, S+"Summgarten/", [("apple", APPLE+"6824160993"), ("play", PLAY+"de.michelnguyen.klanggarten"), ("ms", MS+"9PGTW423BB1H")],
  "Singender Garten für Kinder von 3 bis 5. Auf dem Mac mit Apple-Chip.", "A singing garden for kids aged 3–5. On Mac, Apple silicon is required."),
 ("reparierer", "Kleiner Reparierer", "kinder", ["Windows", "Android"], True, S+"KleinerReparierer/", [("ms", MS+"9N71QS2JNCVW"), ("play", PLAY+"de.michelnguyen.kleinerreparierer")],
  "Mit Biber Bruno reparieren, putzen und anmalen – ohne Texte, ohne Scheitern.", "Fix, scrub and paint with Bruno the beaver – no reading, no failing."),
 ("gutenacht", ("Gute Nacht, Spielzeug", "Good Night, Toys"), "kinder", ["Android"], True, S+"GuteNachtSpielzeug/", [("play", PLAY+"de.michelnguyen.gutenachtspielzeug")],
  "Ruhiges, interaktives Gute-Nacht-Bilderbuch für Kinder von 3–6 – ohne Lesen, ohne Werbung.", "Calm interactive bedtime picture book for ages 3–6 – no reading, no ads."),
 ("petalinos", "Petalinos", "kinder", ["Android", "Windows"], False, S+"Petalinos/", [],
  "Gartenspiel für Kinder von 6 bis 8: einen Weg legen, Helfer aufstellen und die Wespen verscheuchen.", "Garden game for ages 6 to 8: lay a path, place helpers and shoo the wasps away."),
 ("keeperling", "Keeperling", "kinder", ["Windows", "iPad"], False, S+"Keeperling/", [],
  "Zoo-Lernspiel für Kinder von 5 bis 10: Tiere füttern, beobachten und im Lexikon nachlesen.", "Zoo learning game for ages 5 to 10: feed animals, watch them and read up in the encyclopedia."),
]

# Auswahl für den Streifen „Jetzt verfügbar“ auf der Startseite (nur Titel mit Store-Link; die großen Spiele stehen darüber)
FEATURED = ["tilebastion", "shelterfall", "nomad", "cogwisp", "folvane", "monatsklar", "docloft", "shotsift"]

L = {
 "de": dict(all="Alle", ok="Verfügbar", soon="In Arbeit", bald="Demnächst", off="Derzeit nicht erhältlich", site="Website",
            kicker="Alles aus unserer Werkstatt", h2="Apps &amp; Spiele",
            lead="Alle Programme und Spiele für Windows, iPhone, iPad, Android und Mac. Die meisten brauchen kein Konto und laufen offline.",
            filter="Nach Bereich filtern", pfilter="Nach Gerät filtern", pfall="Alle Geräte",
            none="Für diese Auswahl gibt es noch nichts.",
            s_kicker="Apps &amp; Spiele", s_h2="Jetzt verfügbar",
            s_lead="Eine kleine Auswahl. Alle Titel stehen im Katalog, sortiert nach Bereich und Gerät.",
            s_btn="Alle Apps &amp; Spiele ansehen", s_count="Titel für Windows, iPhone, iPad, Android und Mac",
            title="Apps &amp; Spiele – alle Titel von Minh Nguyen Studios", short="Apps &amp; Spiele – Minh Nguyen Studios",
            desc="Alle Apps und Spiele von Minh Nguyen Studios auf einen Blick – nach Bereich und Gerät filterbar, mit Links zu App Store, Google Play und Microsoft Store."),
 "en": dict(all="All", ok="Available", soon="In the works", bald="Coming soon", off="Currently unavailable", site="Website",
            kicker="Everything from our workshop", h2="Apps &amp; games",
            lead="All our software and games for Windows, iPhone, iPad, Android and Mac. Most need no account and work offline.",
            filter="Filter by category", pfilter="Filter by device", pfall="All devices",
            none="Nothing for this selection yet.",
            s_kicker="Apps &amp; games", s_h2="Available now",
            s_lead="A small selection. The catalogue lists everything, sorted by category and device.",
            s_btn="See all apps &amp; games", s_count="Titles for Windows, iPhone, iPad, Android and Mac",
            title="Apps &amp; games – everything from Minh Nguyen Studios", short="Apps &amp; games – Minh Nguyen Studios",
            desc="All apps and games from Minh Nguyen Studios at a glance – filter by category and device, with links to the App Store, Google Play and the Microsoft Store."),
}
PF = {"de": {"iPhone": "iPhone &amp; iPad"}, "en": {"iPhone": "iPhone &amp; iPad"}}
FILTER_PF = ["iPhone", "Android", "Windows", "Mac"]
ORDER = {"apple": 0, "play": 1, "ms": 1, "buy": 2, "off": 2}  # Apple zuerst (Regeln: README), dann die übrigen Stores wie eingetragen, Direktkauf zuletzt


def badge(kind, lang):
    """Badge-Grafik, unverändert und überall 44 px hoch. Pfade relativ zur Startseite der Sprache."""
    if kind == "play":
        # Aktuelle, unveränderte Grafik aus Googles Partner Marketing Hub; mindestens so hoch wie die übrigen Badges.
        alt = {"de": "Jetzt bei Google Play", "en": "Get it on Google Play"}[lang]
        return f'<img src="brand/badges/google-play-{lang}.svg" alt="{alt}" width="148" height="44" loading="lazy">'
    if kind == "apple":
        src, w, alt = f"brand/badges/app-store-{lang}.svg", 132, {"de": "Laden im App Store", "en": "Download on the App Store"}[lang]
    else:  # Offizielles Microsoft-Badge, unverändert von get.microsoft.com geladen und lokal abgelegt
        src, w, alt = ((f"brand/badges/microsoft-store-de.svg", 183, "Download im Microsoft Store") if lang == "de"
                       else (f"brand/badges/microsoft-store-en.svg", 161, "Get it from Microsoft"))
    return f'<img src="{src}" alt="{alt}" width="{w}" height="44" loading="lazy">'


# Kampagnen-ID für Microsoft-Store-Links (Partner Center → Acquisitions), Schema <app>-studio-<sprache>, siehe NeueIdeen/MS_Kampagnen_IDs.md
MS_CID = {"9P6Z8G17C1JF": "tilebastion", "9ND7XPC6CC7Q": "tasknook", "9MVDTXHP98R1": "scrivlens", "9MZKDKG0ZNL6": "tenfingo", "9N1WQT29BF8W": "littlekeepings", "9N6JM2J3LC27": "monatsklar", "9N71QS2JNCVW": "kleinerreparierer", "9NB7QSNC6MJQ": "belegora", "9NBHCBZ02NRZ": "bankrowcheck",
          "9NHXXNR55XT6": "kontor", "9NJN21Z01WPM": "pathrova", "9NRVKF4456H6": "docloft", "9NSDC58HLFRR": "folvane", "9NSRPBK9PL5N": "cogwisp",
          "9NV63LMD4RRV": "scrivolo", "9P6WTFZ3XF96": "safesort", "9PF13FM93XSJ": "speakanchor", "9PGTW423BB1H": "summgarten",
          "9PJV28CQJV8K": "chatbound", "9PL3RT8GS1NX": "plainprint"}


def store_url(k, u, lang):
    if k == "play":
        return u + "&amp;hl=" + lang
    if k == "ms" and "cid=" not in u:
        pid = u.rsplit("/", 1)[-1].split("?")[0]
        if pid in MS_CID:
            return u + ("&amp;" if "?" in u else "?") + f"cid={MS_CID[pid]}-studio-{lang}"
    return u


def store_links(stores, lang):
    return "".join(store_link(st, lang) for st in sorted(stores, key=lambda x: ORDER[x[0]]))


def store_link(st, lang):
    k, u = st[0], st[1]
    if k == "buy":  # Direktkauf (Gumroad), Beschriftung je Sprache
        return f'<a class="buybtn" href="{u}" target="_blank" rel="noopener">{st[2][lang == "en"]}</a>'
    if k == "off":  # derzeit nicht erhältlich
        return f'<span class="buybtn" aria-disabled="true" style="background:#e6e1d8;color:#555;border-color:#bbb">{L[lang]["off"]}</span>'
    return f'<a class="badge" href="{store_url(k, u, lang)}" target="_blank" rel="noopener">{badge(k, lang)}</a>'


# Seiten, deren Sprachfassungen nicht dem Muster folgen: Ordner -> (Deutsch, Englisch)
SITE_LANG = {S+"Petalinos/": ("de.html", ""), S+"Hutchbook/": ("de/", ""), **{S+n+"/": ("", "en/") for n in ("ParlorGrid", "Stampleaf", "CrateMend", "Groovecast", "WingRibStudio")}}


def site_url(site, lang):
    if site in SITE_LANG:
        return site + SITE_LANG[site][lang == "en"]
    return site + "en/" if site and lang == "en" and (site == S + "BankRowCheck/" or site.startswith((S + "Summgarten", S + "GuteNachtSpielzeug", S + "Scrivolo"))) else site


def icon(key, name):
    if os.path.exists(os.path.join(ROOT, "img/icons", key + ".webp")):
        return f'<img class="ico" src="img/icons/{key}.webp" alt="" width="56" height="56" loading="lazy">'
    return f'<span class="ico mono" aria-hidden="true">{name[0]}</span>'


def card(a, lang):
    """Eine Regel für alle Karten: oben Icon, Name, Status, Geräte, Text; darunter über die ganze Kartenbreite
    die Store-Badges in einer Reihe (Apple, Google Play, Microsoft) und in einer eigenen Zeile der Website-Knopf."""
    key, name, cat, pfs, ok, site, stores, de, en = a
    name = name[lang == "en"] if isinstance(name, tuple) else name
    t = L[lang]
    site = site_url(site, lang)
    title = f'<a href="{site}">{name}</a>' if site else name
    badges = "".join(f'<span class="pf">{PF[lang].get(p, p)}</span>' for p in pfs)
    st = (f'<span class="st soon">{t["off"]}</span>' if ok == "off" else f'<span class="st soon">{t["bald"]}</span>' if ok == "bald" else f'<span class="st ok">{t["ok"]}</span>' if ok else f'<span class="st soon">{t["soon"]}</span>')
    go = (f'<div class="stores">{store_links(stores, lang)}</div>' if stores else "") + (f'<a class="more" href="{site}">{t["site"]} →</a>' if site else "")
    return (f'<article class="app{"" if ok else " wip"}" data-cat="{cat}" data-a="{key}" data-pf="{" ".join("iPhone" if p == "iPad" else p for p in pfs)}">{icon(key, name)}'
            f'<div><h3>{title}</h3><div class="badges">{st}{badges}</div><p>{de if lang == "de" else en}</p></div>'
            + (f'<div class="go">{go}</div>' if go else "") + '</article>')


def catalog(lang):
    """Ganzer Katalog mit Bereichs- und Gerätefilter – Inhalt der Katalogseite."""
    t = L[lang]
    chips = f'<button class="chip on" data-k="all" aria-pressed="true">{t["all"]}</button>' + "".join(
        f'<button class="chip" data-k="{k}" aria-pressed="false">{de if lang == "de" else en}</button>' for k, de, en in CATS)
    pchips = f'<button class="chip on" data-p="all" aria-pressed="true">{t["pfall"]}</button>' + "".join(
        f'<button class="chip" data-p="{p}" aria-pressed="false">{PF[lang].get(p, p)}</button>' for p in FILTER_PF)
    out = [f'<section id="apps" class="catalog-page">\n  <div class="head"><div><div class="kicker">{t["kicker"]}</div>'
           f'<h1 class="serif pagetitle">{t["h2"]}</h1><p class="lead">{t["lead"]}</p></div>\n'
           f'  <div class="filters"><div class="chips" id="kat" role="group" aria-label="{t["filter"]}">{chips}</div>'
           f'<div class="chips" id="pfk" role="group" aria-label="{t["pfilter"]}">{pchips}</div></div></div>']
    for k, de, en in CATS:
        note = NOTE.get(k)
        out.append(f'  <div class="group" data-k="{k}"><h2 class="serif">{de if lang == "de" else en}</h2>'
                   + (f'<p class="hint-note">{note[0 if lang == "de" else 1]}</p>' if note else "")
                   # Verfügbares zuerst, sonst Reihenfolge wie in APPS
                   + '<div class="cat">' + "".join(card(a, lang) for a in sorted((a for a in APPS if a[2] == k), key=lambda a: not a[4])) + '</div></div>')
    out.append(f'  <p class="none" id="none" hidden>{t["none"]}</p>')
    out.append('</section>')
    return "\n".join(out)


def strip(lang):
    """Schmaler Streifen „Jetzt verfügbar“ für die Startseite: Icon, Name, alle Store-Badges, Knopf zum Katalog.
    id="apps" bleibt als Sprungziel für alte Links erhalten."""
    t = L[lang]
    by = {a[0]: a for a in APPS}
    items = []
    for key in FEATURED:
        _, name, cat, pfs, ok, site, stores, de, en = by[key]
        if not (ok and stores):
            raise SystemExit(f"FEATURED: {key} ist nicht verfügbar oder hat keinen Store-Link")
        pf = ", ".join(PF[lang].get(p, p) for p in pfs)
        items.append(f'<div class="nowi">{icon(key, name)}<div><b><a href="{site_url(site, lang)}">{name}</a><small>{pf}</small></b>{store_links(stores, lang)}</div></div>')
    n = sum(1 for a in APPS if a[4])
    return (f'<!-- katalog:start -->\n<section id="apps">\n  <div class="head"><div class="reveal"><div class="kicker">{t["s_kicker"]}</div>'
            f'<h2 class="serif">{t["s_h2"]}</h2><p class="lead">{t["s_lead"]}</p></div></div>\n'
            f'  <div class="now reveal">{"".join(items)}</div>\n'
            f'  <div class="nowmore reveal"><a class="btn primary" href="apps/">{t["s_btn"]}</a><span>{t["s_count"].format(n=n)}</span></div>\n'
            '</section>\n<!-- katalog:end -->')


BLOCK = re.compile(r"<!-- katalog:start -->.*?<!-- katalog:end -->", re.S)


def sub1(pattern, repl, s):
    s, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("Katalogseite: Muster nicht gefunden: " + pattern)
    return s


def page(home, lang):
    """Baut die Katalogseite aus der fertigen Startseite derselben Sprache: Kopf, Menü und Fuß werden übernommen,
    alle relativen Pfade eine Ebene tiefer gesetzt. So gibt es Menü und Fuß nur einmal (in index.html)."""
    t = L[lang]
    top = home[:home.index('<header class="hero"')]
    foot = home[home.index("<footer>"):home.index("<script src=")]
    js = re.search(r'<script src="[^"]*site\.js"></script>', home).group(0)
    gc = re.search(r'<script data-goatcounter=[^>]*></script>', home)  # Besucherzählung wie auf der Startseite
    js += "\n" + gc.group(0) if gc else ""
    pre = "" if lang == "de" else "../"   # Pfade wie auf der Startseite der Sprache, danach gemeinsam eine Ebene tiefer
    body = catalog(lang).replace('src="img/', f'src="{pre}img/').replace('src="brand/', f'src="{pre}brand/')
    s = top + "<main>\n" + body + "\n</main>\n\n" + foot + js + "\n</body>\n</html>\n"
    # nur für die Startseite nötig: Stimmung, Glühwürmchen, Ton, Logo-Filter
    for pat in (r'<div id="mood"[^>]*></div>\n', r'<canvas id="fx"[^>]*></canvas>\n', r'\s*<button class="snd" id="snd".*?</button>',
                r'<style>\.mark \.glow\{[^<]*</style>\n'):
        s = sub1(pat, "", s)
    s = sub1(r'<a class="skip" href="#spiele">', '<a class="skip" href="@apps">', s)
    s = re.sub(r'\b(src|href)="(?!https?:|mailto:|data:|#|@)([^"]*)"', r'\1="../\2"', s)
    s = s.replace('href="#top"', 'href="../"')
    s = re.sub(r'href="#([a-z]+)"', r'href="../#\1"', s).replace('href="@apps"', 'href="#apps"')
    s = sub1(r'<a href="\.\./apps/">', '<a href="./" aria-current="page">', s)
    if lang == "de":
        s = sub1(r'<a class="lang" href="\.\./en/"', '<a class="lang" href="../en/apps/"', s)
    else:
        s = sub1(r'<a class="lang" href="\.\./\.\./"', '<a class="lang" href="../../apps/"', s)
    # Kopf: eigene Titel, Beschreibung, canonical, hreflang, OG
    s = re.sub(r'(content|href)="' + re.escape(BASE) + r'(en/)?"', lambda m: f'{m.group(1)}="{BASE}{m.group(2) or ""}apps/"', s)
    s = sub1(r"<title>.*?</title>", f'<title>{t["title"]}</title>', s)
    for prop, val in (('name="description"', t["desc"]), ('property="og:title"', t["short"]), ('property="og:description"', t["desc"]),
                      ('name="twitter:title"', t["short"]), ('name="twitter:description"', t["desc"])):
        s = sub1(f'<meta {prop} content="[^"]*">', f'<meta {prop} content="{val}">', s)
    return s


def write(rel, s):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)
    print(rel, "geschrieben")


if __name__ == "__main__":
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    if not BLOCK.search(s):
        raise SystemExit("katalog-Marker fehlen in index.html")
    s = BLOCK.sub(lambda m: strip("de"), s)
    write("index.html", s)
    write("apps/index.html", page(s, "de"))
