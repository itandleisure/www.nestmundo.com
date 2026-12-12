"""Gratis oefenpagina's: tafels, topografie, vlaggen en hoofdsteden. Voor nu alleen in het Nederlands.

Wordt ingelezen door pijnpunten.py (die de pagina's bouwt). Het spel zelf staat in assets/oefenen.js en
assets/oefenen.css; de teksten van het spel staan hier (SPEL_T), niet in de JavaScript.

- Kaarten: uit de app (src/pages/kind/vakken/kaartdata*.ts, Natural Earth en CBS/PDOK), met de Nederlandse
  namen uit het taalpakket van de app (src/taal/nl.json). Opnieuw maken: python3 tools/oefenen.py --kaarten <pad naar app>
  Dat schrijft tools/oefenkaarten.json.
- Vlaggen: flag-icons (MIT-licentie, github.com/lipis/flag-icons), in assets/vlaggen/.
"""
import html
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
KAARTEN_BESTAND = HIER / "oefenkaarten.json"


def e(s):
    return html.escape(str(s), quote=True)


# ---------- landen: code (vlag), naam, hoofdstad ----------
# Hoofdstad None = niet vragen in de hoofdstedenquiz (bijvoorbeeld als die gelijk is aan het land).
EUROPA = [
    ("al", "Albanië", "Tirana"), ("at", "Oostenrijk", "Wenen"), ("by", "Belarus", "Minsk"), ("be", "België", "Brussel"),
    ("ba", "Bosnië en Herzegovina", "Sarajevo"), ("bg", "Bulgarije", "Sofia"), ("hr", "Kroatië", "Zagreb"),
    ("cy", "Cyprus", "Nicosia"), ("cz", "Tsjechië", "Praag"), ("dk", "Denemarken", "Kopenhagen"), ("ee", "Estland", "Tallinn"),
    ("fi", "Finland", "Helsinki"), ("fr", "Frankrijk", "Parijs"), ("de", "Duitsland", "Berlijn"), ("gr", "Griekenland", "Athene"),
    ("hu", "Hongarije", "Boedapest"), ("is", "IJsland", "Reykjavik"), ("ie", "Ierland", "Dublin"), ("it", "Italië", "Rome"),
    ("xk", "Kosovo", "Pristina"), ("lv", "Letland", "Riga"), ("li", "Liechtenstein", "Vaduz"), ("lt", "Litouwen", "Vilnius"),
    ("lu", "Luxemburg", None), ("mt", "Malta", "Valletta"), ("md", "Moldavië", "Chisinau"),
    ("me", "Montenegro", "Podgorica"), ("nl", "Nederland", "Amsterdam"), ("mk", "Noord-Macedonië", "Skopje"),
    ("no", "Noorwegen", "Oslo"), ("ua", "Oekraïne", "Kyiv"), ("pl", "Polen", "Warschau"), ("pt", "Portugal", "Lissabon"),
    ("ro", "Roemenië", "Boekarest"), ("ru", "Rusland", "Moskou"), ("sm", "San Marino", None), ("rs", "Servië", "Belgrado"),
    ("si", "Slovenië", "Ljubljana"), ("sk", "Slowakije", "Bratislava"), ("es", "Spanje", "Madrid"),
    ("gb", "Verenigd Koninkrijk", "Londen"), ("se", "Zweden", "Stockholm"), ("ch", "Zwitserland", "Bern"),
    ("ad", "Andorra", None),
]
WERELD = [
    ("us", "Verenigde Staten", "Washington"), ("ca", "Canada", "Ottawa"), ("mx", "Mexico", "Mexico-Stad"),
    ("cu", "Cuba", "Havana"), ("jm", "Jamaica", "Kingston"), ("br", "Brazilië", "Brasilia"), ("ar", "Argentinië", "Buenos Aires"),
    ("cl", "Chili", "Santiago"), ("co", "Colombia", "Bogota"), ("pe", "Peru", "Lima"), ("ve", "Venezuela", "Caracas"),
    ("sr", "Suriname", "Paramaribo"), ("cn", "China", "Peking"), ("jp", "Japan", "Tokio"), ("kr", "Zuid-Korea", "Seoel"),
    ("in", "India", "New Delhi"), ("id", "Indonesië", "Jakarta"), ("th", "Thailand", "Bangkok"), ("vn", "Vietnam", "Hanoi"),
    ("ph", "Filipijnen", "Manilla"), ("np", "Nepal", "Kathmandu"), ("mn", "Mongolië", "Ulaanbaatar"),
    ("pk", "Pakistan", "Islamabad"), ("ir", "Iran", "Teheran"), ("tr", "Turkije", "Ankara"),
    ("sa", "Saoedi-Arabië", "Riyad"), ("ae", "Verenigde Arabische Emiraten", "Abu Dhabi"), ("eg", "Egypte", "Caïro"),
    ("ma", "Marokko", "Rabat"), ("dz", "Algerije", "Algiers"), ("tn", "Tunesië", "Tunis"), ("sn", "Senegal", "Dakar"),
    ("gh", "Ghana", "Accra"), ("ng", "Nigeria", "Abuja"), ("et", "Ethiopië", "Addis Abeba"), ("ke", "Kenia", "Nairobi"),
    ("za", "Zuid-Afrika", None), ("au", "Australië", "Canberra"), ("nz", "Nieuw-Zeeland", "Wellington"),
]
VLAG_CODES = sorted({c for c, _, _ in EUROPA + WERELD})

