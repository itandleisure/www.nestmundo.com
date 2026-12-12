"""De route-stijl van Nestmundo, toegepast op elke pagina die bouw.py schrijft.

Wat het doet, per pagina:
- letters van onze eigen server (assets/fonts), geen verzoek naar Google of Bunny
- paspoortstempels in plaats van pilletjes boven de koppen
- een stukje route (stippellijn met stip) onder het accent in de titel, in plaats van een kleurverloop
- het landschap uit de app bovenaan de homepage, met de route van het nest naar de wereldbol
- getekende scenes met de figuren uit de app in plaats van AI-foto's
- aan de zijkant (op de telefoon: bovenaan) vliegt Nesto mee terwijl je scrolt

Stijl staat in assets/route.css, beweging in assets/route.js.
"""
import html as _html
import re
from pathlib import Path
_ROOT = Path(__file__).resolve().parent.parent

# Pictogrammen in de stempels (viewBox 0 0 28 28, lijn). Sleutel = woorden in het label, in alle talen.
_I = {
    "vraag": '<path d="M5 6h18v12H12l-5 4v-4H5z"/><path d="M12 10.5a2 2 0 1 1 2.8 1.8c-.5.3-.8.7-.8 1.2M14 16.3v.1"/>',
    "scherm": '<rect x="4" y="6" width="20" height="15" rx="3"/><circle cx="14" cy="13.5" r="3.4"/>',
    "spel": '<rect x="3" y="9" width="22" height="11" rx="5.5"/><path d="M8.5 12v5M6 14.5h5"/><circle cx="18" cy="13" r=".6"/><circle cx="20.5" cy="15.8" r=".6"/>',
    "boek": '<path d="M5 8h8a3 3 0 0 1 3 3v11a3 3 0 0 0-3-3H5zM23 8h-4a3 3 0 0 0-3 3"/><path d="M23 8v11h-4a3 3 0 0 0-3 3"/>',
    "bel": '<path d="M7 5h4l2 5-3 2a11 11 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 5 7a2 2 0 0 1 2-2z"/>',
    "mic": '<rect x="10" y="4" width="8" height="12" rx="4"/><path d="M6 13a8 8 0 0 0 16 0M14 21v3"/>',
    "pin": '<path d="M14 24s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="14" cy="12" r="2.6"/>',
    "lijst": '<path d="M6 8l2 2 3.5-4M14 8h8M6 15l2 2 3.5-4M14 15h8M14 22h8"/>',
    "mensen": '<circle cx="10" cy="9" r="3.3"/><circle cx="19" cy="10" r="2.6"/><path d="M4 22a6 6 0 0 1 12 0M15.5 22a4.5 4.5 0 0 1 9 0"/>',
    "vlieg": '<path d="M4 15l6-1 5-8h2.5l-2.5 8 6 .5 2-2.5h2l-1 4 1 4h-2l-2-2.5-6 .5 2.5 8H15l-5-8-6-1z"/>',
    "weeg": '<path d="M14 5v18M8 23h12M5 9h18M8 9l-3 7a3 3 0 0 0 6 0zM20 9l-3 7a3 3 0 0 0 6 0z"/>',
    "munt": '<circle cx="14" cy="14" r="9"/><path d="M17.5 10.5a4.5 4.5 0 1 0 0 7M8.5 12.5h6M8.5 15.5h6"/>',
    "post": '<rect x="4" y="7" width="20" height="14" rx="2"/><path d="M4.5 8l9.5 7 9.5-7"/>',
    "slot": '<rect x="6" y="12" width="16" height="12" rx="2"/><path d="M9 12V9a5 5 0 0 1 10 0v3"/>',
    "film": '<rect x="4" y="7" width="20" height="14" rx="3"/><path d="M12 11v6l5-3z"/>',
    "punt": '<circle cx="14" cy="14" r="5"/>',
}
_WOORDEN = [
    ("vraag", r"herken|recogni|te suena|vraag|question|pregunta"),
    ("scherm", r"grip|ziet|sees|ve tu|toezicht|scherm|screen|pantalla|tablet"),
    ("spel", r"spel|game|juego|play|jug"),
    ("mic", r"voorlez|read aloud|lectura|leen|luister|listen"),
    ("bel", r"bel|call|llamad|familie|family|familia"),
    ("boek", r"leren|learn|aprend|taal|language|idioma|school|escuela|les"),
    ("pin", r"prikbord|uitjes|board|outing|tabl[oó]n|salidas|gids|guide|gu[ií]a|buurt|spanje|spain|espa"),
    ("lijst", r"structuur|structure|estructura|klus|chore|tarea"),
    ("mensen", r"ouders|parents|padres|wie|who|qui[eé]n|over ons|about|sobre"),
    ("vlieg", r"reis|journey|viaje|verhuiz|mov|mudanz|emigr"),
    ("weeg", r"vergelijk|compar"),
    ("munt", r"kost|price|precio|prijs|cost|euro"),
    ("post", r"aanmeld|sign up|ap[uú]nt|wachtlijst|waitlist"),
    ("slot", r"privacy|privac|veilig|safe|segur"),
]
_FASE = {
    "nl": ("Halte", ["Vertrek", "Onderweg", "Aangekomen"]),
    "en": ("Stop", ["Departure", "On the way", "Arrived"]),
    "es": ("Parada", ["Salida", "En camino", "Llegada"]),
    "de": ("Halt", ["Abfahrt", "Unterwegs", "Angekommen"]),
}
_ALT = {
    "nl": {"cover": "Getekend: Mila, Teo en hond Kiko op weg van Nederland naar Spanje, met Nesto in zijn nest op de koffer",
           "schermtijd": "Getekend: Teo op de bank met de tablet, aan de muur de speeltijdklok",
           "taal": "Getekend: Mila en buurmeisje Lina oefenen samen Spaans aan tafel",
           "opaoma": "Getekend: Mila en Teo videobellen met oma Rosa en opa Max, met een spelletje erbij",
           "contacten": "Getekend: Mila, Teo en Lina spelen op het strand",
           "klusjes": "Getekend: Teo dekt de tafel, op het klusjesbord staan al twee vinkjes"},
    "en": {"cover": "Illustration: Mila, Teo and Kiko the dog on their way from the United Kingdom to Spain, with Nesto in his nest on the suitcase",
           "schermtijd": "Illustration: Teo on the sofa with the tablet, the play-time clock on the wall",
           "taal": "Illustration: Mila and Lina, the girl next door, practise Spanish together at the table",
           "opaoma": "Illustration: Mila and Teo on a video call with grandma Rosa and grandpa Max, playing a game",
           "contacten": "Illustration: Mila, Teo and Lina playing on the beach",
           "klusjes": "Illustration: Teo sets the table, the chore board already has two ticks"},
    "es": {"cover": "Ilustración: Mila, Teo y el perro Kiko de camino de los Países Bajos a España, con Nesto en su nido sobre la maleta",
           "schermtijd": "Ilustración: Teo en el sofá con la tableta, en la pared el reloj de juego",
           "taal": "Ilustración: Mila y Lina, la vecina, practican español juntas en la mesa",
           "opaoma": "Ilustración: Mila y Teo en videollamada con la abuela Rosa y el abuelo Max, con un juego",
           "contacten": "Ilustración: Mila, Teo y Lina juegan en la playa",
           "klusjes": "Ilustración: Teo pone la mesa, en el tablero de tareas ya hay dos marcas"},
}
import duits as _duits
_ALT["de"] = _duits.vertaal(_ALT["en"])
_PIP = ('<svg viewBox="0 52 50 43" aria-hidden="true"><circle cx="10.5" cy="67" r="8" fill="#3aa66a"/><path d="M8.9 59.5 q1-4 4-4.5" stroke="#3aa66a" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        '<circle cx="13.3" cy="65" r="2.4" fill="#fff"/><circle cx="13.9" cy="65" r="1.2" fill="#163a5b"/><path d="M17.3 66.6 l5 2 l-5 2Z" fill="#efc56b"/>'
        '<path d="M2 72 Q25 66 48 72 Q45 93 25 93 Q5 93 2 72Z" fill="#c8643b"/><path d="M7 81 Q25 85 43 81" stroke="#eba07a" stroke-width="3" fill="none" stroke-linecap="round"/></svg>')
