// Uitnodigingslink (aanbrengen): www.nestmundo.com/?ref=CODE.
// Zonder cookies en zonder opslag: de code blijft alleen in het adres staan. We zetten hem achter de links op deze
// site en naar de app, zodat hij meegaat, en laten een balkje zien met de korting. De code komt ook vanzelf mee
// in "bron" bij een aanmelding voor de wachtlijst. Er gaat niets naar de server behalve de vraag of de code bestaat.
(function () {
  var m = /[?&]ref=([A-Za-z0-9]{4,20})(&|$)/.exec(location.search);
  if (!m) return;
  var code = m[1].toUpperCase();
  var lang = (document.documentElement.lang || "nl").slice(0, 2);
  var T = {
    nl: ["Je bent uitgenodigd! Met code {c} krijg je {k} korting op je eerste jaar.", "Sluiten"],
    en: ["You've been invited! With code {c} you get {k} off your first year.", "Close"],
    es: ["¡Te han invitado! Con el código {c} tienes {k} de descuento en tu primer año.", "Cerrar"],
    de: ["Du wurdest eingeladen! Mit dem Code {c} bekommst du {k} Rabatt auf dein erstes Jahr.", "Schließen"]
  }[lang] || null;

  // De code meenemen naar andere pagina's van deze site en naar de app.
  document.querySelectorAll("a[href]").forEach(function (a) {
    try {
      var u = new URL(a.getAttribute("href"), location.href);
      var eigen = u.origin === location.origin || u.hostname === "app.nestmundo.com";
      if (!eigen || u.searchParams.has("ref") || /^(mailto|tel):/.test(u.protocol)) return;
      if (u.origin === location.origin && u.pathname === location.pathname && u.hash) return; // ankers op dezelfde pagina
      u.searchParams.set("ref", code);
      a.setAttribute("href", u.toString());
    } catch (e) { /* laat de link zoals hij is */ }
  });

  // Op de landingspagina zelf staat de korting al groot in beeld: geen balkje.
  if (document.body.classList.contains("uitgenodigd")) return;
  var PAD = { nl: "uitgenodigd/", en: "en/invited/", es: "es/invitacion/", de: "de/eingeladen/" };
  var cfg = window.NESTMUNDO || {};
  if (!T || !cfg.supabaseUrl || !cfg.supabaseKey) return;
  var headers = { "Content-Type": "application/json", apikey: cfg.supabaseKey };
  if (cfg.supabaseKey.indexOf("eyJ") === 0) headers.Authorization = "Bearer " + cfg.supabaseKey;
  fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/rest/v1/rpc/aanbreng_code_controleren", {
    method: "POST", headers: headers, body: JSON.stringify({ p_code: code }), credentials: "omit"
  }).then(function (r) { return r.ok ? r.json() : null; }).then(function (x) {
    if (!x || !x.geldig || !(x.korting_centen > 0)) return;
    var k = (x.korting_centen / 100).toLocaleString(lang, { style: "currency", currency: "EUR", minimumFractionDigits: x.korting_centen % 100 ? 2 : 0 });
    var balk = document.createElement("div");
    balk.className = "ref-balk";
    balk.setAttribute("role", "status");
    var p = document.createElement("a");
    p.href = "/" + (PAD[lang] || PAD.en) + "?ref=" + encodeURIComponent(x.code);
    p.style.color = "inherit";
    p.textContent = "🎁 " + T[0].replace("{c}", x.code).replace("{k}", k) + " →";
    var dicht = document.createElement("button");
    dicht.type = "button"; dicht.textContent = "×"; dicht.setAttribute("aria-label", T[1]);
    dicht.onclick = function () { balk.remove(); };
    balk.appendChild(p); balk.appendChild(dicht);
    document.body.appendChild(balk);
  }).catch(function () {});
})();