# ---------- teksten van het spel ----------
SPEL_T = dict(
    start_kop="Klaar? Kies wat je wilt oefenen",
    kies_tafels="Welke tafels?",
    kies_set="Wat wil je oefenen?",
    kies_aantal="Hoeveel vragen?",
    vragen="{n} vragen",
    start="Start",
    vraag_van="Vraag {i} van {n}",
    score="{n} goed",
    jouw_antwoord="Jouw antwoord",
    wissen="Wissen",
    ok="Klaar",
    goed="Goed zo!",
    fout="Bijna! Het goede antwoord is {goed}.",
    tik_vraag="Tik op {naam}",
    punt_vraag="Welke plaats zie je op de kaart?",
    landkaart="Landkaart",
    vlag_alt="Vlag",
    uitslag="{g} van de {n} goed",
    top="Top gedaan!",
    goed_bezig="Goed bezig!",
    oefenen="Nog even oefenen, dan lukt het.",
    tijd="Je deed er {t} over.",
    fouten_kop="Deze gingen nog mis",
    jij="jij zei {a}",
    opnieuw="Nog een keer",
    fouten_oefenen="Oefen alleen je fouten",
    ander="Iets anders kiezen",
    app="In de Nestmundo-app oefent je kind elke dag een beetje, op zijn eigen niveau, en verdient het er speeltijd mee.",
)

NOSCRIPT = '<noscript><p class="oefen-noscript zacht">Zet JavaScript aan om te oefenen. Er wordt niets bijgehouden en er komt geen reclame.</p></noscript>'


