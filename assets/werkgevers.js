// Offerteaanvraag voor werkgevers (werkgevers/, en/employers/, es/empresas/, de/arbeitgeber/).
// Schrijft naar de tabel werkgever_offertes. Bestaat die tabel nog niet, dan komt de aanvraag op de
// wachtlijst (met 'werkgever' in bron), zodat er niets verloren gaat.
(function () {
  var form = document.getElementById("offerte-form");
  if (!form) return;
  var msg = document.getElementById("offerte-melding");
  var knop = form.querySelector("button[type=submit]");
  var t = JSON.parse(document.getElementById("offerte-teksten").textContent);
  var cfg = window.NESTMUNDO || {};

  function toon(soort, tekst) {
    msg.className = "melding " + soort;
    msg.textContent = tekst;
  }
  function post(tabel, rij, headers) {
    return fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/rest/v1/" + tabel, {
      method: "POST", headers: headers, body: JSON.stringify(rij)
    });
  }
  // Seintje naar het team (pushbericht in beheer). Mag mislukken: de aanvraag staat al in de database.
  function meld(headers) {
    try {
      fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/functions/v1/testgezin-melding", {
        method: "POST", headers: { "Content-Type": "application/json", apikey: headers.apikey }, body: "{}", keepalive: true
      }).catch(function () {});
    } catch (e) { /* negeren */ }
  }
  function tekst(d, naam, max) {
    return String(d.get(naam) || "").trim().slice(0, max) || null;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var d = new FormData(form);
    if (d.get("website")) { toon("ok", t.ok); form.reset(); return; } // honeypot: bots
    if (!cfg.supabaseUrl || !cfg.supabaseKey) { toon("fout", t.nietActief); return; }

    var aantal = parseInt(d.get("aantal"), 10);
    var rij = {
      bedrijf: tekst(d, "bedrijf", 120),
      naam: tekst(d, "naam", 80),
      functie: tekst(d, "functie", 80),
      email: String(d.get("email") || "").trim().toLowerCase(),
      telefoon: tekst(d, "telefoon", 40),
      staffel: d.get("staffel"),
      aantal_gezinnen: aantal > 0 && aantal <= 100000 ? aantal : null,
      landen: tekst(d, "landen", 200),
      bericht: tekst(d, "bericht", 1000),
      taal: t.taal || "nl",
      bron: (location.search || "").slice(0, 200) || null,
      toestemming: d.get("toestemming") === "ja"
    };
    var headers = { "Content-Type": "application/json", apikey: cfg.supabaseKey, Prefer: "return=minimal" };
    if (cfg.supabaseKey.indexOf("eyJ") === 0) headers.Authorization = "Bearer " + cfg.supabaseKey;

    knop.disabled = true;
    post("werkgever_offertes", rij, headers).then(function (res) {
      if (res.status !== 404) return res;
      // Tabel bestaat nog niet: bewaar de kern op de wachtlijst.
      var bron = ["werkgever", rij.staffel, rij.aantal_gezinnen ? rij.aantal_gezinnen + " gezinnen" : "", rij.bedrijf,
                  rij.telefoon || "", rij.landen || ""].filter(Boolean).join(" | ");
      return post("wachtlijst", {
        email: rij.email, voornaam: rij.naam, soort: "wachtlijst", regio: rij.bedrijf.slice(0, 80),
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
