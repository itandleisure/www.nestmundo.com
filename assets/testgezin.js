// Aanmeldformulier voor testgezinnen (testgezin/). Schrijft naar de tabel testgezinnen.
// Bestaat die tabel nog niet (supabase/testgezinnen.sql nog niet uitgevoerd), dan komt de aanmelding
// als founder-gezin op de wachtlijst, zodat er niets verloren gaat.
(function () {
  var form = document.getElementById("testgezin-form");
  if (!form) return;
  var msg = document.getElementById("testgezin-melding");
  var knop = form.querySelector("button[type=submit]");
  var t = JSON.parse(document.getElementById("testgezin-teksten").textContent);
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

  // Seintje naar het team (pushbericht in beheer). Mag mislukken: de aanmelding staat al in de database.
  function meld(headers) {
    try {
      fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/functions/v1/testgezin-melding", {
        method: "POST", headers: { "Content-Type": "application/json", apikey: headers.apikey }, body: "{}", keepalive: true
      }).catch(function () {});
    } catch (e) { /* negeren */ }
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var d = new FormData(form);
    if (d.get("website")) { toon("ok", t.ok); form.reset(); return; } // honeypot: bots
    var leeftijden = d.getAll("leeftijden");
    if (!leeftijden.length) { toon("fout", t.vol); return; }
    if (!cfg.supabaseUrl || !cfg.supabaseKey) { toon("fout", t.nietActief); return; }

    var rij = {
      email: String(d.get("email") || "").trim().toLowerCase(),
      voornaam: String(d.get("voornaam") || "").trim() || null,
      fase: d.get("fase") || null,
      regio: d.get("regio") || null,
      leeftijden: leeftijden,
      zorg: String(d.get("zorg") || "").trim().slice(0, 600) || null,
      gesprek: d.get("gesprek") === "ja",
      bron: (location.search || "").slice(0, 200) || null,
      toestemming: d.get("toestemming") === "ja"
    };
    var headers = { "Content-Type": "application/json", apikey: cfg.supabaseKey, Prefer: "return=minimal" };
    if (cfg.supabaseKey.indexOf("eyJ") === 0) headers.Authorization = "Bearer " + cfg.supabaseKey;

    knop.disabled = true;
    post("testgezinnen", rij, headers).then(function (res) {
      if (res.status !== 404) return res;
      // Tabel bestaat nog niet: bewaar als founder-gezin op de wachtlijst (zonder de open vraag).
      return post("wachtlijst", {
        email: rij.email, voornaam: rij.voornaam, soort: "founder",
        verhuisplan: rij.fase === "nog-in-nl" ? "binnen-6-maanden" : "al-verhuisd",
        regio: "Spanje", taal: "nl", bron: ("testgezin " + (rij.bron || "")).trim().slice(0, 200),
        toestemming: rij.toestemming
      }, headers);
    }).then(function (res) {
      if (res.ok) { toon("ok", t.ok); form.reset(); meld(headers); }
      else if (res.status === 409) { toon("ok", t.dubbel); form.reset(); }
      else { return res.text().then(function (x) { console.warn(x); toon("fout", t.fout); }); }
    }).catch(function () {
      toon("fout", t.fout);
    }).then(function () { knop.disabled = false; });
  });
})();