def spel(config, kaarten=None):
    config = dict(config, t=SPEL_T)
    extra = ""
    if kaarten:
        alle = json.loads(KAARTEN_BESTAND.read_text(encoding="utf-8"))
        config["kaarten"] = True
        extra = ('<script type="application/json" id="oefen-kaarten">'
                 + json.dumps({k: alle[k] for k in kaarten}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
                 + "</script>")
    return (f'<section class="sectie kort oefen-sectie" id="oefenen"><div class="wrap">'
            f'<div class="oefen" data-oefen="{e(json.dumps(config, ensure_ascii=False, separators=(",", ":")))}">{NOSCRIPT}</div>'
            f'{extra}</div></section>')


def leerhulp_ld(naam, omschrijving, pad, leeftijd):
    return [{"@context": "https://schema.org", "@type": "LearningResource", "name": naam, "description": omschrijving,
             "url": "https://www.nestmundo.com/" + pad, "inLanguage": "nl", "isAccessibleForFree": True,
             "learningResourceType": "Quiz", "educationalLevel": "Basisonderwijs", "typicalAgeRange": leeftijd,
             "publisher": {"@type": "Organization", "name": "Nestmundo", "url": "https://www.nestmundo.com/"}}]


WIJ_OEFENEN = dict(h="Zo werkt oefenen in Nestmundo", lijst=[
    "Elke dag een paar minuten, op het niveau van je kind. Gaat het goed, dan wordt het moeilijker. Gaat het mis, dan komt die som of dat land vaker terug.",
    "Wie oefent, verdient stickers voor het stickerboek. Een vol stickerboek levert extra speeltijd op.",
    "Rekenen, taal, topografie, Spaans en Engels, voor kinderen van 3 tot 12 jaar.",
    "Geen reclame, niets te koop, en het werkt ook zonder internet.",
], eerlijk="Deze oefenpagina is gratis en zonder account. We houden niets bij van wat je kind hier doet.")

PAGINAS = {}

# ---------- tafels ----------
TIPS = {
    1: ["Elk getal keer 1 blijft gewoon zichzelf: 1 × 8 = 8.",
        "Omdraaien mag altijd: 1 × 6 is hetzelfde als 6 × 1. Zo ken je meteen een stukje van alle andere tafels."],
    2: ["Keer 2 is verdubbelen: 2 × 7 is 7 + 7 = 14.",
        "De uitkomsten zijn altijd even getallen: ze eindigen op 0, 2, 4, 6 of 8."],
    3: ["Tel steeds 3 verder: 3, 6, 9, 12, 15 ...",
        "Handig trucje: tel de cijfers van de uitkomst bij elkaar op, dan kom je altijd op 3, 6 of 9. Bij 24 is dat 2 + 4 = 6."],
    4: ["Keer 4 is twee keer verdubbelen: 4 × 6 is het dubbele van 2 × 6. Dus 12, en dan 24.",
        "Ken je de tafel van 2? Dan ken je de tafel van 4 eigenlijk al."],
    5: ["De uitkomst eindigt altijd op een 0 of een 5.",
        "Keer 5 is de helft van keer 10: 5 × 8 is de helft van 80, dus 40."],
    6: ["Neem de tafel van 5 en tel er nog één keer bij: 6 × 7 = 5 × 7 + 7 = 35 + 7 = 42.",
        "Bij een even getal eindigt de uitkomst op hetzelfde cijfer: 6 × 4 = 24, 6 × 6 = 36, 6 × 8 = 48."],
    7: ["Veel ken je al uit andere tafels: 3 × 7 is hetzelfde als 7 × 3. Echt nieuw zijn alleen 7 × 7 = 49 en 7 × 8 = 56.",
        "Ezelsbruggetje: 5, 6, 7, 8. Dus 56 = 7 × 8.",
        "Neem de tafel van 5 en tel er twee keer bij: 7 × 6 = 30 + 12 = 42."],
    8: ["Keer 8 is drie keer verdubbelen: 8 × 6 wordt 12, 24, 48.",
        "De uitkomsten zijn altijd even, en de laatste cijfers lopen terug: 8, 6, 4, 2, 0, en dan opnieuw."],
    9: ["Neem keer 10 en haal er één keer af: 9 × 6 = 60 − 6 = 54.",
        "Tel je de cijfers van de uitkomst op, dan kom je altijd op 9: 54 wordt 5 + 4 = 9.",
        "Vingertruc: steek tien vingers op en vouw bij 9 × 4 de vierde vinger om. Links staan 3 vingers, rechts 6: dat is 36."],
    10: ["Zet er een 0 achter: 10 × 7 = 70.",
         "De tafel van 10 is een goed ankerpunt: vanuit 10 × 7 = 70 reken je 9 × 7 en 5 × 7 snel uit."],
}


def tafel_lijst(n):
    return '<ul class="tafel-lijst">' + "".join(f"<li>{i} × {n} = {i * n}</li>" for i in range(1, 11)) + "</ul>"


def tafel_links(actief=None):
    return ('<div class="oefen-links">' + "".join(
        f'<a href="{"../" if actief else ""}tafel-van-{n}/"{" aria-current=page" if n == actief else ""}>Tafel van {n}</a>'
        for n in range(1, 11)) + "</div>")


PAGINAS["tafels-oefenen/"] = dict(
    lang="nl",
    titel="Tafels oefenen: gratis en zonder reclame, met korte toetsjes · Nestmundo",
    omschrijving="Tafels oefenen met korte toetsjes van 10 of 20 sommen. Kies zelf welke tafels, van 1 tot en met 10. Gratis, zonder account en zonder reclame. Werkt op tablet, telefoon en computer.",
    label="Gratis oefenen",
    kaart="Korte toetsjes van 10 of 20 sommen. Kies zelf welke tafels. Gratis, zonder account en zonder reclame.",
    h1="Tafels oefenen: kort, gratis en zonder reclame",
    lead="Kies de tafels die je wilt oefenen, kies 10 of 20 sommen, en begin. Een fout komt later in het toetsje nog een keer terug, zodat je hem echt leert. Aan het eind zie je wat al goed gaat en wat nog wat oefening nodig heeft.",
    spel=spel(dict(soort="tafels", sets=[dict(id="tafels", naam="Tafels")], tafels=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], aantal=10)),
    ld=leerhulp_ld("Tafels oefenen", "Korte toetsjes met de tafels van 1 tot en met 10.", "tafels-oefenen/", "6-10"),
    film=None,
    blokken=[
        dict(h="Elke tafel apart oefenen", p=[
            "Wil je je op één tafel richten? Op elke pagina staat de tafel op een rij, met trucjes om hem te onthouden en een toetsje met alleen die tafel.",
        ], html=tafel_links()),
        dict(h="In welke volgorde leer je de tafels?", p=[
            "Op de meeste basisscholen beginnen kinderen in groep 4 met de tafels, en in groep 5 moeten ze ze vlot kennen. Begin met de makkelijke tafels: 1, 2, 5 en 10. Daarna 3 en 4, en tot slot 6, 7, 8 en 9.",
            "Elke tafel die je kent, maakt de volgende makkelijker. Wie weet dat 3 × 7 = 21, weet ook dat 7 × 3 = 21. Zo blijven er van de honderd sommen steeds minder echt nieuwe over.",
        ]),
        dict(h="Tips om de tafels te oefenen", lijst=[
            "Liever elke dag vijf minuten dan één keer per week een uur.",
            "Oefen eerst zonder tijdsdruk. Snelheid komt vanzelf als je de sommen kent.",
            "Zeg de sommen hardop, of zing ze. Dat blijft beter hangen.",
            "Oefen vooral de sommen die nog misgaan. Daar is de knop \"Oefen alleen je fouten\" voor.",
        ]),
    ],
    wij=WIJ_OEFENEN,
    vragen=[
        ("Vanaf welke leeftijd oefen je de tafels?",
         "De meeste kinderen beginnen in groep 4, rond 7 jaar. In groep 5 (8 jaar) leren ze ze uit hun hoofd. Kinderen die sneller willen, kunnen eerder beginnen met de tafels van 1, 2, 5 en 10."),
        ("Moet mijn kind hier een account voor maken?",
         "Nee. Je opent de pagina en begint. Er wordt niets bijgehouden en er komt geen reclame."),
        ("Werkt het ook op een tablet?",
         "Ja. Er staan grote cijfertoetsen in beeld, dus je kind hoeft geen toetsenbord te gebruiken. Op de computer kun je ook gewoon typen en op Enter drukken."),
        ("Werkt het zonder internet?",
         "Is de pagina eenmaal geladen, dan kun je zonder internet blijven oefenen. Alles draait op je eigen toestel."),
    ],
    verder=[("topografie-oefenen/", "Topografie oefenen"), ("klusjes-en-zakgeld/", "Zakgeld per leeftijd")],
)

