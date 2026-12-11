"""Pagina voor testgezinnen: gratis meedoen in ruil voor feedback.

Wordt aangeroepen vanuit bouw.py. Alleen in het Nederlands: we zoeken eerst Nederlandse gezinnen in (of op weg naar) Spanje.
De pagina staat niet in het menu; je deelt de link in Facebook- en WhatsApp-groepen en na gesprekken.
Aanmeldingen gaan naar de tabel testgezinnen (supabase/testgezinnen.sql). Zolang die er nog niet is,
komt een aanmelding als founder-gezin op de gewone wachtlijst, zodat er niets verloren gaat.

Privacy: we vragen geen namen of geboortedata van kinderen, alleen leeftijdsgroepen, en de regio in plaats van een adres.
"""
import json

PAD = "testgezin/"
AANTAL = 20

TEKST = dict(
    titel="Word testgezin: gratis meedoen en meebouwen · Nestmundo",
    omschrijving=f"Nestmundo zoekt {AANTAL} gezinnen met kinderen die naar Spanje verhuisd zijn of dat van plan zijn. Je gebruikt de app een paar maanden gratis en vertelt ons wat beter kan.",
    label=f"Gezocht: {AANTAL} testgezinnen",
    h1="Bouw mee aan Nestmundo. Gratis, als testgezin.",
    lead=f"We zoeken {AANTAL} gezinnen met kinderen die naar Spanje verhuisd zijn, of dat van plan zijn. Jullie gebruiken de app een paar maanden gratis. Wij horen wat werkt, wat mist en wat jullie echt bezighoudt.",
    krijg_h="Wat je krijgt",
    krijg=["Nestmundo gratis voor het hele gezin, de hele testperiode (minstens 3 maanden)",
           "Leren en spelletjes voor de kinderen, zonder reclame en ook offline",
           "Directe invloed: wat jullie missen, bouwen we als eerste",
           "Na de test kun je stoppen. Je zit nergens aan vast en betaalt niets."],
    vraag_h="Wat we van je vragen",
    vraag=["Gebruik de app met je kinderen, zoals het in jullie week past",
           "Eén keer per maand een kort gesprek van een half uur, bij een kop koffie of via videobellen",
           "Eerlijke feedback. Kritiek helpt ons het meest."],
    voor_h="Voor wie",
    voor=["Gezinnen met kinderen van 3 tot 12 jaar",
          "Die al in Spanje wonen, of de komende tijd naar Spanje verhuizen",
          "Met een tablet of telefoon (Android of iPad) die de kinderen mogen gebruiken"],
    form_kop="Aanmelden als testgezin",
    f_voornaam="Voornaam (mag leeg)",
    f_email="E-mailadres",
    f_fase="Waar staan jullie nu?",
    f_fase_opties=[("", "Kies…"), ("nog-in-nl", "We wonen nog in Nederland en gaan verhuizen"),
                   ("korter-dan-1-jaar", "We wonen korter dan een jaar in Spanje"),
                   ("langer-dan-1-jaar", "We wonen langer dan een jaar in Spanje"),
                   ("anders", "Anders")],
    f_regio="In welke regio (ongeveer)?",
    f_regio_opties=[("", "Weet ik nog niet"), ("Costa Blanca", "Costa Blanca (Alicante)"),
                    ("Valencia", "Valencia en omgeving"), ("Costa del Sol", "Costa del Sol (Málaga)"),
                    ("Andalusië overig", "Andalusië, ergens anders"), ("Murcia", "Murcia en Costa Cálida"),
                    ("Catalonië", "Barcelona en Catalonië"), ("Madrid", "Madrid"),
                    ("Canarische Eilanden", "Canarische Eilanden"), ("Balearen", "Mallorca, Ibiza of Menorca"),
                    ("Anders", "Ergens anders in Spanje")],
    f_leeftijd="Hoe oud zijn de kinderen? (alles aanvinken wat klopt)",
    f_leeftijd_opties=[("0-2", "0 tot 2 jaar"), ("3-5", "3 tot 5 jaar"), ("6-7", "6 of 7 jaar"),
                       ("8-9", "8 of 9 jaar"), ("10-12", "10 tot 12 jaar"), ("13+", "13 jaar of ouder")],
    f_zorg="Wat is op dit moment jullie grootste zorg of uitdaging?",
    f_zorg_hint="Bijvoorbeeld de taal, school, schermtijd, heimwee of al het regelwerk. Noem liever geen namen.",
    f_gesprek="Ik vind het goed als een medewerker van Nestmundo me mailt om een eerste gesprek te plannen",
    f_ok="Ja, Nestmundo mag mijn gegevens bewaren en me mailen over de test. Afmelden kan altijd.",
    f_knop="Aanmelden als testgezin",
    f_privacy="We vragen geen namen of geboortedata van je kinderen. We gebruiken je gegevens alleen voor de test, delen ze met niemand en bewaren ze in de EU. Na de test verwijderen we ze, tenzij je zelf wilt blijven.",
    teksten=dict(ok="Bedankt! Je aanmelding is binnen. We nemen binnen een week contact met je op.",
                 dubbel="Dit e-mailadres is al aangemeld. We nemen snel contact op!",
                 fout="Dat lukte niet. Probeer het straks nog eens, of mail ons.",
                 nietActief="Aanmelden is binnenkort mogelijk. Kom over een paar dagen terug.",
                 vol="Kies ten minste één leeftijdsgroep."),
    noot="Nestmundo is in ontwikkeling. Tijdens de test kan er nog weleens iets niet werken; juist dat willen we horen.",
)


