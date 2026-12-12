"""Pagina voor werkgevers: Nestmundo als secundaire arbeidsvoorwaarde voor expatgezinnen, met offerteaanvraag.

Wordt aangeroepen vanuit bouw.py. In alle talen van de site (nl, en, es; Duits via tools/duits.py).
Staffels: tot 25 gezinnen €1.500 per jaar, tot 100 gezinnen €5.000 per jaar, meer dan 100 op aanvraag (excl. btw).
Aanvragen gaan naar de tabel werkgever_offertes in Supabase (migratie in Nestmundo.com-app) en zijn te zien in beheer.
Zolang die tabel er nog niet is, komt een aanvraag op de gewone wachtlijst (met 'werkgever' in bron), zodat er niets verloren gaat.

Privacy: we vragen alleen zakelijke contactgegevens. Geen gegevens van werknemers, gezinnen of kinderen.
"""
import json

PAD = {"nl": "werkgevers/", "en": "en/employers/", "es": "es/empresas/", "de": "de/arbeitgeber/"}

TEKST = {
    "nl": dict(
        menu="Voor werkgevers",
        titel="Nestmundo voor werkgevers: een sterke start voor je expatgezinnen · Nestmundo",
        omschrijving="Geef medewerkers die met hun gezin naar het buitenland verhuizen Nestmundo als arbeidsvoorwaarde. Leren, spelen en wennen voor het hele gezin. Vanaf €1.500 per jaar voor 25 gezinnen.",
        label="Voor werkgevers en HR",
        h1="Je haalt een collega binnen. Er verhuist een heel gezin mee.",
        lead="Een verhuizing naar het buitenland slaagt of mislukt vaak thuis: de kinderen kunnen niet mee op school, de partner voelt zich alleen, opa en oma zijn ver weg. Met Nestmundo geef je het hele gezin een goede start, als secundaire arbeidsvoorwaarde.",
        knop="Vraag een offerte aan",
        waarom_h="Waarom werkgevers Nestmundo aanbieden",
        waarom=["Gezinnen die zich thuis voelen, blijven langer. Een gezin dat niet went, is vaak de reden dat een uitzending vroeg stopt.",
                "Je medewerker is sneller met zijn hoofd bij het werk, omdat thuis de zorgen kleiner zijn.",
                "Een arbeidsvoorwaarde die opvalt bij werving: niet nog een vergoeding, maar echte hulp voor het gezin.",
                "Geen gedoe voor HR. Wij regelen de uitnodigingen, de hulp en de vragen van de gezinnen."],
        gezin_h="Wat elk gezin krijgt",
        gezin=["Het volledige Nestmundo-abonnement voor het hele gezin (2 ouders en 3 kinderen), een jaar lang",
               "Kinderen leren spelenderwijs de nieuwe taal, met beloningen, voorgelezen voor wie nog niet leest",
               "De eigen schoolstof en moedertaal bijhouden, zodat terugkeren later ook makkelijk gaat",
               "Spelletjes zonder reclame en zonder aankopen, ook offline",
               "Een verhuisplan stap voor stap, en hulp met vertalen voor de ouders bij de dokter, school en gemeente",
               "Videobellen en samen spelen met opa, oma en vrienden in het thuisland"],
        prijs_h="Wat het kost",
        prijs_sub="Eén prijs per jaar voor al je gezinnen samen. Je betaalt alleen voor het aantal gezinnen dat je kiest.",
        staffels=[dict(naam="Tot 25 gezinnen", prijs="€1.500", per="/jaar", tekst="Komt neer op €60 per gezin per jaar. Voor een kleine organisatie of een eerste groep.", uit=False),
                  dict(naam="Tot 100 gezinnen", prijs="€5.000", per="/jaar", tekst="Komt neer op €50 per gezin per jaar. Voor bedrijven die regelmatig mensen uit- of inzenden.", uit=True, tag="Meest gekozen"),
                  dict(naam="Meer dan 100 gezinnen", prijs="Op aanvraag", per="", tekst="Voor grote organisaties met veel expats. We maken een voorstel op maat.", uit=False)],
        prijs_noot="Prijzen per jaar, exclusief btw. Je krijgt één factuur per jaar. Een gezin dat vertrekt of terugkeert, geef je door; die plek gaat naar een volgend gezin.",
        hoe_h="Zo werkt het",
        hoe=[("Offerte aanvragen", "Vul het formulier hieronder in. We nemen binnen twee werkdagen contact op en sturen een offerte."),
             ("Gezinnen uitnodigen", "Je krijgt uitnodigingen om aan je medewerkers te geven. Zij kiezen zelf of ze die gebruiken."),
             ("Het gezin begint", "Het gezin maakt zijn eigen account. Wij helpen de ouders als ze vragen hebben.")],
        privacy_h="Privacy: wat je als werkgever wel en niet ziet",
        privacy=["Je ziet alleen hoeveel uitnodigingen er gebruikt zijn. Nooit wat een gezin of kind doet in de app.",
                 "Wij delen geen gegevens van je medewerkers of hun kinderen, met niemand, ook niet met jou.",
                 "Geen reclame, geen tracking, geen verkoop van gegevens. De gegevens staan in de EU."],
        land_h="Naar welke landen?",
        land_p="Nestmundo begint met gezinnen die naar Spanje verhuizen, vanuit Nederland, het Verenigd Koninkrijk en Duitsland. Gaan jullie gezinnen ergens anders heen? Vertel het ons in het formulier: we breiden uit, en werkgevers helpen bepalen welk land volgt.",
        form_kop="Offerte aanvragen",
        f_bedrijf="Organisatie", f_naam="Je naam", f_functie="Functie (mag leeg)", f_email="Zakelijk e-mailadres",
        f_telefoon="Telefoonnummer (mag leeg)",
        f_staffel="Om hoeveel gezinnen gaat het?",
        f_staffel_opties=[("", "Kies…"), ("tot-25", "Tot 25 gezinnen (€1.500 per jaar)"),
                          ("tot-100", "Tot 100 gezinnen (€5.000 per jaar)"), ("meer-100", "Meer dan 100 gezinnen")],
        f_aantal="Ongeveer hoeveel gezinnen per jaar? (mag leeg)",
        f_landen="Van en naar welke landen verhuizen ze? (mag leeg)",
        f_landen_hint="Bijvoorbeeld: van Nederland naar Spanje, of vanuit India naar Nederland.",
        f_bericht="Vraag of toelichting (mag leeg)",
        f_bericht_hint="Noem liever geen namen of gegevens van medewerkers.",
        f_ok="Ja, Nestmundo mag deze gegevens bewaren en me mailen of bellen over deze offerte.",
        f_knop="Offerte aanvragen",
        f_privacy="We gebruiken je gegevens alleen voor deze offerte, delen ze met niemand en bewaren ze in de EU. Wordt het niets, dan verwijderen we ze.",
        teksten=dict(ok="Bedankt! Je aanvraag is binnen. We nemen binnen twee werkdagen contact met je op.",
                     fout="Dat lukte niet. Probeer het straks nog eens.",
                     nietActief="Aanvragen kan binnenkort. Kom over een paar dagen terug."),
    ),
    "en": dict(
        menu="For employers",
        titel="Nestmundo for employers: a strong start for your expat families · Nestmundo",
        omschrijving="Offer Nestmundo as a benefit to employees who move abroad with their family. Learning, play and settling in for the whole family. From €1,500 a year for 25 families.",
        label="For employers and HR",
        h1="You hire one colleague. A whole family moves with them.",
        lead="A move abroad often succeeds or fails at home: the children can't keep up at school, the partner feels alone, grandma and grandpa are far away. With Nestmundo you give the whole family a good start, as an employee benefit.",
        knop="Request a quote",
        waarom_h="Why employers offer Nestmundo",
        waarom=["Families who feel at home stay longer. A family that doesn't settle is often why an assignment ends early.",
                "Your employee can focus on the job sooner, because there is less to worry about at home.",
                "A benefit that stands out when hiring: not another allowance, but real help for the family.",
                "No extra work for HR. We handle the invitations, the support and the families' questions."],
        gezin_h="What each family gets",
        gezin=["The full Nestmundo subscription for the whole family (2 parents and 3 children), for a year",
               "Children learn the new language through play, with rewards, read aloud for those who can't read yet",
               "Keeping up with their own school subjects and home language, so moving back later is easy too",
               "Games without ads and without purchases, also offline",
               "A step-by-step moving plan, and translation help for parents at the doctor, the school and the town hall",
               "Video calls and playing together with grandparents and friends back home"],
        prijs_h="What it costs",
        prijs_sub="One price per year for all your families together. You only pay for the number of families you choose.",
        staffels=[dict(naam="Up to 25 families", prijs="€1,500", per="/year", tekst="That is €60 per family per year. For a small organisation or a first group.", uit=False),
                  dict(naam="Up to 100 families", prijs="€5,000", per="/year", tekst="That is €50 per family per year. For companies that relocate people regularly.", uit=True, tag="Most popular"),
                  dict(naam="More than 100 families", prijs="On request", per="", tekst="For large organisations with many expats. We make a proposal that fits.", uit=False)],
        prijs_noot="Prices per year, excluding VAT. You receive one invoice a year. When a family leaves or returns, let us know; the place goes to the next family.",
        hoe_h="How it works",
        hoe=[("Request a quote", "Fill in the form below. We will contact you within two working days and send a quote."),
             ("Invite families", "You receive invitations to give to your employees. They decide for themselves whether to use them."),
             ("The family starts", "The family creates its own account. We help the parents if they have questions.")],
        privacy_h="Privacy: what you do and don't see as an employer",
        privacy=["You only see how many invitations have been used. Never what a family or child does in the app.",
                 "We share no data about your employees or their children with anyone, not even with you.",
                 "No ads, no tracking, no selling of data. The data is stored in the EU."],
        land_h="Which countries?",
        land_p="Nestmundo starts with families moving to Spain from the Netherlands, the United Kingdom and Germany. Are your families going somewhere else? Tell us in the form: we are expanding, and employers help decide which country comes next.",
        form_kop="Request a quote",
        f_bedrijf="Organisation", f_naam="Your name", f_functie="Job title (optional)", f_email="Work email address",
        f_telefoon="Phone number (optional)",
        f_staffel="How many families?",
        f_staffel_opties=[("", "Choose…"), ("tot-25", "Up to 25 families (€1,500 a year)"),
                          ("tot-100", "Up to 100 families (€5,000 a year)"), ("meer-100", "More than 100 families")],
        f_aantal="About how many families a year? (optional)",
        f_landen="From and to which countries do they move? (optional)",
        f_landen_hint="For example: from the Netherlands to Spain, or from India to the Netherlands.",
        f_bericht="Question or details (optional)",
        f_bericht_hint="Please don't include names or details of employees.",
        f_ok="Yes, Nestmundo may keep these details and email or call me about this quote.",
        f_knop="Request a quote",
        f_privacy="We only use your details for this quote, share them with no one and store them in the EU. If nothing comes of it, we delete them.",
        teksten=dict(ok="Thank you! Your request has arrived. We will contact you within two working days.",
                     fout="That didn't work. Please try again later.",
                     nietActief="Requests open soon. Please come back in a few days."),
    ),
    "es": dict(
        menu="Para empresas",
        titel="Nestmundo para empresas: un buen comienzo para tus familias expatriadas · Nestmundo",
        omschrijving="Ofrece Nestmundo como beneficio a los empleados que se mudan al extranjero con su familia. Aprender, jugar y adaptarse para toda la familia. Desde 1.500 € al año para 25 familias.",
        label="Para empresas y RR. HH.",
        h1="Contratas a una persona. Se muda toda una familia.",
        lead="Una mudanza al extranjero a menudo sale bien o mal en casa: los niños no siguen el ritmo en el colegio, la pareja se siente sola, los abuelos están lejos. Con Nestmundo das a toda la familia un buen comienzo, como beneficio para el empleado.",
        knop="Pide un presupuesto",
        waarom_h="Por qué las empresas ofrecen Nestmundo",
        waarom=["Las familias que se sienten en casa se quedan más tiempo. Una familia que no se adapta suele ser el motivo de que una asignación termine antes.",
                "Tu empleado se centra antes en el trabajo, porque en casa hay menos preocupaciones.",
                "Un beneficio que destaca al contratar: no otra compensación, sino ayuda real para la familia.",
                "Sin trabajo extra para RR. HH. Nosotros nos ocupamos de las invitaciones, la ayuda y las preguntas de las familias."],
        gezin_h="Qué recibe cada familia",
        gezin=["La suscripción completa de Nestmundo para toda la familia (2 padres y 3 hijos), durante un año",
               "Los niños aprenden el nuevo idioma jugando, con recompensas, y con lectura en voz alta para quien aún no lee",
               "Mantener sus propias materias del colegio y su lengua materna, para que volver más adelante también sea fácil",
               "Juegos sin anuncios y sin compras, también sin conexión",
               "Un plan de mudanza paso a paso, y ayuda para traducir para los padres en el médico, el colegio y el ayuntamiento",
               "Videollamadas y jugar juntos con los abuelos y amigos en el país de origen"],
        prijs_h="Cuánto cuesta",
        prijs_sub="Un precio al año para todas tus familias juntas. Solo pagas por el número de familias que elijas.",
        staffels=[dict(naam="Hasta 25 familias", prijs="1.500 €", per="/año", tekst="Son 60 € por familia al año. Para una organización pequeña o un primer grupo.", uit=False),
                  dict(naam="Hasta 100 familias", prijs="5.000 €", per="/año", tekst="Son 50 € por familia al año. Para empresas que trasladan personas con regularidad.", uit=True, tag="El más elegido"),
                  dict(naam="Más de 100 familias", prijs="A consultar", per="", tekst="Para grandes organizaciones con muchos expatriados. Hacemos una propuesta a medida.", uit=False)],
        prijs_noot="Precios por año, IVA no incluido. Recibes una factura al año. Si una familia se va o regresa, avísanos; la plaza pasa a otra familia.",
        hoe_h="Cómo funciona",
        hoe=[("Pide un presupuesto", "Rellena el formulario de abajo. Te contactamos en dos días laborables y te enviamos un presupuesto."),
             ("Invita a las familias", "Recibes invitaciones para dar a tus empleados. Ellos deciden si las usan."),
             ("La familia empieza", "La familia crea su propia cuenta. Ayudamos a los padres si tienen preguntas.")],
        privacy_h="Privacidad: qué ves y qué no ves como empresa",
        privacy=["Solo ves cuántas invitaciones se han usado. Nunca lo que hace una familia o un niño en la app.",
                 "No compartimos datos de tus empleados ni de sus hijos con nadie, tampoco contigo.",
                 "Sin anuncios, sin rastreo, sin venta de datos. Los datos se guardan en la UE."],
        land_h="¿A qué países?",
        land_p="Nestmundo empieza con familias que se mudan a España desde los Países Bajos, el Reino Unido y Alemania. ¿Tus familias van a otro sitio? Cuéntanoslo en el formulario: estamos ampliando, y las empresas nos ayudan a decidir qué país sigue.",
        form_kop="Pide un presupuesto",
        f_bedrijf="Organización", f_naam="Tu nombre", f_functie="Cargo (opcional)", f_email="Correo electrónico del trabajo",
        f_telefoon="Teléfono (opcional)",
        f_staffel="¿Cuántas familias?",
        f_staffel_opties=[("", "Elige…"), ("tot-25", "Hasta 25 familias (1.500 € al año)"),
                          ("tot-100", "Hasta 100 familias (5.000 € al año)"), ("meer-100", "Más de 100 familias")],
        f_aantal="¿Cuántas familias al año, más o menos? (opcional)",
        f_landen="¿De qué país a qué país se mudan? (opcional)",
        f_landen_hint="Por ejemplo: de los Países Bajos a España, o de la India a los Países Bajos.",
        f_bericht="Pregunta o explicación (opcional)",
        f_bericht_hint="Por favor, no incluyas nombres ni datos de empleados.",
        f_ok="Sí, Nestmundo puede guardar estos datos y escribirme o llamarme sobre este presupuesto.",
        f_knop="Pedir presupuesto",
        f_privacy="Solo usamos tus datos para este presupuesto, no los compartimos con nadie y los guardamos en la UE. Si no sale adelante, los borramos.",
        teksten=dict(ok="¡Gracias! Hemos recibido tu solicitud. Te contactamos en dos días laborables.",
                     fout="No ha funcionado. Inténtalo de nuevo más tarde.",
                     nietActief="Pronto podrás enviar solicitudes. Vuelve dentro de unos días."),
    ),
}