for n in range(1, 11):
    tips = TIPS[n]
    PAGINAS[f"tafels-oefenen/tafel-van-{n}/"] = dict(
        lang="nl",
        titel=f"Tafel van {n} oefenen: met trucjes en een gratis toetsje · Nestmundo",
        omschrijving=f"De tafel van {n} oefenen met een kort toetsje van 10 of 20 sommen. Met de hele tafel van {n} op een rij en trucjes om hem te onthouden. Gratis en zonder reclame.",
        label=f"Tafel van {n}",
        kaart=None,
        h1=f"De tafel van {n} oefenen",
        lead=f"Hoe goed ken jij de tafel van {n}? Doe het toetsje van 10 of 20 sommen. Lukt het al? Kies er dan andere tafels bij.",
        spel=spel(dict(soort="tafels", sets=[dict(id="tafels", naam="Tafels")], tafels=[n], aantal=10)),
        ld=leerhulp_ld(f"Tafel van {n} oefenen", f"Kort toetsje met de tafel van {n}.", f"tafels-oefenen/tafel-van-{n}/", "6-10"),
        film=None,
        blokken=[
            dict(h=f"De tafel van {n} op een rij", html=tafel_lijst(n)),
            dict(h=f"Zo onthoud je de tafel van {n}", lijst=tips),
            dict(h="Andere tafels oefenen", html=tafel_links(n)
                 + '<p class="zacht" style="margin-top:14px"><a href="../">Alle tafels door elkaar oefenen</a></p>'),
        ],
        wij=WIJ_OEFENEN,
        vragen=[],
        verder=[("tafels-oefenen/", "Alle tafels oefenen"), ("topografie-oefenen/", "Topografie oefenen")],
    )

