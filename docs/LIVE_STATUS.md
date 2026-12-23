# Live-Status der Apps und Spiele

## Nachtrag 23.12.2026 (gleiche Prüfwege, dazu Steam-API `store.steampowered.com/api/appdetails`)

- **Microsoft Store, alle Katalog-IDs live** (Titel und Listenpreise DE am 23.12. abgefragt). Neu live und aufgenommen: **Tasknook** (9ND7XPC6CC7Q), **Scrivlens** (9MVDTXHP98R1). Plainprint- und SafeSort-Update laut Studio noch in der Zertifizierung: nur die bereits öffentliche Version ist verlinkt, kein Update genannt. Summgarten heißt im Store jetzt „Summgarten“ (Hinweis „Hum Garden“ entfernt).
- **Nicht öffentlich, daher nicht aufgenommen:** CrateMend, Groovecast, Hutchbook, Stampleaf, WingRibStudio, GartenBastion/Petalinos und die übrigen IDs 9NK1Q043XHV2, 9P32R76H33NL, 9P60RDKT4T1R, 9PF68L4JDNGM, 9PP1PKQTHFZW, 9PPBHL6S9BHM, 9NJV7QGLXB41 (Katalogabfrage DE und US ohne Treffer).
- **App Store:** Shelter Fall heißt jetzt **Brinkhold** (App Store und Google Play). MushBloom 1.3.0: kostenlos, Premium als Abo oder Einmalkauf.
- **Steam (öffentlich angezeigt):** Kontor 3. Quartal 2027 mit Demo, Lancet & Linen Juli 2027 mit Demo, Breach Inc. September 2027 mit Demo, Germ Theory 2027 ohne Demo.
- Microsoft-Badges jetzt lokal unter `brand/badges/microsoft-store-{de,en}.svg` (unverändert von get.microsoft.com).

## Stand 09.11.2026

Geprüft wurde nur öffentlich Erreichbares. Ein Store-Badge steht auf der Seite nur bei Status „live“.

**Wie geprüft**
- **App Store:** iTunes-Lookup `https://itunes.apple.com/lookup?id=<ID>&country=de` und `…=us` (Treffer = öffentlich), dazu der Versionsstatus aus App Store Connect.
- **Microsoft Store:** Katalogabfrage `https://displaycatalog.mp.microsoft.com/v7.0/products/<ID>?market=DE` (Produkt vorhanden) und Store-Suche nach weiteren Titeln des Herausgebers „Minh Studios“.
- **Google Play:** Store-Seite antwortet mit 200 und Entwicklerseite „Minh Nguyen Studios“ (listet genau zwei Apps).
- **Websites:** HTTP-Status der verlinkten Seite.

## Live

| Titel | Plattform | Link | Status |
|---|---|---|---|
| Kontor | Microsoft Store | https://apps.microsoft.com/detail/9NHXXNR55XT6 | live (25.11.2026) |
| Gute Nacht, Spielzeug | Google Play | https://play.google.com/store/apps/details?id=de.michelnguyen.gutenachtspielzeug | live (25.11.2026) |
| Shelter Fall | App Store | https://apps.apple.com/app/id6759238842 | live |
| Nomad Kitchen Tycoon | App Store | https://apps.apple.com/app/id6759504817 | live |
| Nomad Kitchen Tycoon | Google Play | https://play.google.com/store/apps/details?id=com.minhstudios.nomadkitchen | live |
| ShotSift | App Store | https://apps.apple.com/app/id6758222349 | live |
| RidgeFocus | App Store | https://apps.apple.com/app/id6758014649 | live |
| Rootling | App Store | https://apps.apple.com/app/id6758851487 | live |
| MushBloom | App Store | https://apps.apple.com/app/id6758917023 | live |
| Horsehold | App Store | https://apps.apple.com/app/id6826688753 | live |
| Summgarten | App Store | https://apps.apple.com/app/id6824160993 | live |
| Summgarten | Microsoft Store | https://apps.microsoft.com/detail/9PGTW423BB1H | live |
| Summgarten | Google Play | https://play.google.com/store/apps/details?id=de.michelnguyen.klanggarten | live |
| Cogwisp | Microsoft Store | https://apps.microsoft.com/detail/9NSRPBK9PL5N | live |
| Little Keepings | Microsoft Store | https://apps.microsoft.com/detail/9N1WQT29BF8W | live |
| Folvane | Microsoft Store | https://apps.microsoft.com/detail/9NSDC58HLFRR | live |
| Pathrova | Microsoft Store | https://apps.microsoft.com/detail/9NJN21Z01WPM | live |
| Chatbound | Microsoft Store | https://apps.microsoft.com/detail/9PJV28CQJV8K | live |
| Monatsklar | Microsoft Store | https://apps.microsoft.com/detail/9N6JM2J3LC27 | live |
| Belegora | Microsoft Store | https://apps.microsoft.com/detail/9NB7QSNC6MJQ | live |
| Kleiner Reparierer | Microsoft Store | https://apps.microsoft.com/detail/9N71QS2JNCVW | live |
| SpeakAnchor | Microsoft Store | https://apps.microsoft.com/detail/9PF13FM93XSJ | live – **neu auf der Seite ergänzt** (9,99 €) |
| Docloft | Microsoft Store | https://apps.microsoft.com/detail/9NRVKF4456H6 | live |
| Plainprint | Microsoft Store | https://apps.microsoft.com/detail/9PL3RT8GS1NX | live – ergänzt 24.11.2026 |
| AppSweep | Website (Gumroad) | https://minh.systems/AppSweep/ | Website live; Mac App Store nicht live (ASC: abgelehnt) |
| DiskLoom | Website (Gumroad) | https://minh.systems/DiskLoom/ | Website live; nicht in App Store Connect |
| Focusledger | Website (Gumroad) | https://minh.systems/Focusledger-Pro/ | Website live; Mac App Store nicht live (ASC: abgelehnt) |
| Chào nhà | Browser | https://minh.systems/VietnameseTrainer/ | live |

## Nicht live (kein Badge)

| Titel | Plattform | Stand |
|---|---|---|
| Kleiner Reparierer | App Store | ASC: vom Entwickler zurückgezogen; nicht öffentlich |
| Gute Nacht, Spielzeug | App Store | ASC: abgelehnt; nicht öffentlich |
| NightTalk | App Store | ASC: vom Entwickler zurückgezogen |
| Ringjahr, Signal Lost, Kontor, Breach Inc. | App Store | ASC: in Vorbereitung |
| Ablagefuchs, SafeSort Photos (früher Fotokehr), E-Rechnung Viewer, Tenfingo | Microsoft Store | in der Store-Suche nicht gefunden |
| Germ Theory, Brinehold, Maladoro, Sovereign Rig, Lancet & Linen | Steam/PC | keine Store-Links bekannt |

## Korrigierte Links

- Fotokehr heißt jetzt SafeSort Photos; `https://minh.systems/SafeSort-Photos/` ist erreichbar (200) und verlinkt.
- `https://minh.systems/Ablagefuchs/` und `https://minh.systems/Fotokehr/` liefern 404 → Website-Link entfernt, bis die Seiten online sind.
- Tastenflink heißt auf der Produktseite Tenfingo → Name angepasst, Link auf `https://minh.systems/Tenfingo/` ergänzt.

## Nicht geprüft

- Steam-Seiten (keine IDs im Repo).
- Gumroad-Kaufseiten selbst (nur die Produkt-Websites, die darauf verlinken).
- Verfügbarkeit in einzelnen Ländern außer DE und US.
