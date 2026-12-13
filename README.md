# nestmundo.com

De website van Nestmundo, de gezinsapp voor emigreren met kinderen. Een statische site zonder bouwstap: GitHub Pages serveert de bestanden direct vanaf `main` (root).

- `index.html` Nederlands, `en/` Engels, `es/` Spaans, `de/` Duits
- `tools/duits.py` de Duitse teksten: per Engelse tekst de Duitse vertaling. Verander je een Engelse tekst, zet dan hier de Duitse erbij; `bouw.py` stopt en noemt wat ontbreekt
- `assets/` stijl, foto's, schermafbeeldingen en het script voor het wachtlijstformulier
- `assets/config.js` adres en publieke sleutel van het Supabase-project voor de wachtlijst
- `supabase/wachtlijst-duits.sql` eenmalig uitvoeren: de wachtlijst accepteert dan ook Duits (tot die tijd komen Duitse aanmeldingen binnen als `en` met `taal:de` in bron)
- `supabase/wachtlijst.sql` eenmalig uitvoeren in Supabase: maakt de tabel `wachtlijst` waar de website alleen aan kan toevoegen
- `tools/bouw.py` teksten aanpassen? Wijzig ze in dit script en draai `python3 tools/bouw.py`; dat schrijft de drie HTML-pagina's opnieuw
- `tools/pijnpunten.py` pagina's per zorg van ouders (nu: `spelletjes-zonder-reclame/` en `schermtijd/`), gebouwd door `bouw.py`
- `tools/route.py` de route-stijl (paspoortstempels boven de koppen, het landschap van nest naar wereldbol, de reisroute langs de rand); `bouw.py` haalt elke pagina hier doorheen. Stijl in `assets/route.css`, scroll-route in `assets/route.js`
- `assets/fonts/` zelf gehoste lettertypes (Baloo 2 en Atkinson Hyperlegible, OFL); geen verzoeken naar externe lettertypediensten
- `assets/tekening/` getekende scènes met de figuurtjes uit de app (Nesto, Mila, Teo, Kiko, oma Rosa, opa Max); gemaakt met `tools/tekeningen.py`
- `assets/film/` zelf gehoste uitlegfilmpjes (mp4, ondertitels, poster); geen YouTube, geen cookies
- `tools/oefenen.py` gratis oefenpagina's (tafels, topografie, vlaggen, hoofdsteden), gebouwd via `pijnpunten.py`. Het spel staat in `assets/oefenen.js` en `assets/oefenen.css`; kaarten komen uit de app (`tools/oefenkaarten.json`, met namen uit het taalpakket), vlaggen uit flag-icons (MIT) in `assets/vlaggen/`
- `tools/sitemap.py` schrijft `sitemap.xml` (alle pagina's met canonical, met taalvarianten) en `robots.txt`; draait automatisch mee met `bouw.py`
- `assets/meting.js` eigen bezoekersteller en heatmap, zonder cookies, IP-adres of ID (niets bij Google of Hotjar). Wordt door `route.py` op elke pagina gezet en schrijft via twee databasefuncties naar Supabase; de cijfers staan in Beheer onder Websitebezoek. Respecteert Do Not Track en Global Privacy Control
- `tools/werkgevers.py` pagina voor werkgevers (NL `werkgevers/`, EN `en/employers/`, ES `es/empresas/`, DE `de/arbeitgeber/`): Nestmundo als arbeidsvoorwaarde voor expatgezinnen, staffels en offerteaanvraag. Het formulier (`assets/werkgevers.js`) schrijft naar de tabel `werkgever_offertes` (migratie in Nestmundo.com-app); aanvragen staan in beheer onder Werkgevers
- `tools/partners.py` partnerprogramma (NL `partners/`, EN `en/partners/`, ES `es/socios/`, DE `de/partner/`): bloggers, scholen, makelaars en relocatiebureaus brengen gezinnen aan met een eigen code (gezin €10 korting op het eerste jaar, partner 20% commissie). Het formulier (`assets/partners.js`) schrijft naar `aanbreng_aanmeldingen` (migratie in Nestmundo.com-app); aanmeldingen staan in beheer onder Aanbrengers
- `assets/ref.js` uitnodigingslink `?ref=CODE`: balkje met de korting en de code gaat mee in de links naar andere pagina's en de app. Geen cookies of opslag; staat via `route.py` op elke pagina
- `tools/uitgenodigd.py` landingspagina voor uitnodigingslinks (NL `uitgenodigd/`, EN `en/invited/`, ES `es/invitacion/`, DE `de/eingeladen/`; een taal erbij = een blok in TEKST en PAD): korting en code groot in beeld, knoppen naar de app in de browser en Google Play (code gaat mee als install referrer), App Store zodra `APP_STORE` is ingevuld. Niet in zoekmachines (noindex). Het balkje van `ref.js` linkt hierheen
- `CNAME` het eigen domein nestmundo.com

De illustraties zijn getekend met de figuurtjes uit de app; de schermen zijn voorbeelden met een verzonnen gezin.