# ---------- topografie ----------
def _kaartsets():
    k = json.loads(KAARTEN_BESTAND.read_text(encoding="utf-8"))
    gebieden = lambda kid: [dict(id=g["id"], naam=g["naam"]) for g in k[kid]["gebieden"] if g.get("vraag") is not False]
    punten = lambda kid: [dict(naam=p["naam"], x=p["x"], y=p["y"]) for p in k[kid]["punten"]]
    return [
        dict(id="provincies", naam="Provincies van Nederland", type="tik", kaart="KAART_NL", items=gebieden("KAART_NL")),
        dict(id="steden-nl", naam="Steden in Nederland", type="punt", kaart="KAART_NL", items=punten("KAART_NL")),
        dict(id="europa", naam="Landen van Europa", type="tik", kaart="KAART_EUROPA", items=gebieden("KAART_EUROPA")),
        dict(id="werelddelen", naam="Werelddelen", type="tik", kaart="KAART_WERELD", items=gebieden("KAART_WERELD")),
        dict(id="spanje", naam="Regio's van Spanje", type="tik", kaart="KAART_ES", items=gebieden("KAART_ES")),
        dict(id="steden-es", naam="Steden in Spanje", type="punt", kaart="KAART_ES", items=punten("KAART_ES")),
        dict(id="duitsland", naam="Deelstaten van Duitsland", type="tik", kaart="KAART_DE", items=gebieden("KAART_DE")),
    ]


if KAARTEN_BESTAND.exists():
    PAGINAS["topografie-oefenen/"] = dict(
        lang="nl",
        titel="Topografie oefenen: provincies, Europa en werelddelen, gratis · Nestmundo",
        omschrijving="Topografie oefenen op de kaart: de provincies en steden van Nederland, de landen van Europa, de werelddelen en Spanje. Korte toetsjes van 10 of 20 vragen, gratis en zonder reclame.",
        label="Gratis oefenen",
        kaart="Provincies, steden, de landen van Europa en de werelddelen. Tik op de kaart, in toetsjes van 10 of 20 vragen.",
        h1="Topografie oefenen op de kaart",
        lead="Waar ligt Gelderland? En waar ligt Polen? Kies wat je wilt oefenen en tik het goede gebied aan op de kaart. Bij een fout zie je meteen waar het wel ligt, en later in het toetsje komt die vraag nog een keer terug.",
        spel=spel(dict(soort="kaart", sets=_kaartsets(), aantal=10),
                  kaarten=["KAART_NL", "KAART_EUROPA", "KAART_WERELD", "KAART_ES", "KAART_DE"]),
        ld=leerhulp_ld("Topografie oefenen", "Toetsjes op de kaart: provincies en steden van Nederland, landen van Europa, werelddelen en Spanje.", "topografie-oefenen/", "7-12"),
        film=None,
        blokken=[
            dict(h="Wat leer je wanneer?", p=["Topografie begint op de meeste basisscholen in groep 5 of 6. Zo ongeveer is de volgorde:"], tabel=[
                ("Groep 5", "De provincies van Nederland en hun hoofdsteden, de grote steden en rivieren"),
                ("Groep 6", "Meer steden in Nederland, en de landen rond Nederland"),
                ("Groep 7", "De landen en hoofdsteden van Europa"),
                ("Groep 8", "De werelddelen, de oceanen en de grote landen van de wereld"),
            ], na=["Elke school en elke methode doet het net iets anders. Kijk in het huiswerk van je kind welke plaatsen er in het volgende proefwerk zitten."]),
            dict(h="Tips om topografie te leren", lijst=[
                "Oefen in kleine stukjes: eerst de provincies in het noorden, dan het midden, dan het zuiden.",
                "Zoek een verhaal of vorm: Italië is een laars, Friesland ligt bovenaan met de eilanden ervoor.",
                "Kijk samen op de kaart als jullie op vakantie gaan of iets op het nieuws zien. Plaatsen waar je een herinnering aan hebt, onthoud je beter.",
                "Doe liever elke dag één toetsje van 10 vragen dan de avond voor het proefwerk alles tegelijk.",
            ]),
            dict(h="Gaan jullie verhuizen naar het buitenland?", p=[
                "Dan is topografie ineens heel echt. Met de regio's en steden van Spanje en de deelstaten van Duitsland ontdekt je kind alvast waar jullie straks wonen. Ook handig om te laten zien waar opa en oma wonen.",
            ]),
        ],
        wij=WIJ_OEFENEN,
        vragen=[
            ("Is dit oefenen gratis?", "Ja, helemaal. Zonder account, zonder reclame, en er wordt niets bijgehouden."),
            ("Werkt het ook op een tablet?", "Ja. Je kind tikt gewoon op de kaart. Op een tablet is de kaart lekker groot."),
            ("Kan ik ook de hoofdsteden van Europa oefenen?", "Ja, daar is een aparte hoofdstedenquiz voor. En wie de vlaggen wil leren, kan de vlaggenquiz doen."),
        ],
        verder=[("vlaggen-quiz/", "Vlaggenquiz: Europa en de wereld"), ("hoofdsteden-quiz/", "Hoofdstedenquiz"), ("tafels-oefenen/", "Tafels oefenen")],
    )


