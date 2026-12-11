"""Over ons: het verhaal van het gezin achter Nestmundo. Alleen in het Nederlands.

Wordt aangeroepen vanuit bouw.py. Tekst gebaseerd op Frans' eigen woorden (december 2026).
Bewust geen foto; voornamen mogen wel (afgesproken met Frans).
"""

PAD = "over-ons/"

T = dict(
    titel="Over ons: het gezin achter Nestmundo · Nestmundo",
    omschrijving="Frans en Samantha verhuisden met Sven en Zoë naar Spanje. Ze zochten een app voor leren, spelen en schermtijd die bij hun gezin paste, en bouwden die uiteindelijk zelf.",
    label="Over ons",
    h1="Een gezin dat zelf verhuisde. En zelf ging bouwen.",
    lead="Wij zijn Frans en Samantha, ouders van Sven en Zoë. Nestmundo begon niet als bedrijf, maar als iets wat we voor onszelf nodig hadden.",
    blokken=[
        dict(h="Met de camper op zoek naar een nieuw thuis", p=[
            "Toen we besloten te verhuizen, waren Sven 6 en Zoë 2 jaar oud. Spanje of Portugal: het lag allebei nog open. Dus stapten we in de camper en gingen we op pad.",
            "Vanaf Valencia zijn we langzaam gaan voelen wat bij ons paste. Uiteindelijk kwamen we uit in een klein dorp in de omgeving van Málaga. Daar zijn we heel blij.",
        ]),
        dict(h="Waar we tegenaan liepen", lijst=[
            "Schermtijd. We vinden een tablet best nuttig om van te leren, maar niet urenlang achter elkaar. En vaak wisten we niet eens wat de kinderen precies zagen.",
            "School in een nieuwe taal. Sven was in Nederland net lekker bezig met lezen en rekenen, en moest dat ineens in het Spaans doen. Dat was zwaar voor hem. Zoë liep er juist moeiteloos in mee.",
            "Spaans leren, ook voor onszelf. We probeerden een bekende taalapp, maar na een tijdje kwamen we niet verder. En het draaide steeds meer om punten en ranglijsten in plaats van om leren.",
            "Inspiratie. Wat is hier te doen met kinderen? Waar is een speeltuin, een zwembad, een leuk uitje? Alles was nieuw, en alles in een andere taal.",
        ]),
        dict(h="Hoe Nestmundo begon", p=[
            "Het begon klein: een paar oefeningen om Sven te helpen met lezen, en daarna met rekenen. Daarna vroegen we ons af wat er al bestond. We bekeken veel apps, en steeds miste er iets.",
            "Dus bouwden we het zelf verder. Leren met plezier, spelletjes zonder reclame, en een speeltijdklok die wij als ouders instellen. Plus iets waar we zelf erg blij van worden: videobellen met opa, oma en vrienden in Nederland, en tegelijk samen een spelletje spelen.",
        ]),
        dict(h="Nu voor meer gezinnen", p=[
            "Toen we er met andere ouders over praatten, merkten we dat we lang niet de enigen zijn die hier tegenaan lopen. Daarom maken we Nestmundo nu ook voor andere gezinnen die verhuizen, of al verhuisd zijn.",
            "We bouwen het samen met die gezinnen. Wil je meedenken? Word dan een van onze testgezinnen.",
        ]),
    ],
    ondertekening="Frans, Samantha, Sven en Zoë",
)


def bouw(g):
    e, T_, SITE = g["e"], g["T"], g["SITE"]
    LOGO, LOGO_LICHT, PRIVACY = g["LOGO"], g["LOGO_LICHT"], g["PRIVACY"]
    t, v, p = T_["nl"], T, "../"
    blokken = ""
    for b in v["blokken"]:
        inhoud = "".join(f'<p class="zacht">{e(x)}</p>' for x in b.get("p", []))
        if b.get("lijst"):
            inhoud += '<ul class="vinkjes grijs">' + "".join(f"<li>{e(x)}</li>" for x in b["lijst"]) + "</ul>"
        blokken += f'<div class="pblok reveal"><h2>{e(b["h"])}</h2>{inhoud}</div>'
    html = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(v["titel"])}</title>
<meta name="description" content="{e(v["omschrijving"])}">
<link rel="canonical" href="{SITE}{PAD}">
<meta property="og:title" content="{e(v["titel"])}">
<meta property="og:description" content="{e(v["omschrijving"])}">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=inter:400,500,600,700,800&display=swap">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="privacy over-ons">
<header class="top"><div class="balk">
<a class="logo" href="{p}">{LOGO_LICHT}</a>
<nav class="menu"><a href="{p}">Terug naar de homepage</a></nav>
<a class="btn klein-btn" href="{p}testgezin/">Word testgezin</a>
</div></header>
<main>
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["h1"])}</h1>
<p class="lead">{e(v["lead"])}</p>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
{blokken}
<p class="gratis"><strong>{e(v["ondertekening"])}</strong></p>
<div class="knoppen" style="justify-content:center;display:flex;margin-top:18px"><a class="btn groot" href="{p}testgezin/">Word testgezin</a></div>
</div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · <a href="{p}privacy/">{e(PRIVACY["nl"]["menu"])}</a></span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""
    return {PAD + "index.html": html}