_VOGEL = ('<svg viewBox="0 54 24 22" aria-hidden="true"><circle cx="10.5" cy="67" r="8" fill="#3aa66a"/><path d="M8.9 59.5 q1-4 4-4.5" stroke="#3aa66a" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
          '<circle cx="13.3" cy="65" r="2.4" fill="#fff"/><circle cx="13.9" cy="65" r="1.2" fill="#163a5b"/><path d="M17.3 66.6 l5 2 l-5 2Z" fill="#efc56b"/></svg>')
_WERELD = ('<svg viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="12.5" fill="#4f9fdc"/><path d="M.5 13 H25.5M13 .5 V25.5M2.5 6.5 Q13 10 23.5 6.5M2.5 19.5 Q13 16 23.5 19.5" stroke="#fff" stroke-width="1.6" fill="none" opacity=".85"/>'
           '<ellipse cx="13" cy="13" rx="5.5" ry="12.5" stroke="#fff" stroke-width="1.6" fill="none" opacity=".85"/></svg>')
_INKT = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="inkt"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/>'
         '<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.4 1.5"/><feComposite in="SourceGraphic" operator="in"/></filter></svg>')
_REIS = (f'<nav class="reis-route" aria-hidden="true"><span class="rr-start">{_PIP}</span><span class="rr-lijn"><span class="rr-gedaan"></span></span>'
         f'<span class="rr-pip">{_VOGEL}</span><span class="rr-eind">{_WERELD}</span></nav>')