# ---------- vlaggen en hoofdsteden ----------
def _vlaggen(lijst):
    return [dict(beeld="/assets/vlaggen/" + c + ".svg", vraag="Van welk land is deze vlag?", goed=n) for c, n, _ in lijst]


def _hoofdsteden(lijst):
    return [dict(vraag=f"Wat is de hoofdstad van {n}?", goed=h) for _, n, h in lijst if h]


PAGINAS["vlaggen-quiz/"] = dict(
    lang="nl",
    titel="Vlaggenquiz: vlaggen van Europa en de wereld raden · Nestmundo",
    omschrijving="Vlaggenquiz voor kinderen en volwassenen: herken de vlaggen van Europa en de wereld in korte rondes van 10 of 20 vragen. Gratis, zonder account en zonder reclame.",
    label="Gratis oefenen",
    kaart="Herken jij de vlag van Portugal, Japan of Kenia? Korte rondes met vlaggen van Europa en de wereld.",
    h1="Vlaggenquiz: van welk land is deze vlag?",
    lead="Kies Europa, de wereld of alles door elkaar. Je ziet een vlag en kiest uit vier landen. Een fout komt later in de ronde nog een keer terug, zodat je hem onthoudt.",
    spel=spel(dict(soort="keuze", aantal=10, sets=[
        dict(id="europa", naam="Vlaggen van Europa", type="keuze", items=_vlaggen(EUROPA)),
        dict(id="wereld", naam="Vlaggen van de wereld", type="keuze", items=_vlaggen(WERELD)),
        dict(id="alles", naam="Alles door elkaar", type="keuze", items=_vlaggen(EUROPA + WERELD)),
    ])),
    ld=leerhulp_ld("Vlaggenquiz", "Herken de vlaggen van Europa en de wereld.", "vlaggen-quiz/", "6-99"),
    film=None,
    blokken=[
        dict(h="Vlaggen die vaak door elkaar lopen", lijst=[
            "Nederland en Luxemburg: allebei rood, wit en blauw. Bij Luxemburg is het blauw lichter.",
            "Roemenië en Tsjaad: bijna precies hetzelfde. Tsjaad zit daarom niet in deze quiz, Roemenië wel.",
            "Ierland en Italië: allebei groen, wit en een derde kleur. Ierland eindigt met oranje, Italië met rood.",
            "Indonesië en Monaco: allebei rood boven en wit onder. Polen is precies andersom: wit boven, rood onder.",
            "Noorwegen, Zweden, Denemarken, Finland en IJsland hebben allemaal een kruis dat naar links is geschoven: het Scandinavische kruis.",
        ]),
        dict(h="Leuk om samen te doen", p=[
            "Een vlaggenquiz is ook leuk voor de hele familie. Doe om de beurt een ronde en kijk wie de meeste goed heeft. Of oefen de vlaggen van de landen waar jullie op vakantie gaan.",
        ]),
    ],
    wij=WIJ_OEFENEN,
    vragen=[
        ("Hoeveel vlaggen zitten in de quiz?",
         f"{len(EUROPA)} vlaggen van Europa en {len(WERELD)} van de rest van de wereld. Elke ronde kiest er 10 of 20 uit."),
        ("Is de vlaggenquiz gratis?", "Ja. Zonder account, zonder reclame, en er wordt niets bijgehouden."),
    ],
    verder=[("hoofdsteden-quiz/", "Hoofdstedenquiz"), ("topografie-oefenen/", "Topografie oefenen")],
)

