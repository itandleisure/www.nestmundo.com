"""Landingspagina voor uitnodigingslinks (aanbrengen): nestmundo.com/uitgenodigd/?ref=CODE en de vertalingen.

Partners en gezinnen delen deze link. De pagina laat de korting en de code groot zien, met knoppen naar de app in de
browser (de code gaat mee in het adres en wordt na het aanmaken van het gezin vanzelf gekoppeld) en naar Google Play
(de code gaat mee als install referrer; de Android-app leest hem bij de eerste keer openen). Voor de App Store staat er
een knop zodra APP_STORE hieronder is ingevuld. Als vangnet: de code later zelf invullen.

Een taal erbij: een blok in TEKST en een pad in PAD; de rest gaat vanzelf. Taal die de site nog niet kent (geen
voettekst in bouw.py): dan valt de voettekst terug op Engels.
Geen cookies, geen opslag. De pagina staat niet in zoekmachines (noindex): hij is alleen voor wie een link kreeg.
"""
import json

PLAY = "https://play.google.com/store/apps/details?id=com.nestmundo.app"
APP_STORE = ""  # bijvoorbeeld "https://apps.apple.com/app/id123456789"; leeg = knop "binnenkort"
APP = "https://app.nestmundo.com/"

PAD = {"nl": "uitgenodigd/", "en": "en/invited/", "es": "es/invitacion/", "de": "de/eingeladen/"}