def _duits():
    import duits
    TEKST["de"] = duits.vertaal(TEKST["en"])


_duits()


def voet_link(lang, p):
    """Link in de voettekst van andere pagina's."""
    return f' · <a href="{p}{PAD[lang]}">{TEKST[lang]["menu"]}</a>'


def bouw(g):
    e, T, TAALPAD, SITE = g["e"], g["T"], g["TAALPAD"], g["SITE"]
    LOGO, LOGO_LICHT, PRIVACY = g["LOGO"], g["LOGO_LICHT"], g["PRIVACY"]

    def opties(lijst):
        return "".join(f'<option value="{e(a)}">{e(b)}</option>' for a, b in lijst)

    def lijst(items):
        return '<ul class="vinkjes">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"

    KLEIN = ' style="font-size:2.4rem"'  # "Op aanvraag" is langer dan een bedrag
    uit = {}
    for lang in ("nl", "en", "es", "de"):
        t, v, pad = T[lang], TEKST[lang], PAD[lang]
        p = "../" * pad.count("/")
        home = f'{p}{TAALPAD[lang] or "./"}'
        talen = "".join(
            f'<a href="{p}{PAD[l]}" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
            for l in ("nl", "en", "es", "de"))
        alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PAD[l]}">' for l in ("nl", "en", "es", "de"))
        voettalen = " · ".join(f'<a href="{p}{PAD[l]}" hreflang="{l}">{n}</a>'
                               for l, n in (("nl", "Nederlands"), ("en", "English"), ("es", "Español"), ("de", "Deutsch")))
        m = t["menu"]
        staffels = "".join(
            f'<div class="plan{" uit" if s["uit"] else ""} reveal" style="--d:{i * 80}ms"><div class="plan-in">'
            + (f'<span class="tag">{e(s["tag"])}</span>' if s.get("tag") else "")
            + f'<h3>{e(s["naam"])}</h3><div class="prijs"{"" if s["per"] else KLEIN}>{e(s["prijs"])}'
            + (f'<small>{e(s["per"])}</small>' if s["per"] else "")
            + f'</div><p>{e(s["tekst"])}</p>'
            + f'<a class="btn{"" if s["uit"] else " zacht"}" href="#offerte">{e(v["knop"])}</a></div></div>'
            for i, s in enumerate(v["staffels"]))
        hoe = "".join(
            f'<div class="fase reveal" style="--d:{i * 80}ms"><span class="stap">{i + 1}</span><h3>{e(h)}</h3><p>{e(x)}</p></div>'
            for i, (h, x) in enumerate(v["hoe"]))
        teksten = json.dumps(dict(v["teksten"], taal=lang), ensure_ascii=False)

        html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(v["titel"])}</title>
