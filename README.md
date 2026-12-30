# Virtual bike – rundt i Nykøbing F. på ladcykel

Cykl rundt i hele Nykøbing Falster i 3D, direkte i browseren.

**[Start turen → janriis.github.io/virtual-bike](https://janriis.github.io/virtual-bike/)**

[![Langgade set bag ladcyklen](preview.jpg)](https://janriis.github.io/virtual-bike/)

Siden er én fil på ca. 24 MB og kræver en computer med tastatur og en nyere browser. Den kan også hentes og åbnes direkte som fil (`index.html`).

## Styring

| Tast | Virkning |
| --- | --- |
| ↑ / W | træd i pedalerne |
| ↓ / S | brems og bak |
| ← → / A D | styr |
| musehjul, træk med musen | zoom og se dig omkring |
| C | skift mellem cyklen udefra og fra sadlen |
| 1–4 | regn, solskin, sommer, vinter |
| M | stort eller lille kort |
| K | vis eller skjul koordinater |
| P | demo: cyklen kører selv; P igen, Esc eller en styretast stopper |
| G | rute: kør til en adresse eller et sted |
| B | budservice: spil, hvor du henter og bringer varer |
| + og − | hurtigere eller langsommere, når cyklen kører selv |
| mellemrum | fodgængerne går til side |

Sproget kan skiftes mellem dansk og engelsk øverst på siden.

## Demo

Tryk **▶ Demo** øverst (eller P), så kører cyklen selv fra det ene tilfældige sted i byen til det næste, uden ophør, til du trykker **■ Stop demo**. Den følger vejnettet, holder for rødt og viger for trafikken. Vejr, kamera og kort kan skiftes undervejs. Farten kan sættes til 1×, 1,5×, 2× eller 3×, også når cyklen kører en rute; resten af trafikken kører videre i normalt tempo. Koden er `DEMO` i `kilde/web/main.js`.

## Rute til en adresse eller et sted

Tryk **⚑ Rute** øverst (eller G), og skriv, hvor du vil hen, fx `Jernbanegade 4` til `Tunøvej 5`. Står »Fra« tomt, begynder turen der, hvor cyklen er; ellers flyttes cyklen til fra-adressen. Vælg **Jeg kører selv** og følg den blå linje og svingene i feltet til venstre, eller **Lad cyklen køre**. Kører du forkert, findes en ny vej. Tager du styret undervejs, fortsætter ruten, til du er fremme eller lukker den.

Ruten bruger veje, cykelstier, gågader og adgangsveje, men ikke gangstier. Både »Fra« og »Til« kan også være et sted: skriv et navn (`Netto`, `Klosterkirken`) eller en slags (`hospitalet`, `stationen`, `apotek`, `butikker`), eller vælg på listen. Stederne samles af `kilde/prep_sted.py` fra turens egne butikker og `kilde/steder_osm.json` (OpenStreetMap, 30. december 2026).

Koden er `NAV` i `kilde/web/main.js`. Anden kode kan bruge `NAV.PLACES`, `NAV.place(id)` og `NAV.go(til, fra, kørSelv)`. Husnumrene ligger i `kilde/adresser_osm.json` (OpenStreetMap, 30. december 2026) og gøres klar af `kilde/prep_adr.py`.

## Budservice

Tryk **📦 Budservice** øverst (eller B), og vælg en vagt på 10 minutter eller frit spil. Byens butikker, firmaer og private sender ordrer. Du vælger selv, hvilke du tager; resten kan du afvise eller lade ligge. Stop ved afhentningsstedet, læg varen i ladet (fire pladser, breve fylder ikke noget), og stop ved adressen for at aflevere. Hurtig levering giver flere drikkepenge. Når du har taget en ordre, kan du køre selv eller lade cyklen køre (P), både til afhentning og aflevering; det sidste koster halvdelen af ordrens drikkepenge, én gang pr. ordre. Tasterne 5–7 tager en ordre fra listen.

Ordrer og private kunder er opdigtede. Koden er `kilde/web/bud.js`; stederne er de samme som i ruten (`NAV.PLACES`).

## Link til et bestemt sted

Sæt koordinaterne fra feltet nederst til højre på adressen, fx Klosterkirken: `https://janriis.github.io/virtual-bike/#x=88&y=-236&r=97` (`r` er retningen i grader).

Genindlæser du siden, fortsætter du, hvor du slap. Åbner du den i en ny fane, starter du på Torvet eller det sted, linket peger på.

## Fejl og ændringer

Stil dig ved stedet, brug evt. Shift+klik til at udpege det, tryk **Kopiér**, og sæt teksten ind i et [issue](https://github.com/janriis/virtual-bike/issues).

## Hvor virkeligt er det?

Gader, grundplaner og butiksnavne kommer fra OpenStreetMap. Langgade, Brogade, Klosterkirken, Midtpunktet, Netto, restaurant Duomo og murstensbygningen ved siden af på Fejøgade, Kvickly på Højbrogade samt sukkerfabrikken er tilpasset, så de ligner. Resten af husene har rigtig grundplan, men gættet højde, farve, facade og tag. Mennesker, biler, bybusser og butiksudstillinger er opdigtede; busserne følger hovedgaderne, ikke rigtige ruter. Lyssignalerne står i de 20 kryds, hvor OpenStreetMap har dem, og biler, busser, cyklister og fodgængere følger dem; standernes præcise plads og tiderne er gættet. Rundturen har ingen forbindelse til de viste butikker.

## Byg selv

Kræver Python 3.13 og Node.

```
pip install -r kilde/requirements.txt
bash kilde/byg.sh
```

Det laver en ny `index.html`. Browserkoden ligger i `kilde/web/main.js`; huse, der er tilpasset i hånden, står i `gader.py`, `kirke.py`, `huse.py` og `prep_by.py`.

**Pakning:** `kilde/web/pak.py` pakker data (især de håndbyggede huse), så `index.html` fylder under det halve, og `kilde/web/unpak.js` pakker dem ud igen til `window.DATA`, når siden åbnes. Det er uden tab: `pak_check.mjs` sammenligner under byggeriet og stopper det, hvis noget afviger.

**Overflader, facader og træer** er modelleret og bagt i Blender og ligger færdige i `kilde/materialer/`. De skal kun laves igen, hvis de ændres (nogle minutter hver):

```
cd kilde
python3 materialer.py            # brosten, fliser, asfalt, græs, mursten, puds, tag
python3 facade.py                # vinduer, døre og butiksfronter
python3 trae.py                  # træer
python3 folk.py                  # masker til folks tøj (jakke, bukser, hud)
python3 biler.py                 # biler (målene skal passe med TYPES i web/main.js)
```

**Lyskryds:** Krydsene står i `SIGJ` i `kilde/prep_net.py`; signalpunkterne fra OpenStreetMap ligger i `kilde/signaler_osm.json`.

Bussernes folie er `kilde/bus/folie.jpg`. Den tegnes af `node kilde/bus/folie.mjs` (kræver Playwright).

## Kilder

- Kortdata © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), Open Database License (ODbL).
- [three.js](https://threejs.org) (MIT). Gang-animationen er udtrukket af three.js' eksempelfigur "Xbot" (Mixamo).
- Bussernes grafik er Neuphlos egen fra [neuphlo.com](https://neuphlo.com). Skriften er [Manrope](https://github.com/googlefonts/manrope) (SIL Open Font License).
- Personer og butiksvinduer er AI-genererede med Higgsfield.

**Højder og broer:** Veje, der skal hæves på en bro, står i `BRIDGES` i `kilde/prep_by.py`. Tagparkeringen ved Kvickly er en cykelflade (`deck`) med vægge (`dwall`), der kun spærrer i deres egen højde; de beskrives i `kilde/huse.py` sammen med Kvickly, banegården og banelegemet.

**Underføringen på Vesterskovvej:** Jorden er ellers flad i højde 0, men her er vejen gravet ned under banen og Søvej. Forløb, dybde, vægge og trapper står i `kilde/underfoering.py`, som skærer hullet i jorden og leverer tværsnittene; `kilde/web/underpass.js` bygger dem og svarer på højde, spærringer og kameraets plads.

Andre steder, hvor vejen går ned under banen (Overgade, Enighedsvej, Stubbekøbingvej, Omfartsvejen og Prinsholmvej), ligger i `kilde/grave.py`: én `Cut` pr. sted med dybde, bredder og broer. Stitunnellerne under vejene og Søgangen under banen og Brovejen laves samme sted med `tunnel()`. Banen over Brovejen og Engmosevej hæves med `RAILUP` i `prep_by.py`, og vejbroer over andre veje står i `BRIDGES` samme sted.

## Lyd

Ambient bylyd fra rigtige optagelser. Ophav og licenser: [kilde/web/lyd/LICENS.md](kilde/web/lyd/LICENS.md).