TEKST = {
    "nl": dict(
        titel="Je bent uitgenodigd voor Nestmundo",
        omschrijving="Met deze uitnodiging krijg je korting op je eerste jaar Nestmundo: leren, spelen en wennen voor het hele gezin.",
        label="Je bent uitgenodigd",
        h1="{korting} korting op je eerste jaar",
        h1_zonder="Welkom bij Nestmundo",
        code_label="Jouw kortingscode",
        kopieer="Code kopiëren", gekopieerd="Gekopieerd!",
        uitleg="Eén abonnement voor het hele gezin. Eerst 14 dagen gratis proberen. Met deze code betaal je het eerste jaar {nieuw} in plaats van {oud}.",
        onbekend="Deze code kennen we niet (meer). Je kunt Nestmundo natuurlijk wel gewoon proberen.",
        knop_browser="Begin in de browser", knop_browser_klein="Op je telefoon, tablet of computer",
        knop_play="Download voor Android", knop_play_klein="Via Google Play",
        knop_ios="Voor iPhone en iPad", knop_ios_klein="Via de App Store",
        ios_binnenkort="Voor iPhone en iPad komt de app binnenkort. Tot die tijd werkt Nestmundo gewoon in de browser van je iPhone of iPad.",
        vangnet="Heb je de app al, of ging de code onderweg verloren? Vul hem in bij het aanmaken van je gezin, of later bij Beheer → Abonnement.",
        wat_h="Wat is Nestmundo?",
        wat=["De gezinsapp voor gezinnen die naar het buitenland verhuizen of daar al wonen",
             "Kinderen leren spelenderwijs de nieuwe taal en verdienen speeltijd met leren",
             "Spelletjes zonder reclame, ook zonder internet",
             "Familie en vrienden in het oude land blijven dichtbij"],
        privacy="Geen cookies en geen tracking: je code staat alleen in de link.",
        meer="Meer over Nestmundo",
    ),
    "en": dict(
        titel="You've been invited to Nestmundo",
        omschrijving="With this invitation you get a discount on your first year of Nestmundo: learning, play and settling in for the whole family.",
        label="You've been invited",
        h1="{korting} off your first year",
        h1_zonder="Welcome to Nestmundo",
        code_label="Your discount code",
        kopieer="Copy code", gekopieerd="Copied!",
        uitleg="One subscription for the whole family. A 14-day free trial first. With this code you pay {nieuw} instead of {oud} for the first year.",
        onbekend="We don't know this code (anymore). You can of course still try Nestmundo.",
        knop_browser="Start in the browser", knop_browser_klein="On your phone, tablet or computer",
        knop_play="Download for Android", knop_play_klein="On Google Play",
        knop_ios="For iPhone and iPad", knop_ios_klein="On the App Store",
        ios_binnenkort="The app for iPhone and iPad is coming soon. Until then, Nestmundo works in the browser on your iPhone or iPad.",
        vangnet="Already have the app, or did the code get lost on the way? Enter it when you create your family, or later under Settings → Subscription.",
        wat_h="What is Nestmundo?",
        wat=["The family app for families moving abroad or already living there",
             "Children learn the new language through play and earn playtime by learning",
             "Games without ads, also without internet",
             "Family and friends back home stay close"],
        privacy="No cookies and no tracking: your code is only in the link.",
        meer="More about Nestmundo",
    ),
    "es": dict(
        titel="Te han invitado a Nestmundo",
        omschrijving="Con esta invitación tienes descuento en tu primer año de Nestmundo: aprender, jugar y adaptarse para toda la familia.",
        label="Te han invitado",
        h1="{korting} de descuento en tu primer año",
        h1_zonder="Bienvenidos a Nestmundo",
        code_label="Tu código de descuento",
        kopieer="Copiar código", gekopieerd="¡Copiado!",
        uitleg="Una suscripción para toda la familia. Primero 14 días de prueba gratis. Con este código pagas {nieuw} en lugar de {oud} el primer año.",
        onbekend="No conocemos este código. Aun así puedes probar Nestmundo.",
        knop_browser="Empieza en el navegador", knop_browser_klein="En tu móvil, tableta u ordenador",
        knop_play="Descargar para Android", knop_play_klein="En Google Play",
        knop_ios="Para iPhone y iPad", knop_ios_klein="En la App Store",
        ios_binnenkort="La app para iPhone y iPad llegará pronto. Mientras tanto, Nestmundo funciona en el navegador de tu iPhone o iPad.",
        vangnet="¿Ya tienes la app o se ha perdido el código por el camino? Introdúcelo al crear tu familia, o más tarde en Ajustes → Suscripción.",
        wat_h="¿Qué es Nestmundo?",
        wat=["La app para familias que se mudan al extranjero o ya viven allí",
             "Los niños aprenden el nuevo idioma jugando y ganan tiempo de juego aprendiendo",
             "Juegos sin anuncios, también sin internet",
             "La familia y los amigos del país de origen siguen cerca"],
        privacy="Sin cookies y sin rastreo: tu código solo está en el enlace.",
        meer="Más sobre Nestmundo",
    ),
    "de": dict(
        titel="Du wurdest zu Nestmundo eingeladen",
        omschrijving="Mit dieser Einladung bekommst du Rabatt auf dein erstes Jahr Nestmundo: Lernen, Spielen und Ankommen für die ganze Familie.",
        label="Du wurdest eingeladen",
        h1="{korting} Rabatt auf dein erstes Jahr",
        h1_zonder="Willkommen bei Nestmundo",
        code_label="Dein Rabattcode",
        kopieer="Code kopieren", gekopieerd="Kopiert!",
        uitleg="Ein Abo für die ganze Familie. Zuerst 14 Tage kostenlos testen. Mit diesem Code zahlst du im ersten Jahr {nieuw} statt {oud}.",
        onbekend="Diesen Code kennen wir nicht (mehr). Du kannst Nestmundo trotzdem ausprobieren.",
        knop_browser="Im Browser starten", knop_browser_klein="Auf Handy, Tablet oder Computer",
        knop_play="Für Android laden", knop_play_klein="Bei Google Play",
        knop_ios="Für iPhone und iPad", knop_ios_klein="Im App Store",
        ios_binnenkort="Die App für iPhone und iPad kommt bald. Bis dahin funktioniert Nestmundo im Browser deines iPhones oder iPads.",
        vangnet="Du hast die App schon, oder der Code ging unterwegs verloren? Gib ihn beim Anlegen deiner Familie ein, oder später unter Verwaltung → Abo.",
        wat_h="Was ist Nestmundo?",
        wat=["Die Familien-App für Familien, die ins Ausland ziehen oder schon dort leben",
             "Kinder lernen spielerisch die neue Sprache und verdienen Spielzeit mit Lernen",
             "Spiele ohne Werbung, auch ohne Internet",
             "Familie und Freunde in der alten Heimat bleiben nah"],
        privacy="Keine Cookies und kein Tracking: Dein Code steht nur im Link.",
        meer="Mehr über Nestmundo",
    ),
}

_SCRIPT = """
(function () {
  var t = JSON.parse(document.getElementById("uitgenodigd-teksten").textContent);
  var m = /[?&]ref=([A-Za-z0-9]{4,20})(&|$)/.exec(location.search);
  var code = m ? m[1].toUpperCase() : "";
  var $ = function (id) { return document.getElementById(id); };
  var euro = function (c) { return (c / 100).toLocaleString(t.taal, { style: "currency", currency: "EUR", minimumFractionDigits: c % 100 ? 2 : 0 }); };
  var browser = t.app + (code ? "?ref=" + code : "");
  $("knop-browser").href = browser;
  $("knop-play").href = t.play + (code ? "&referrer=" + encodeURIComponent("ref=" + code) : "");
  if ($("knop-ios") && code) $("knop-ios").href = t.ios;
  if (!code) return;
  $("code").textContent = code;
  $("codeblok").hidden = false;
  $("kopieer").onclick = function () {
    try { navigator.clipboard.writeText(code).then(function () { $("kopieer").textContent = t.gekopieerd; }); } catch (e) { /* niets */ }
  };
  var cfg = window.NESTMUNDO || {};
  if (!cfg.supabaseUrl || !cfg.supabaseKey) return;
  var h = { "Content-Type": "application/json", apikey: cfg.supabaseKey };
  if (cfg.supabaseKey.indexOf("eyJ") === 0) h.Authorization = "Bearer " + cfg.supabaseKey;
  fetch(cfg.supabaseUrl.replace(/\\/$/, "") + "/rest/v1/rpc/aanbreng_code_controleren", {
    method: "POST", headers: h, body: JSON.stringify({ p_code: code }), credentials: "omit"
  }).then(function (r) { return r.ok ? r.json() : null; }).then(function (x) {
    if (!x) return;
    if (!x.geldig) { $("codeblok").hidden = true; $("onbekend").hidden = false; return; }
    if (x.korting_centen > 0) {
      $("kop").textContent = t.h1.replace("{korting}", euro(x.korting_centen));
      $("uitleg").textContent = t.uitleg.replace("{nieuw}", euro(t.jaar - x.korting_centen)).replace("{oud}", euro(t.jaar));
      $("uitleg").hidden = false;
    }
  }).catch(function () {});
})();
"""