<meta name="description" content="{e(v["omschrijving"])}">
<link rel="canonical" href="{SITE}{pad}">
{alternates}
<meta property="og:title" content="{e(v["titel"])}">
<meta property="og:description" content="{e(v["omschrijving"])}">
<meta property="og:url" content="{SITE}{pad}">
<meta property="og:image" content="{SITE}assets/foto/cover.webp">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="privacy werkgevers">
<header class="top"><div class="balk">
<a class="logo" href="{home}">{LOGO_LICHT}</a>
<nav class="menu"><a href="{home}#functies">{e(m[0])}</a><a href="{home}#prijzen">{e(m[1])}</a><a href="{p}{pad}" aria-current="page">{e(v["menu"])}</a></nav>
<div class="talen">{talen}</div>
<a class="btn klein-btn" href="#offerte">{e(v["knop"])}</a>
</div></header>
<main id="inhoud">
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["h1"])}</h1>
<p class="lead">{e(v["lead"])}</p>
<div class="knoppen"><a class="btn groot" href="#offerte">{e(v["knop"])}</a></div>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="pblok reveal"><h2>{e(v["waarom_h"])}</h2>{lijst(v["waarom"])}</div>
<div class="pblok groen reveal"><h2>{e(v["gezin_h"])}</h2>{lijst(v["gezin"])}</div>
</div></section>
<section class="sectie" id="staffels"><div class="wrap">
<div class="kop mid reveal"><h2>{e(v["prijs_h"])}</h2><p class="zacht" style="font-size:1.1rem;margin:0">{e(v["prijs_sub"])}</p></div>
<div class="plannen">{staffels}</div>
<p class="gratis reveal">{e(v["prijs_noot"])}</p>
</div></section>
<section class="sectie kort"><div class="wrap">
<div class="kop mid reveal"><h2>{e(v["hoe_h"])}</h2></div>
<div class="fasen">{hoe}</div>
</div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="pblok reveal"><h2>{e(v["privacy_h"])}</h2>{lijst(v["privacy"])}<p class="zacht" style="margin:16px 0 0"><a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["link"])} →</a></p></div>
<div class="pblok reveal"><h2>{e(v["land_h"])}</h2><p class="zacht" style="margin:0">{e(v["land_p"])}</p></div>
</div></section>
<section class="sectie" id="offerte"><div class="wrap smal">
<form class="wl los" id="offerte-form" novalidate>
<p class="formkop">{e(v["form_kop"])}</p>
<div class="rij2">
<div class="veld"><label for="o-bedrijf">{e(v["f_bedrijf"])}</label><input type="text" id="o-bedrijf" name="bedrijf" required minlength="2" maxlength="120" autocomplete="organization"></div>
<div class="veld"><label for="o-naam">{e(v["f_naam"])}</label><input type="text" id="o-naam" name="naam" required minlength="2" maxlength="80" autocomplete="name"></div>
</div>
<div class="rij2">
<div class="veld"><label for="o-email">{e(v["f_email"])}</label><input type="email" id="o-email" name="email" required maxlength="254" autocomplete="email"></div>
<div class="veld"><label for="o-functie">{e(v["f_functie"])}</label><input type="text" id="o-functie" name="functie" maxlength="80" autocomplete="organization-title"></div>
</div>
<div class="rij2">
<div class="veld"><label for="o-staffel">{e(v["f_staffel"])}</label><select id="o-staffel" name="staffel" required>{opties(v["f_staffel_opties"])}</select></div>
<div class="veld"><label for="o-aantal">{e(v["f_aantal"])}</label><input type="number" id="o-aantal" name="aantal" min="1" max="100000" step="1" inputmode="numeric"></div>
</div>
<div class="rij2">
<div class="veld"><label for="o-telefoon">{e(v["f_telefoon"])}</label><input type="tel" id="o-telefoon" name="telefoon" maxlength="40" pattern="[0-9+()./ \\-]*" autocomplete="tel"></div>
<div class="veld"><label for="o-landen">{e(v["f_landen"])}</label><input type="text" id="o-landen" name="landen" maxlength="200" aria-describedby="o-landen-hint"><p class="klein hint" id="o-landen-hint">{e(v["f_landen_hint"])}</p></div>
</div>
<div class="veld"><label for="o-bericht">{e(v["f_bericht"])}</label><textarea id="o-bericht" name="bericht" rows="4" maxlength="1000" aria-describedby="o-bericht-hint"></textarea><p class="klein hint" id="o-bericht-hint">{e(v["f_bericht_hint"])}</p></div>
<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="veld vink"><input type="checkbox" id="o-ok" name="toestemming" value="ja" required><label for="o-ok">{e(v["f_ok"])}</label></div>
<button class="btn groot" type="submit">{e(v["f_knop"])}</button>
<div class="melding" id="offerte-melding" role="status" aria-live="polite"></div>
<p class="klein" style="margin:14px 0 0">{e(v["f_privacy"])} <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a></p>
</form>
</div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · {voettalen} · <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a></span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script type="application/json" id="offerte-teksten">{teksten}</script>
<script src="{p}assets/config.js"></script>
<script src="{p}assets/werkgevers.js"></script>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""
        uit[pad + "index.html"] = html
    return uit
