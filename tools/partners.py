"""Partnerprogramma (aanbrengen): bloggers, scholen, makelaars en relocatiebureaus brengen gezinnen aan met een eigen code.

Wordt aangeroepen vanuit bouw.py. In alle talen van de site (nl, en, es, de; de Duitse tekst staat hier zelf).
Afspraken (zie migratie 20261213070000_aanbrengen.sql in Nestmundo.com-app): het gezin krijgt €10 korting op het eerste
jaar van het jaarabonnement, de partner 20% commissie over de eerste 12 maanden (exclusief btw en winkelkosten),
uitbetaling vanaf €50 op factuur, na 30 dagen wachttijd. Alleen voor partners met een bedrijf (KvK of btw-nummer).
Aanmeldingen gaan naar de tabel aanbreng_aanmeldingen in Supabase en zijn te zien in beheer onder Aanbrengers.
Zolang die tabel er nog niet is, komt een aanmelding op de gewone wachtlijst (met 'partner' in bron).

Privacy: we vragen alleen zakelijke contactgegevens. Een partner ziet nooit welk gezin zijn code gebruikte.
"""
import json

PAD = {"nl": "partners/", "en": "en/partners/", "es": "es/socios/", "de": "de/partner/"}

TEKST = {
    "nl": dict(
        menu="Partners",
        titel="Partnerprogramma: help gezinnen op weg in het buitenland · Nestmundo",
        omschrijving="Schrijf je over emigreren met kinderen, of help je expatgezinnen? Met je eigen code krijgen gezinnen €10 korting op hun eerste jaar Nestmundo, en jij 20% commissie.",
        label="Partnerprogramma",
        h1="Help gezinnen op weg in het buitenland. En verdien eraan.",
        lead="Schrijf je over emigreren, wonen in Spanje of opvoeden in het buitenland? Of help je expatgezinnen als school, makelaar of relocatiebureau? Met je eigen code krijgen gezinnen €10 korting op hun eerste jaar, en jij 20% commissie.",
        knop="Aanmelden als partner",
        wat_h="Wat je krijgt",
        wat=["20% van wat een gezin het eerste jaar betaalt, zonder btw en winkelkosten. Bij een jaarabonnement is dat ongeveer €11 per gezin.",
             "Een eigen code en link, bijvoorbeeld nestmundo.com/?ref=JOUWNAAM.",
             "Een eigen overzichtspagina: hoeveel gezinnen zich aanmelden en betalen, en wat er voor je klaarstaat.",
             "Uitbetaling vanaf €50, op je factuur, binnen 14 dagen."],
        gezin_h="Wat jouw lezers of klanten krijgen",
        gezin=["€10 korting op het eerste jaar: €69 in plaats van €79",
               "Eerst 14 dagen gratis proberen",
               "Eén abonnement voor het hele gezin: leren, spelen en wennen, zonder reclame en zonder tracking"],
        hoe_h="Zo werkt het",
        hoe=[("Aanmelden", "Vul het formulier hieronder in. Vertel waar je over schrijft of wie je helpt."),
             ("Wij keuren goed", "Binnen drie werkdagen krijg je je code en een geheime link naar je eigen overzicht."),
             ("Delen en verdienen", "Zet je link in je artikel, nieuwsbrief of welkomstpakket. Wij doen de rest.")],
        regels_h="Spelregels",
        regels=["Commissie geldt voor nieuwe gezinnen die nog nooit een abonnement hadden, over hun eerste 12 maanden.",
                "Na 30 dagen staat de commissie vrij, na de bedenktijd. Wordt een betaling teruggedraaid, dan vervalt die commissie.",
                "Je hebt een bedrijf (KvK- of btw-nummer) en stuurt een factuur. Ben je ouder zonder bedrijf? Nodig dan gezinnen uit vanuit de app en krijg gratis maanden.",
                "Vertel je lezers dat je een vergoeding krijgt, bijvoorbeeld met 'partnerlink'.",
                "Niet toegestaan: adverteren op de naam Nestmundo, kortingscodesites en ongevraagde berichten."],
        privacy_h="Privacy",
        privacy=["Je ziet alleen aantallen en bedragen. Nooit welk gezin je code gebruikte.",
                 "Wij gebruiken geen cookies of tracking voor je link: het gezin neemt je code zelf mee.",
                 "Jouw gegevens staan in de EU en alleen het team van Nestmundo ziet ze."],
        form_kop="Aanmelden als partner",
        f_naam="Je naam", f_email="E-mailadres", f_bedrijf="Bedrijf of website", f_btw="KvK- of btw-nummer",
        f_kanaal="Hoe bereik je gezinnen?",
        f_kanaal_opties=[("", "Kies…"), ("blog", "Blog of website"), ("social", "Instagram, TikTok of YouTube"),
                         ("nieuwsbrief", "Nieuwsbrief"), ("school", "School of kinderopvang"), ("makelaar", "Makelaar of woningbemiddeling"),
                         ("relocatie", "Relocatiebureau of HR"), ("anders", "Anders")],
        f_link="Link naar je site of kanaal (mag leeg)", f_bereik="Ongeveer hoeveel bezoekers of volgers? (mag leeg)",
        f_code="Gewenste code (mag leeg)", f_code_hint="4 tot 20 letters of cijfers, bijvoorbeeld MAMAINSPANJE.",
        f_bericht="Vraag of toelichting (mag leeg)",
        f_ok="Ja, Nestmundo mag deze gegevens bewaren en me mailen over het partnerprogramma.",
        f_knop="Aanmelden",
        f_privacy="We gebruiken je gegevens alleen voor het partnerprogramma en bewaren ze in de EU. Word je geen partner, dan verwijderen we ze.",
        teksten=dict(ok="Bedankt! Je aanmelding is binnen. Binnen drie werkdagen hoor je van ons.",
                     fout="Dat lukte niet. Probeer het straks nog eens.",
                     nietActief="Aanmelden kan binnenkort. Kom over een paar dagen terug."),
    ),
    "en": dict(
        menu="Partners",
        titel="Partner programme: help families settle abroad · Nestmundo",
        omschrijving="Do you write about moving abroad with children, or help expat families? With your own code families get €10 off their first year of Nestmundo, and you get 20% commission.",
        label="Partner programme",
        h1="Help families settle abroad. And earn from it.",
        lead="Do you write about moving abroad, living in Spain or raising children abroad? Or do you help expat families as a school, estate agent or relocation company? With your own code families get €10 off their first year, and you get 20% commission.",
        knop="Become a partner",
        wat_h="What you get",
        wat=["20% of what a family pays in the first year, excluding VAT and store fees. With a yearly subscription that's about €11 per family.",
             "Your own code and link, for example nestmundo.com/?ref=YOURNAME.",
             "Your own overview page: how many families sign up and pay, and what's ready for you.",
             "Payout from €50, on your invoice, within 14 days."],
        gezin_h="What your readers or clients get",
        gezin=["€10 off the first year: €69 instead of €79",
               "A 14-day free trial first",
               "One subscription for the whole family: learning, play and settling in, without ads and without tracking"],
        hoe_h="How it works",
        hoe=[("Sign up", "Fill in the form below. Tell us what you write about or who you help."),
             ("We approve", "Within three working days you get your code and a secret link to your own overview."),
             ("Share and earn", "Put your link in your article, newsletter or welcome pack. We do the rest.")],
        regels_h="The rules",
        regels=["Commission applies to new families who never had a subscription, over their first 12 months.",
                "Commission is released after 30 days, after the cooling-off period. If a payment is refunded, that commission lapses.",
                "You have a business (company or VAT number) and send an invoice. A parent without a business? Invite families from the app and get free months.",
                "Tell your readers you receive a fee, for example with 'partner link'.",
                "Not allowed: ads on the name Nestmundo, coupon sites and unsolicited messages."],
        privacy_h="Privacy",
        privacy=["You only see numbers and amounts. Never which family used your code.",
                 "We use no cookies or tracking for your link: the family brings your code themselves.",
                 "Your details are stored in the EU and only the Nestmundo team sees them."],
        form_kop="Become a partner",
        f_naam="Your name", f_email="Email address", f_bedrijf="Company or website", f_btw="Company or VAT number",
        f_kanaal="How do you reach families?",
        f_kanaal_opties=[("", "Choose…"), ("blog", "Blog or website"), ("social", "Instagram, TikTok or YouTube"),
                         ("nieuwsbrief", "Newsletter"), ("school", "School or childcare"), ("makelaar", "Estate or letting agent"),
                         ("relocatie", "Relocation company or HR"), ("anders", "Other")],
        f_link="Link to your site or channel (optional)", f_bereik="Roughly how many visitors or followers? (optional)",
        f_code="Preferred code (optional)", f_code_hint="4 to 20 letters or digits, for example EXPATMUM.",
        f_bericht="Question or note (optional)",
        f_ok="Yes, Nestmundo may store these details and email me about the partner programme.",
        f_knop="Sign up",
        f_privacy="We only use your details for the partner programme and store them in the EU. If you don't become a partner, we delete them.",
        teksten=dict(ok="Thank you! We've received your application. You'll hear from us within three working days.",
                     fout="That didn't work. Please try again later.",
                     nietActief="Signing up opens soon. Come back in a few days."),
    ),
    "es": dict(
        menu="Socios",
        titel="Programa de socios: ayuda a familias a instalarse en el extranjero · Nestmundo",
        omschrijving="¿Escribes sobre mudarse al extranjero con niños o ayudas a familias expatriadas? Con tu propio código las familias tienen 10 € de descuento en su primer año de Nestmundo, y tú un 20 % de comisión.",
        label="Programa de socios",
        h1="Ayuda a familias a instalarse en el extranjero. Y gana con ello.",
        lead="¿Escribes sobre emigrar, vivir en España o criar a tus hijos en el extranjero? ¿O ayudas a familias expatriadas como colegio, inmobiliaria o empresa de reubicación? Con tu propio código las familias tienen 10 € de descuento en su primer año, y tú un 20 % de comisión.",
        knop="Hazte socio",
        wat_h="Qué recibes",
        wat=["El 20 % de lo que paga una familia el primer año, sin IVA ni comisiones de la tienda. Con una suscripción anual son unos 11 € por familia.",
             "Tu propio código y enlace, por ejemplo nestmundo.com/?ref=TUNOMBRE.",
             "Tu propia página de resumen: cuántas familias se registran y pagan, y lo que tienes disponible.",
             "Pago a partir de 50 €, contra factura, en 14 días."],
        gezin_h="Qué reciben tus lectores o clientes",
        gezin=["10 € de descuento el primer año: 69 € en lugar de 79 €",
               "Primero 14 días de prueba gratis",
               "Una suscripción para toda la familia: aprender, jugar y adaptarse, sin anuncios y sin rastreo"],
        hoe_h="Cómo funciona",
        hoe=[("Regístrate", "Rellena el formulario de abajo. Cuéntanos sobre qué escribes o a quién ayudas."),
             ("Te aprobamos", "En tres días laborables recibes tu código y un enlace secreto a tu propio resumen."),
             ("Comparte y gana", "Pon tu enlace en tu artículo, boletín o paquete de bienvenida. Nosotros hacemos el resto.")],
        regels_h="Las reglas",
        regels=["La comisión vale para familias nuevas que nunca han tenido una suscripción, durante sus primeros 12 meses.",
                "La comisión queda disponible a los 30 días, tras el periodo de desistimiento. Si se devuelve un pago, esa comisión se anula.",
                "Tienes una empresa o eres autónomo (NIF o CIF) y envías una factura. ¿Eres madre o padre sin empresa? Invita a familias desde la app y consigue meses gratis.",
                "Indica a tus lectores que recibes una compensación, por ejemplo con «enlace de socio».",
                "No está permitido: anuncios con el nombre Nestmundo, webs de cupones y mensajes no solicitados."],
        privacy_h="Privacidad",
        privacy=["Solo ves cifras e importes. Nunca qué familia usó tu código.",
                 "No usamos cookies ni rastreo para tu enlace: la familia lleva tu código ella misma.",
                 "Tus datos se guardan en la UE y solo los ve el equipo de Nestmundo."],
        form_kop="Hazte socio",
        f_naam="Tu nombre", f_email="Correo electrónico", f_bedrijf="Empresa o web", f_btw="NIF, CIF o número de IVA",
        f_kanaal="¿Cómo llegas a las familias?",
        f_kanaal_opties=[("", "Elige…"), ("blog", "Blog o web"), ("social", "Instagram, TikTok o YouTube"),
                         ("nieuwsbrief", "Boletín"), ("school", "Colegio o guardería"), ("makelaar", "Inmobiliaria"),
                         ("relocatie", "Empresa de reubicación o RR. HH."), ("anders", "Otro")],
        f_link="Enlace a tu web o canal (opcional)", f_bereik="¿Cuántos visitantes o seguidores, más o menos? (opcional)",
        f_code="Código que prefieres (opcional)", f_code_hint="De 4 a 20 letras o cifras, por ejemplo MAMAENESPANA.",
        f_bericht="Pregunta o comentario (opcional)",
        f_ok="Sí, Nestmundo puede guardar estos datos y escribirme sobre el programa de socios.",
        f_knop="Registrarme",
        f_privacy="Solo usamos tus datos para el programa de socios y los guardamos en la UE. Si no llegas a ser socio, los borramos.",
        teksten=dict(ok="¡Gracias! Hemos recibido tu solicitud. Te escribimos en tres días laborables.",
                     fout="No ha funcionado. Inténtalo más tarde.",
                     nietActief="Pronto podrás registrarte. Vuelve dentro de unos días."),
    ),
    "de": dict(
        menu="Partner",
        titel="Partnerprogramm: Familien beim Ankommen im Ausland helfen · Nestmundo",
        omschrijving="Du schreibst über das Auswandern mit Kindern oder hilfst Expat-Familien? Mit deinem eigenen Code bekommen Familien 10 € Rabatt auf ihr erstes Jahr Nestmundo, und du 20 % Provision.",
        label="Partnerprogramm",
        h1="Hilf Familien beim Ankommen im Ausland. Und verdiene daran.",
        lead="Du schreibst über das Auswandern, das Leben in Spanien oder Kinder im Ausland? Oder du hilfst Expat-Familien als Schule, Makler oder Relocation-Service? Mit deinem eigenen Code bekommen Familien 10 € Rabatt auf ihr erstes Jahr, und du 20 % Provision.",
        knop="Partner werden",
        wat_h="Was du bekommst",
        wat=["20 % von dem, was eine Familie im ersten Jahr zahlt, ohne MwSt. und Store-Gebühren. Beim Jahresabo sind das etwa 11 € pro Familie.",
             "Einen eigenen Code und Link, zum Beispiel nestmundo.com/?ref=DEINNAME.",
             "Eine eigene Übersichtsseite: wie viele Familien sich anmelden und zahlen, und was für dich bereitsteht.",
             "Auszahlung ab 50 €, gegen Rechnung, innerhalb von 14 Tagen."],
        gezin_h="Was deine Leser oder Kunden bekommen",
        gezin=["10 € Rabatt im ersten Jahr: 69 € statt 79 €",
               "Zuerst 14 Tage kostenlos testen",
               "Ein Abo für die ganze Familie: Lernen, Spielen und Ankommen, ohne Werbung und ohne Tracking"],
        hoe_h="So funktioniert es",
        hoe=[("Anmelden", "Fülle das Formular unten aus. Erzähl uns, worüber du schreibst oder wem du hilfst."),
             ("Wir prüfen", "Innerhalb von drei Werktagen bekommst du deinen Code und einen geheimen Link zu deiner Übersicht."),
             ("Teilen und verdienen", "Setz deinen Link in deinen Artikel, Newsletter oder dein Willkommenspaket. Den Rest machen wir.")],
        regels_h="Die Regeln",
        regels=["Provision gibt es für neue Familien, die noch nie ein Abo hatten, für ihre ersten 12 Monate.",
                "Nach 30 Tagen wird die Provision frei, nach der Widerrufsfrist. Wird eine Zahlung erstattet, entfällt diese Provision.",
                "Du hast ein Unternehmen (Handelsregister- oder USt-IdNr.) und schickst eine Rechnung. Elternteil ohne Unternehmen? Lade Familien aus der App ein und bekomme Gratismonate.",
                "Sag deinen Lesern, dass du eine Vergütung bekommst, zum Beispiel mit „Partnerlink“.",
                "Nicht erlaubt: Werbung auf den Namen Nestmundo, Gutscheinseiten und unerwünschte Nachrichten."],
        privacy_h="Datenschutz",
        privacy=["Du siehst nur Zahlen und Beträge. Nie, welche Familie deinen Code genutzt hat.",
                 "Wir nutzen für deinen Link keine Cookies und kein Tracking: Die Familie bringt deinen Code selbst mit.",
                 "Deine Daten liegen in der EU und nur das Team von Nestmundo sieht sie."],
        form_kop="Partner werden",
        f_naam="Dein Name", f_email="E-Mail-Adresse", f_bedrijf="Unternehmen oder Website", f_btw="Handelsregister- oder USt-IdNr.",
        f_kanaal="Wie erreichst du Familien?",
        f_kanaal_opties=[("", "Bitte wählen…"), ("blog", "Blog oder Website"), ("social", "Instagram, TikTok oder YouTube"),
                         ("nieuwsbrief", "Newsletter"), ("school", "Schule oder Kita"), ("makelaar", "Makler"),
                         ("relocatie", "Relocation-Service oder HR"), ("anders", "Anderes")],
        f_link="Link zu deiner Website oder deinem Kanal (optional)", f_bereik="Ungefähr wie viele Besucher oder Follower? (optional)",
        f_code="Wunschcode (optional)", f_code_hint="4 bis 20 Buchstaben oder Ziffern, zum Beispiel MAMAINSPANIEN.",
        f_bericht="Frage oder Anmerkung (optional)",
        f_ok="Ja, Nestmundo darf diese Daten speichern und mir zum Partnerprogramm schreiben.",
        f_knop="Anmelden",
        f_privacy="Wir nutzen deine Daten nur für das Partnerprogramm und speichern sie in der EU. Wirst du kein Partner, löschen wir sie.",
        teksten=dict(ok="Danke! Deine Anmeldung ist da. Du hörst innerhalb von drei Werktagen von uns.",
                     fout="Das hat nicht geklappt. Versuche es später noch einmal.",
                     nietActief="Die Anmeldung öffnet bald. Schau in ein paar Tagen wieder vorbei."),
    ),
}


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
<a class="btn klein-btn" href="#aanmelden-partner">{e(v["knop"])}</a>
</div></header>
<main id="inhoud">
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["h1"])}</h1>
<p class="lead">{e(v["lead"])}</p>
<div class="knoppen"><a class="btn groot" href="#aanmelden-partner">{e(v["knop"])}</a></div>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="pblok reveal"><h2>{e(v["wat_h"])}</h2>{lijst(v["wat"])}</div>
<div class="pblok groen reveal"><h2>{e(v["gezin_h"])}</h2>{lijst(v["gezin"])}</div>
</div></section>
<section class="sectie kort"><div class="wrap">
<div class="kop mid reveal"><h2>{e(v["hoe_h"])}</h2></div>
<div class="fasen">{hoe}</div>
</div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="pblok reveal"><h2>{e(v["regels_h"])}</h2>{lijst(v["regels"])}</div>
<div class="pblok reveal"><h2>{e(v["privacy_h"])}</h2>{lijst(v["privacy"])}<p class="zacht" style="margin:16px 0 0"><a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["link"])} →</a></p></div>
</div></section>
<section class="sectie" id="aanmelden-partner"><div class="wrap smal">
<form class="wl los" id="partner-form" novalidate>
<p class="formkop">{e(v["form_kop"])}</p>
<div class="rij2">
<div class="veld"><label for="p-naam">{e(v["f_naam"])}</label><input type="text" id="p-naam" name="naam" required minlength="2" maxlength="80" autocomplete="name"></div>
<div class="veld"><label for="p-email">{e(v["f_email"])}</label><input type="email" id="p-email" name="email" required maxlength="254" autocomplete="email"></div>
</div>
<div class="rij2">
<div class="veld"><label for="p-bedrijf">{e(v["f_bedrijf"])}</label><input type="text" id="p-bedrijf" name="bedrijf" required minlength="2" maxlength="120" autocomplete="organization"></div>
<div class="veld"><label for="p-btw">{e(v["f_btw"])}</label><input type="text" id="p-btw" name="btw_nummer" required minlength="4" maxlength="40"></div>
</div>
<div class="rij2">
<div class="veld"><label for="p-kanaal">{e(v["f_kanaal"])}</label><select id="p-kanaal" name="kanaal" required>{opties(v["f_kanaal_opties"])}</select></div>
<div class="veld"><label for="p-link">{e(v["f_link"])}</label><input type="text" id="p-link" name="link" maxlength="300" inputmode="url"></div>
</div>
<div class="rij2">
<div class="veld"><label for="p-bereik">{e(v["f_bereik"])}</label><input type="text" id="p-bereik" name="bereik" maxlength="80"></div>
<div class="veld"><label for="p-code">{e(v["f_code"])}</label><input type="text" id="p-code" name="gewenste_code" maxlength="20" pattern="[A-Za-z0-9]{{4,20}}" aria-describedby="p-code-hint"><p class="klein hint" id="p-code-hint">{e(v["f_code_hint"])}</p></div>
</div>
<div class="veld"><label for="p-bericht">{e(v["f_bericht"])}</label><textarea id="p-bericht" name="bericht" rows="4" maxlength="1000"></textarea></div>
<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="veld vink"><input type="checkbox" id="p-ok" name="toestemming" value="ja" required><label for="p-ok">{e(v["f_ok"])}</label></div>
<button class="btn groot" type="submit">{e(v["f_knop"])}</button>
<div class="melding" id="partner-melding" role="status" aria-live="polite"></div>
<p class="klein" style="margin:14px 0 0">{e(v["f_privacy"])} <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a></p>
</form>
</div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · {voettalen} · <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a></span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script type="application/json" id="partner-teksten">{teksten}</script>
<script src="{p}assets/config.js"></script>
<script src="{p}assets/partners.js"></script>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""
        uit[pad + "index.html"] = html
    return uit