def bouw(g):
    e, T, SITE = g["e"], g["T"], g["SITE"]
    LOGO, LOGO_LICHT, PRIVACY = g["LOGO"], g["LOGO_LICHT"], g["PRIVACY"]
    t, v = T["nl"], TEKST
    p = "../"

    def opties(lijst):
        return "".join(f'<option value="{e(a)}">{e(b)}</option>' for a, b in lijst)

    def lijst(items):
        return '<ul class="vinkjes">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"

    leeftijden = "".join(
        f'<label><input type="checkbox" name="leeftijden" value="{e(a)}"><span>{e(b)}</span></label>'
        for a, b in v["f_leeftijd_opties"])
    teksten = json.dumps(v["teksten"], ensure_ascii=False)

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
<meta property="og:url" content="{SITE}{PAD}">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=inter:400,500,600,700,800&display=swap">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="privacy testgezin">
<header class="top"><div class="balk">
<a class="logo" href="{p}">{LOGO_LICHT}</a>
<nav class="menu"><a href="{p}">Terug naar de homepage</a></nav>
<a class="btn klein-btn" href="#aanmelden">Meld je aan</a>
</div></header>
<main>
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["h1"])}</h1>
<p class="lead">{e(v["lead"])}</p>
<div class="knoppen"><a class="btn groot" href="#aanmelden">Meld je aan als testgezin</a></div>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="pblok groen reveal"><h2>{e(v["krijg_h"])}</h2>{lijst(v["krijg"])}</div>
<div class="pblok reveal"><h2>{e(v["vraag_h"])}</h2>{lijst(v["vraag"])}</div>
<div class="pblok reveal"><h2>{e(v["voor_h"])}</h2>{lijst(v["voor"])}</div>
</div></section>

<section class="sectie" id="aanmelden"><div class="wrap smal">
<form class="wl los" id="testgezin-form" novalidate>
<p class="formkop">{e(v["form_kop"])}</p>
<div class="rij2">
<div class="veld"><label for="t-voornaam">{e(v["f_voornaam"])}</label><input type="text" id="t-voornaam" name="voornaam" maxlength="80" autocomplete="given-name"></div>
<div class="veld"><label for="t-email">{e(v["f_email"])}</label><input type="email" id="t-email" name="email" required maxlength="254" autocomplete="email"></div>
</div>
<div class="rij2">
<div class="veld"><label for="t-fase">{e(v["f_fase"])}</label><select id="t-fase" name="fase" required>{opties(v["f_fase_opties"])}</select></div>
<div class="veld"><label for="t-regio">{e(v["f_regio"])}</label><select id="t-regio" name="regio">{opties(v["f_regio_opties"])}</select></div>
</div>
<fieldset class="veld"><legend>{e(v["f_leeftijd"])}</legend><div class="keuze vinkvakjes">{leeftijden}</div></fieldset>
<div class="veld"><label for="t-zorg">{e(v["f_zorg"])}</label><textarea id="t-zorg" name="zorg" rows="4" maxlength="600" aria-describedby="t-zorg-hint"></textarea><p class="klein hint" id="t-zorg-hint">{e(v["f_zorg_hint"])}</p></div>
<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="veld vink"><input type="checkbox" id="t-gesprek" name="gesprek" value="ja" checked><label for="t-gesprek">{e(v["f_gesprek"])}</label></div>
<div class="veld vink"><input type="checkbox" id="t-ok" name="toestemming" value="ja" required><label for="t-ok">{e(v["f_ok"])}</label></div>
<button class="btn groot" type="submit">{e(v["f_knop"])}</button>
<div class="melding" id="testgezin-melding" role="status" aria-live="polite"></div>
<p class="klein" style="margin:14px 0 0">{e(v["f_privacy"])} <a href="{p}privacy/">{e(PRIVACY["nl"]["menu"])}</a></p>
</form>
<p class="gratis">{e(v["noot"])}</p>
</div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · <a href="{p}privacy/">{e(PRIVACY["nl"]["menu"])}</a></span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script type="application/json" id="testgezin-teksten">{teksten}</script>
<script src="{p}assets/config.js"></script>
<script src="{p}assets/testgezin.js"></script>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""
    return {PAD + "index.html": html}