def bouw(g):
    e, T, TAALPAD, SITE = g["e"], g["T"], g["TAALPAD"], g["SITE"]
    LOGO, LOGO_LICHT, PRIVACY = g["LOGO"], g["LOGO_LICHT"], g["PRIVACY"]
    talen_lijst = list(TEKST)
    uit = {}
    for lang in talen_lijst:
        v, pad = TEKST[lang], PAD[lang]
        t = T.get(lang, T["en"])
        pv = PRIVACY.get(lang, PRIVACY["en"])
        tp = TAALPAD.get(lang, "en/")
        p = "../" * pad.count("/")
        home = f'{p}{tp or "./"}'
        talen = "".join(
            f'<a href="{p}{PAD[l]}" hreflang="{l}" lang="{l}" data-ref{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
            for l in talen_lijst)
        teksten = json.dumps(dict(taal=lang, h1=v["h1"], uitleg=v["uitleg"], gekopieerd=v["gekopieerd"],
                                  app=APP, play=PLAY, ios=APP_STORE, jaar=7900), ensure_ascii=False)
        ios = (f'<a class="btn groot zacht winkel" id="knop-ios" href="{e(APP_STORE)}"><span>{e(v["knop_ios"])}<small>{e(v["knop_ios_klein"])}</small></span></a>'
               if APP_STORE else f'<p class="zacht klein" style="margin:6px 0 0">{e(v["ios_binnenkort"])}</p>')
        html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(v["titel"])} · Nestmundo</title>
<meta name="description" content="{e(v["omschrijving"])}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{e(v["titel"])}">
<meta property="og:description" content="{e(v["omschrijving"])}">
<meta property="og:image" content="{SITE}assets/foto/cover.webp">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="privacy uitgenodigd">
<header class="top"><div class="balk">
<a class="logo" href="{home}">{LOGO_LICHT}</a>
<div class="talen">{talen}</div>
</div></header>
<main id="inhoud">
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1 id="kop">{e(v["h1_zonder"])}</h1>
<div class="uitnodiging-code" id="codeblok" hidden>
<p class="zacht" style="margin:0 0 4px">{e(v["code_label"])}</p>
<p class="code" id="code"></p>
<button type="button" class="btn zacht" id="kopieer">{e(v["kopieer"])}</button>
</div>
<p class="lead" id="uitleg" hidden></p>
<p class="lead" id="onbekend" hidden>{e(v["onbekend"])}</p>
<div class="winkelknoppen">
<a class="btn groot winkel" id="knop-browser" href="{APP}"><span>{e(v["knop_browser"])}<small>{e(v["knop_browser_klein"])}</small></span></a>
<a class="btn groot zacht winkel" id="knop-play" href="{PLAY}"><span>{e(v["knop_play"])}<small>{e(v["knop_play_klein"])}</small></span></a>
{ios}
</div>
<p class="zacht" style="margin-top:18px">{e(v["vangnet"])}</p>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="pblok groen reveal"><h2>{e(v["wat_h"])}</h2><ul class="vinkjes">{"".join(f"<li>{e(x)}</li>" for x in v["wat"])}</ul>
<p class="zacht" style="margin:16px 0 0"><a href="{home}" data-ref>{e(v["meer"])} →</a></p></div>
<p class="zacht klein" style="text-align:center">{e(v["privacy"])} <a href="{p}{tp}privacy/">{e(pv["menu"])}</a></p>
</div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · <a href="{p}{tp}privacy/">{e(pv["menu"])}</a></span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script type="application/json" id="uitgenodigd-teksten">{teksten}</script>
<script src="{p}assets/config.js"></script>
<script>{_SCRIPT}</script>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""
        uit[pad + "index.html"] = html
    return uit
