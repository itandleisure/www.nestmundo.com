(function () {
  var form = document.getElementById("wachtlijst-form");
  if (!form) return;
  var msg = document.getElementById("wachtlijst-melding");
  var knop = form.querySelector("button[type=submit]");
  var t = JSON.parse(document.getElementById("wachtlijst-teksten").textContent);
  var cfg = window.NESTMUNDO || {};

  function toon(soort, tekst) {
    msg.className = "melding " + soort;
    msg.textContent = tekst;
  }

  // Voorkeuze via knoppen als "Word founder-gezin" (#aanmelden?soort=founder werkt niet bij ankers, dus data-attribuut)
  document.querySelectorAll("[data-soort]").forEach(function (a) {
    a.addEventListener("click", function () {
      var r = form.querySelector('input[name=soort][value="' + a.getAttribute("data-soort") + '"]');
      if (r) r.checked = true;
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var d = new FormData(form);
    if (d.get("website")) { toon("ok", t.ok); form.reset(); return; } // honeypot: bots

    if (!cfg.supabaseUrl || !cfg.supabaseKey) {
      toon("fout", t.nietActief);
      return;
    }
    var kinderen = parseInt(d.get("kinderen"), 10);
    var rij = {
      email: String(d.get("email") || "").trim().toLowerCase(),
      voornaam: String(d.get("voornaam") || "").trim() || null,
      soort: d.get("soort") || "wachtlijst",
      verhuisplan: d.get("verhuisplan") || null,
      regio: d.get("regio") || null,
      kinderen: isNaN(kinderen) ? null : kinderen,
      taal: document.documentElement.lang || "nl",
      bron: (location.search || "").slice(0, 200) || null,
      toestemming: d.get("toestemming") === "ja"
    };
    var headers = {
      "Content-Type": "application/json",
      apikey: cfg.supabaseKey,
      Prefer: "return=minimal"
    };
    if (cfg.supabaseKey.indexOf("eyJ") === 0) headers.Authorization = "Bearer " + cfg.supabaseKey;

    knop.disabled = true;
    var stuur = function (r) {
      return fetch(cfg.supabaseUrl.replace(/\/$/, "") + "/rest/v1/wachtlijst", {
        method: "POST",
        headers: headers,
        body: JSON.stringify(r)
      });
    };
    stuur(rij).then(function (res) {
      // Kent de database deze taal nog niet (bijv. Duits), dan bewaren we Engels en zetten de taal in "bron".
      if (res.status === 400 && rij.taal !== "en") {
        return res.clone().text().then(function (x) {
          if (x.indexOf("23514") === -1 || x.indexOf("taal") === -1) return res;
          var r2 = Object.assign({}, rij, { taal: "en", bron: ("taal:" + rij.taal + " " + (rij.bron || "")).trim().slice(0, 200) });
          return stuur(r2);
        });
      }
      return res;
    }).then(function (res) {
      if (res.ok) { toon("ok", t.ok); form.reset(); }
      else if (res.status === 409) { toon("ok", t.dubbel); form.reset(); }
      else { return res.text().then(function (x) { console.warn(x); toon("fout", t.fout); }); }
    }).catch(function () {
      toon("fout", t.fout);
    }).then(function () { knop.disabled = false; });
  });
})();
