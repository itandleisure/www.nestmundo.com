# App-schermen voor de website

De telefoon- en tabletschermen op de website (`assets/img/<naam>-<taal>.webp`) zijn echte schermen van de app,
met een verzonnen gezin. Er gaat niets naar de echte database: `mock.mjs` speelt een nep-Supabase op je eigen computer,
met de gegevens uit `data.json` (per taal een eigen gezin, berichten en uitjes).

1. In de app-map: `VITE_SUPABASE_URL=http://localhost:54321 VITE_SUPABASE_PUBLISHABLE_KEY=demo npx vite --port 5199`
2. Hier: `node mock.mjs`
3. Hier: `node alles.cjs /tmp/schermen nl,en,es,de` (optioneel een lijst schermnamen als derde argument)
4. Zet de PNG's om naar WebP in `assets/img/` met dezelfde naam, en draai `python3 tools/bouw.py`.

`tools/route.py` kiest per taal vanzelf `<naam>-<taal>.webp` als die bestaat.