_LANDSCHAP = ('<div class="landschap" aria-hidden="true"><span class="wolk w1"></span><span class="wolk w2"></span>'
              '<svg class="heuvels" viewBox="0 0 1440 300" preserveAspectRatio="none"><path d="M0 170 C 240 90, 420 120, 620 160 S 1000 120, 1180 110 S 1380 120, 1440 130 V300 H0Z" fill="#8fcf9c"/>'
              '<path d="M0 220 C 300 170, 520 210, 760 200 S 1180 160, 1440 190 V300 H0Z" fill="#6bb983"/>'
              '<path class="route-lijn" d="M110 168 C 300 60, 520 60, 720 110 S 1100 60, 1330 92" vector-effect="non-scaling-stroke"/></svg>'
              f'<span class="nest-start">{_PIP}</span><span class="wereld-eind">{_WERELD}</span></div>')


def _icoon(label):
    t = _html.unescape(label).lower()
    for naam, patroon in _WOORDEN:
        if re.search(patroon, t):
            return _I[naam]
    return _I["punt"]


def stijl(doc, pad):
    """Zet een pagina van bouw.py om naar de route-stijl. pad = pad van het bestand, vanaf de map van de site."""
    diepte = str(pad).replace("\\", "/").count("/")
    p = "../" * diepte
    m = re.search(r'<html lang="(\w+)"', doc)
    lang = m.group(1) if m and m.group(1) in _FASE else "nl"
    halte, fasen = _FASE[lang]

    # letters van onze eigen server
    doc = doc.replace('<link rel="preconnect" href="https://fonts.bunny.net">\n', "").replace('<link rel="preconnect" href="https://fonts.bunny.net">', "")
    doc = re.sub(r'<link rel="stylesheet" href="https://fonts\.bunny\.net/[^"]*">', f'<link rel="stylesheet" href="{p}assets/fonts/fonts.css">', doc)
    doc = re.sub(r'(<link rel="stylesheet" href="[^"]*assets/site\.css">)', r'\1' + f'\n<link rel="stylesheet" href="{p}assets/route.css">', doc, count=1)

    # paspoortstempels
    pills = re.findall(r'<span class="pill([^"]*)">', doc)
    totaal = max(1, len(pills))
    teller = [0]

    def stempel(m):
        extra, label = m.group(1), m.group(2)
        i = teller[0]
        teller[0] += 1
        fase = fasen[0] if i == 0 else fasen[2] if i >= totaal * 2 // 3 else fasen[1]
        kleur = ("terra", "navy", "groen")[i % 3]
        rot = (-4, 3, -2, 4, -3, 2)[i % 6]
        licht = " licht" if "licht" in extra else ""
        return (f'<span class="stempel s-{kleur}{licht}" style="--rot:{rot}deg"><span class="rond"><svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" '
                f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_icoon(label)}</svg></span>'
                f'<span class="regels"><small>{halte} {i + 1} · {fase}</small>{label}</span></span>')
    doc = re.sub(r'<span class="pill([^"]*)">(.*?)</span>', stempel, doc)

    # route onder het accent in de titel
    doc = re.sub(r'<span class="verloop">(.*?)</span>',
                 r'<span class="route-woord">\1<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 10 H286" stroke-dasharray="2 12"/></svg></span>', doc)
    doc = doc.replace('class="verloop"', 'class="route-accent"')

    # homepage: landschap, vertreklink en stempels in plaats van glas
    doc = doc.replace('<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span><span class="b3"></span></div>', _LANDSCHAP)
    doc = re.sub(r'<a class="badge" href="([^"]*)"( data-soort="[^"]*")?><span class="punt"></span>(.*?) <span class="pijl">→</span></a>',
                 r'<a class="vertrek" href="\1"\2>\3 →</a>', doc)
    for g, kleur, rot in (("g1", "terra", 6), ("g2", "groen", -5)):
        doc = re.sub(rf'<div class="glas {g}[^"]*"><b>(.*?)</b><span>(.*?)</span></div>',
                     rf'<div class="glas {g}"><span class="stempel s-{kleur} mini" style="--rot:{rot}deg"><span class="regels"><small>\2</small>\1</span></span></div>', doc)

    # getekende scenes in plaats van AI-foto's; per taal een eigen versie als die er is (cover-en.webp)
    def bestand(naam):
        eigen = f"{naam}-{lang}"
        return eigen if (_ROOT / "assets" / "tekening" / f"{eigen}.webp").exists() else naam

    def tekening(m):
        cls, pre, naam, rest = m.group(1), m.group(2), m.group(3), m.group(4)
        alt = _ALT[lang].get(naam)
        if not alt:
            return m.group(0)
        rest = re.sub(r'\s*style="[^"]*"', "", rest)
        return f'<img class="{cls} tekening" src="{pre}assets/tekening/{bestand(naam)}.webp" alt="{_html.escape(alt)}"{rest}>'
    doc = re.sub(r'<img class="(foto[^"]*)" src="((?:\.\./)*)assets/foto/(\w+)\.webp" alt="[^"]*"([^>]*)>', tekening, doc)
    # app-schermen: per taal een eigen versie als die er is (assets/img/ouder-home-en.webp)
    def scherm(m):
        eigen = f"{m.group(1)}-{lang}"
        return f'assets/img/{eigen}.webp' if (_ROOT / "assets" / "img" / f"{eigen}.webp").exists() else m.group(0)
    doc = re.sub(r'assets/img/([a-z-]+?)\.webp', scherm, doc)
    doc = re.sub(r'assets/foto/(cover|schermtijd|taal|opaoma|contacten|klusjes)\.webp', lambda m: f'assets/tekening/{bestand(m.group(1))}.webp', doc)

    # Nesto vliegt mee langs de route
    if '<main id="inhoud">' in doc:
        doc = doc.replace('<main id="inhoud">', '<main id="inhoud">' + _INKT + _REIS, 1)
    else:
        doc = re.sub(r'(<body[^>]*>)', r'\1' + _INKT + _REIS, doc, count=1)
    doc = doc.replace("</body>", f'<script src="{p}assets/route.js"></script>\n</body>', 1)
    # eigen bezoekersteller zonder cookies (assets/meting.js); heeft het Supabase-adres uit config.js nodig
    if "assets/config.js" not in doc:
        doc = doc.replace("</body>", f'<script src="{p}assets/config.js"></script>\n</body>', 1)
    doc = doc.replace("</body>", f'<script src="{p}assets/meting.js" defer></script>\n</body>', 1)
    # uitnodigingslink ?ref=CODE (assets/ref.js): balkje met de korting, code gaat mee in de links; geen opslag
    doc = doc.replace("</body>", f'<script src="{p}assets/ref.js" defer></script>\n</body>', 1)
    return doc