PAGINAS["hoofdsteden-quiz/"] = dict(
    lang="nl",
    titel="Hoofdstedenquiz: hoofdsteden van Europa en de wereld oefenen · Nestmundo",
    omschrijving="Oefen de hoofdsteden van Europa en de wereld in korte rondes van 10 of 20 vragen. Handig voor topografie in groep 7 en 8. Gratis en zonder reclame.",
    label="Gratis oefenen",
    kaart="Wat is de hoofdstad van Polen? Oefen de hoofdsteden van Europa en de wereld, handig voor groep 7 en 8.",
    h1="Hoofdstedenquiz: ken jij de hoofdsteden?",
    lead="Kies Europa of de wereld, en kies bij elke vraag uit vier steden. Wat je fout hebt, komt later in de ronde nog een keer terug.",
    spel=spel(dict(soort="keuze", aantal=10, sets=[
        dict(id="europa", naam="Hoofdsteden van Europa", type="keuze", items=_hoofdsteden(EUROPA)),
        dict(id="wereld", naam="Hoofdsteden van de wereld", type="keuze", items=_hoofdsteden(WERELD)),
    ])),
    ld=leerhulp_ld("Hoofdstedenquiz", "Oefen de hoofdsteden van Europa en de wereld.", "hoofdsteden-quiz/", "9-99"),
    film=None,
    blokken=[
        dict(h="Hoofdsteden die vaak fout gaan", lijst=[
            "Zwitserland: niet Zürich of Genève, maar Bern.",
            "Turkije: niet Istanbul, maar Ankara.",
            "Australië: niet Sydney, maar Canberra.",
            "Canada: niet Toronto, maar Ottawa.",
            "Nederland: de hoofdstad is Amsterdam, maar de regering zit in Den Haag.",
        ]),
        dict(h="Tip: koppel de stad aan een beeld", p=[
            "Een rijtje namen blijft slecht hangen. Een plaatje wel: de Eiffeltoren bij Parijs, het Colosseum bij Rome. Zoek bij moeilijke hoofdsteden samen één foto op, dan onthoudt je kind ze veel beter.",
        ]),
    ],
    wij=WIJ_OEFENEN,
    vragen=[
        ("Welke hoofdsteden moet mijn kind kennen?",
         "Dat verschilt per school. Meestal komen in groep 7 de hoofdsteden van Europa aan bod en in groep 8 een aantal grote landen in de rest van de wereld."),
        ("Is de hoofdstedenquiz gratis?", "Ja. Zonder account, zonder reclame, en er wordt niets bijgehouden."),
    ],
    verder=[("vlaggen-quiz/", "Vlaggenquiz"), ("topografie-oefenen/", "Topografie oefenen")],
)


# ---------- kaarten en vlaggen (eenmalig, niet bij elke bouw) ----------
def maak_kaarten(app):
    app = Path(app)
    nl = json.loads((app / "src/taal/nl.json").read_text(encoding="utf-8"))["teksten"]
    uit = {}
    for f in ["src/pages/kind/vakken/kaartdata.ts", "src/pages/kind/vakken/kaartdata_de_gb.ts"]:
        for m in re.finditer(r"export const (KAART_\w+): Kaart = (\{.*\});", (app / f).read_text(encoding="utf-8")):
            def naam(x):
                if x.group(1) not in nl:
                    sys.exit(f"ontbreekt in taalpakket: {x.group(1)}")
                return json.dumps(nl[x.group(1)], ensure_ascii=False)
            uit[m.group(1)] = json.loads(re.sub(r'ui\("([^"]+)"\)', naam, m.group(2)))
    KAARTEN_BESTAND.write_text(json.dumps(uit, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("geschreven:", KAARTEN_BESTAND.name)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--kaarten":
        maak_kaarten(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "--vlaggen":
        import shutil
        doel = HIER.parent / "assets" / "vlaggen"
        doel.mkdir(parents=True, exist_ok=True)
        for c in VLAG_CODES:
            shutil.copy(Path(sys.argv[2]) / f"{c}.svg", doel / f"{c}.svg")
        print(len(VLAG_CODES), "vlaggen gekopieerd")
    else:
        print(__doc__)
