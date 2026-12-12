// Aanmelding voor het partnerprogramma (partners/, en/partners/, es/socios/, de/partner/).
// Schrijft naar de tabel aanbreng_aanmeldingen. Bestaat die tabel nog niet, dan komt de aanmelding op de
// wachtlijst (met 'partner' in bron), zodat er niets verloren gaat.
(function () {
  var form = document.getElementById("partner-form");
  if (!form) return;
  var msg = document.getElementById("partner-melding");
  var knop = form.querySelector("button[type=submit]");
  var t = JSON.parse(document.getElementById("partner-teksten").textContent);
  var cfg = window.NESTMUNDO || {};

  function toon(soort, tekst) { msg.className = "melding " + soort; msg.textContent = tekst; }
  function post(tabel, rij, headers) {
    return fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/rest/v1/" + tabel, { method: "POST", headers: headers, body: JSON.stringify(rij) });
  }
  function meld(headers) {
    try {
      fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/functions/v1/testgezin-melding", {
        method: "POST", headers: { "Content-Type": "application/json", apikey: headers.apikey }, body: "{}", keepalive: true
      }).catch(function () {});
    } catch (e) { /* negeren */ }
  }
  function tekst(d, naam, max) { return String(d.get(naam) || "").trim().slice(0, max) || null; }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var d = new FormData(form);
    if (d.get("website")) { toon("ok", t.ok); form.reset(); return; } // honeypot: bots
    if (!cfg.supabaseUrl || !cfg.supabaseKey) { toon("fout", t.nietActief); return; }
    var code = String(d.get("gewenste_code") || "").replace(/[^A-Za-z0-9]/g, "").slice(0, 20);
    var rij = {
      naam: tekst(d, "naam", 80),
      email: String(d.get("email") || "").trim().toLowerCase(),
      bedrijf: tekst(d, "bedrijf", 120),
      btw_nummer: tekst(d, "btw_nummer", 40),
      kanaal: d.get("kanaal"),
      link: tekst(d, "link", 300),
      bereik: tekst(d, "bereik", 80),
      gewenste_code: code.length >= 4 ? code : null,
      bericht: tekst(d, "bericht", 1000),
      taal: t.taal || "nl",
      toestemming: d.get("toestemming") === "ja"
    };
    var headers = { "Content-Type": "application/json", apikey: cfg.supabaseKey, Prefer: "return=minimal" };
    if (cfg.supabaseKey.indexOf("eyJ") === 0) headers.Authorization = "Bearer " + cfg.supabaseKey;

    knop.disabled = true;
    post("aanbreng_aanmeldingen", rij, headers).then(function (res) {
      if (res.status !== 404) return res;
      var bron = ["partner", rij.kanaal, rij.bedrijf || "", rij.btw_nummer || "", rij.link || ""].filter(Boolean).join(" | ");
      return post("wachtlijst", {
        email: rij.email, voornaam: rij.naam, soort: "wachtlijst", regio: (rij.bedrijf || "").slice(0, 80) || null,
        taal: rij.taal === "de" ? "en" : rij.taal, bron: bron.slice(0, 200), toestemming: rij.toestemming
      }, headers);
    }).then(function (res) {
      if (res.ok || res.status === 409) { toon("ok", t.ok); form.reset(); if (res.ok) meld(headers); }
      else { return res.text().then(function (x) { console.warn(x); toon("fout", t.fout); }); }
    }).catch(function () {
      toon("fout", t.fout);
    }).then(function () { knop.disabled = false; });
  });
})();
