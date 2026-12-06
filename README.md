# nestmundo.com

De website van Nestmundo, de gezinsapp voor emigreren met kinderen. Een statische site zonder bouwstap: GitHub Pages serveert de bestanden direct vanaf `main` (root).

- `index.html` Nederlands, `en/` Engels, `es/` Spaans
- `assets/` stijl, foto's, schermafbeeldingen en het script voor het wachtlijstformulier
- `assets/config.js` adres en publieke sleutel van het Supabase-project voor de wachtlijst
- `supabase/wachtlijst.sql` eenmalig uitvoeren in Supabase: maakt de tabel `wachtlijst` waar de website alleen aan kan toevoegen
- `tools/bouw.py` teksten aanpassen? Wijzig ze in dit script en draai `python3 tools/bouw.py`; dat schrijft de drie HTML-pagina's opnieuw
- `CNAME` het eigen domein nestmundo.com

Foto's zijn met AI gemaakt; de schermen zijn voorbeelden met een verzonnen gezin.
