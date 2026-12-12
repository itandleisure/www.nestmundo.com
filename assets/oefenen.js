// Gratis oefenen op de website: tafels, topografie, vlaggen en hoofdsteden.
// Alles draait in de browser: geen account, geen reclame, geen verzoeken naar andere servers.
// Na het laden werkt een oefening ook zonder internet (vlaggen worden vooraf ingeladen).
// De teksten komen uit tools/oefenen.py (via data-oefen), niet uit deze code.
(function () {
  "use strict";
  var el = document.querySelector("[data-oefen]");
  if (!el) return;
  var C = JSON.parse(el.getAttribute("data-oefen"));
  var T = C.t;
  var KAARTEN = C.kaarten ? JSON.parse(document.getElementById("oefen-kaarten").textContent) : {};
  var SVGNS = "http://www.w3.org/2000/svg";

  function h(tag, attrs, kids) {
    var n = document.createElement(tag);
    for (var k in attrs || {}) {
      if (k === "tekst") n.textContent = attrs[k];
      else if (k === "klik") n.addEventListener("click", attrs[k]);
      else n.setAttribute(k, attrs[k]);
    }
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function s(tag, attrs) {
    var n = document.createElementNS(SVGNS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    return n;
  }
  function schud(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = a[i]; a[i] = a[j]; a[j] = x; }
    return a;
  }
  function f(sjabloon, w) { return sjabloon.replace(/\{(\w+)\}/g, function (_, k) { return w[k]; }); }
  function tijd(ms) { var sec = Math.round(ms / 1000); return Math.floor(sec / 60) + ":" + ("0" + (sec % 60)).slice(-2); }

  // ---------- keuzes op het startscherm ----------
  var staat = { set: C.sets[0].id, aantal: C.aantal || 10, tafels: (C.tafels || []).slice() };

  function startscherm() {
    el.innerHTML = "";
    var kaart = h("div", { class: "oefen-kaart oefen-start" });
    kaart.appendChild(h("h2", { tekst: T.start_kop }));
    if (C.soort === "tafels") {
      kaart.appendChild(h("p", { class: "oefen-label", tekst: T.kies_tafels }));
      var rij = h("div", { class: "oefen-chips", role: "group", "aria-label": T.kies_tafels });
      for (var n = 1; n <= 10; n++) (function (n) {
        var b = h("button", { type: "button", class: "oefen-chip", "aria-pressed": staat.tafels.indexOf(n) >= 0 ? "true" : "false", tekst: String(n) });
        b.addEventListener("click", function () {
          var i = staat.tafels.indexOf(n);
          if (i >= 0) { if (staat.tafels.length > 1) staat.tafels.splice(i, 1); } else staat.tafels.push(n);
          startscherm();
        });
        rij.appendChild(b);
      })(n);
      kaart.appendChild(rij);
    } else if (C.sets.length > 1) {
      kaart.appendChild(h("p", { class: "oefen-label", tekst: T.kies_set }));
      var sets = h("div", { class: "oefen-chips breed", role: "group", "aria-label": T.kies_set });
      C.sets.forEach(function (st) {
        sets.appendChild(h("button", { type: "button", class: "oefen-chip", "aria-pressed": st.id === staat.set ? "true" : "false", tekst: st.naam,
          klik: function () { staat.set = st.id; startscherm(); } }));
      });
      kaart.appendChild(sets);
    }
    kaart.appendChild(h("p", { class: "oefen-label", tekst: T.kies_aantal }));
    var aantal = h("div", { class: "oefen-chips", role: "group", "aria-label": T.kies_aantal });
    [10, 20].forEach(function (a) {
      aantal.appendChild(h("button", { type: "button", class: "oefen-chip", "aria-pressed": a === staat.aantal ? "true" : "false", tekst: f(T.vragen, { n: a }),
        klik: function () { staat.aantal = a; startscherm(); } }));
    });
    kaart.appendChild(aantal);
    kaart.appendChild(h("button", { type: "button", class: "btn groot oefen-go", tekst: T.start, klik: function () { begin(); } }));
    el.appendChild(kaart);
  }

  // ---------- vragen maken ----------
  function huidigeSet() { return C.sets.filter(function (x) { return x.id === staat.set; })[0] || C.sets[0]; }

  function maakVragen(n) {
    var lijst = [];
    if (C.soort === "tafels") {
      var paren = [];
      staat.tafels.forEach(function (t) { for (var i = 1; i <= 10; i++) paren.push([i, t]); });
      var pot = [];
      while (pot.length < n) pot = pot.concat(schud(paren));
      return pot.slice(0, n).map(function (p) { return { soort: "som", a: p[0], b: p[1], goed: p[0] * p[1], tekst: p[0] + " × " + p[1] }; });
    }
    var st = huidigeSet();
    var items = st.items;
    var pot2 = [];
    while (pot2.length < n) pot2 = pot2.concat(schud(items));
    pot2 = pot2.slice(0, n);
    pot2.forEach(function (it) {
      if (st.type === "tik") lijst.push({ soort: "tik", kaart: st.kaart, id: it.id, naam: it.naam, tekst: f(T.tik_vraag, { naam: it.naam }) });
      else if (st.type === "punt") lijst.push({ soort: "punt", kaart: st.kaart, punt: it, goed: it.naam, tekst: T.punt_vraag, opties: opties(it.naam, items.map(function (x) { return x.naam; })) });
      else lijst.push({ soort: "keuze", beeld: it.beeld, alt: it.alt, tekst: it.vraag, goed: it.goed, opties: opties(it.goed, (it.groep || items).map(function (x) { return x.goed; })) });
    });
    return lijst;
  }
  function opties(goed, alle) {
    var rest = schud(alle.filter(function (x, i) { return x !== goed && alle.indexOf(x) === i; })).slice(0, 3);
    return schud(rest.concat([goed]));
  }

  // ---------- de ronde ----------
  var ronde;
  function uniekeFouten() {
    var gezien = {};
    return ronde.fouten.filter(function (x) { var k = x.v.tekst + "|" + (x.v.naam || ""); if (gezien[k]) return false; gezien[k] = 1; return true; });
  }
  function begin(alleenFouten) {
    var vragen = alleenFouten ? schud(uniekeFouten().map(function (x) { return JSON.parse(JSON.stringify(x.v)); })) : maakVragen(staat.aantal);
    vragen.forEach(function (v) { v.herhaald = false; });
    ronde = { vragen: vragen, i: 0, goed: 0, fouten: [], start: Date.now() };
    // vlaggen alvast inladen, zodat de ronde ook zonder internet doorloopt
    vragen.forEach(function (v) { if (v.beeld) { var im = new Image(); im.src = v.beeld; } });
    vraag();
  }

  function kop(v) {
    var balk = h("div", { class: "oefen-voortgang", role: "progressbar", "aria-valuemin": "0", "aria-valuemax": String(ronde.vragen.length), "aria-valuenow": String(ronde.i) });
    balk.appendChild(h("i", { style: "width:" + (100 * ronde.i / ronde.vragen.length) + "%" }));
    return h("div", { class: "oefen-kop" }, [
      h("span", { tekst: f(T.vraag_van, { i: ronde.i + 1, n: ronde.vragen.length }) }),
      h("span", { class: "oefen-score", tekst: f(T.score, { n: ronde.goed }) }),
      balk
    ]);
  }

  function vraag() {
    if (ronde.i >= ronde.vragen.length) return einde();
    var v = ronde.vragen[ronde.i];
    el.innerHTML = "";
    var kaart = h("div", { class: "oefen-kaart oefen-vraag" });
    kaart.appendChild(kop(v));
    var meld = h("p", { class: "oefen-melding", "aria-live": "polite" });
    if (v.soort === "som") somVraag(kaart, v, meld);
    else if (v.soort === "tik") tikVraag(kaart, v, meld);
    else keuzeVraag(kaart, v, meld);
    kaart.appendChild(meld);
    el.appendChild(kaart);
    var focus = kaart.querySelector("[data-focus]");
    if (focus) focus.focus({ preventScroll: true });
    if (ronde.i === 0) el.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  function antwoord(v, ok, gegeven, meld) {
    if (ok) { ronde.goed++; meld.textContent = T.goed; meld.className = "oefen-melding goed"; }
    else {
      meld.textContent = f(T.fout, { goed: v.goed !== undefined ? v.goed : v.naam });
      meld.className = "oefen-melding fout";
      ronde.fouten.push({ v: v, gegeven: gegeven });
      // Niveau past zich aan: een fout komt later in de ronde nog een keer terug (in plaats van een nieuwe vraag).
      var rest = ronde.vragen.length - ronde.i - 1;
      if (!v.herhaald && rest >= 3) {
        var kopie = JSON.parse(JSON.stringify(v)); kopie.herhaald = true;
        if (kopie.opties) kopie.opties = schud(kopie.opties);
        ronde.vragen.splice(ronde.i + 3, 0, kopie); ronde.vragen.pop();
      }
    }
    setTimeout(function () { ronde.i++; vraag(); }, ok ? 900 : 2200);
  }

  // tafels: een groot getallenpaneel voor de tablet, en het toetsenbord werkt ook
  function somVraag(kaart, v, meld) {
    var invoer = "";
    var scherm = h("output", { class: "oefen-invoer", "aria-label": T.jouw_antwoord, tekst: "?" });
    kaart.appendChild(h("div", { class: "oefen-som" }, [h("span", { tekst: v.tekst + " = " }), scherm]));
    var klaar = false;
    function zet(x) { if (klaar) return; invoer = x.slice(0, 3); scherm.textContent = invoer || "?"; }
    function ok() {
      if (klaar || !invoer) return;
      klaar = true;
      var goed = parseInt(invoer, 10) === v.goed;
      scherm.classList.add(goed ? "goed" : "fout");
      document.removeEventListener("keydown", toets);
      antwoord(v, goed, invoer, meld);
    }
    function toets(e) {
      if (/^[0-9]$/.test(e.key)) { zet(invoer + e.key); e.preventDefault(); }
      else if (e.key === "Backspace") { zet(invoer.slice(0, -1)); e.preventDefault(); }
      else if (e.key === "Enter") { ok(); e.preventDefault(); }
    }
    document.addEventListener("keydown", toets);
    var pad = h("div", { class: "oefen-pad" });
    "1234567890".split("").forEach(function (c) {
      pad.appendChild(h("button", { type: "button", tekst: c, klik: function () { zet(invoer + c); } }));
    });
    pad.appendChild(h("button", { type: "button", class: "wis", "aria-label": T.wissen, tekst: "⌫", klik: function () { zet(invoer.slice(0, -1)); } }));
    pad.appendChild(h("button", { type: "button", class: "ok", "data-focus": "1", tekst: T.ok, klik: ok }));
    kaart.appendChild(pad);
  }

  function kaartSvg(k) {
    var svg = s("svg", { viewBox: "0 0 " + k.w + " " + k.h, class: "oefen-svg", role: "img", "aria-label": T.landkaart });
    svg.appendChild(s("rect", { class: "zee", x: 0, y: 0, width: k.w, height: k.h }));
    k.achter.forEach(function (d) { svg.appendChild(s("path", { class: "achter", d: d })); });
    k.gebieden.forEach(function (g) { var p = s("path", { class: "gebied", d: g.d, "data-id": g.id }); svg.appendChild(p); });
    if (k.kader) svg.appendChild(s("rect", { class: "kader", x: k.kader[0], y: k.kader[1], width: k.kader[2], height: k.kader[3], rx: 8 }));
    return svg;
  }
  function label(svg, k, g) {
    var t = s("text", { x: g.x, y: g.y, class: "naam", "font-size": k.w / 28 });
    t.textContent = g.naam;
    svg.appendChild(t);
  }

  function tikVraag(kaart, v, meld) {
    var k = KAARTEN[v.kaart];
    kaart.appendChild(h("p", { class: "oefen-vraagtekst", tekst: v.tekst }));
    var svg = kaartSvg(k);
    var klaar = false;
    svg.addEventListener("click", function (e) {
      var p = e.target.closest ? e.target.closest(".gebied") : null;
      if (klaar || !p) return;
      klaar = true;
      var id = p.getAttribute("data-id");
      var ok = id === v.id;
      var doel = svg.querySelector('.gebied[data-id="' + CSS.escape(v.id) + '"]');
      doel.classList.add("goed");
      if (!ok) {
        p.classList.add("fout");
        k.gebieden.forEach(function (g) { if (g.id === v.id) label(svg, k, g); });
      }
      var gekozen = k.gebieden.filter(function (g) { return g.id === id; })[0];
      antwoord(v, ok, gekozen ? gekozen.naam : "", meld);
    });
    kaart.appendChild(h("div", { class: "oefen-kaartvak" }, [svg]));
  }

  function keuzeVraag(kaart, v, meld) {
    kaart.appendChild(h("p", { class: "oefen-vraagtekst", tekst: v.tekst }));
    if (v.soort === "punt") {
      var k = KAARTEN[v.kaart];
      var svg = kaartSvg(k);
      var r = k.w / 90;
      var g = s("g", { class: "punt", transform: "translate(" + v.punt.x + " " + v.punt.y + ")" });
      g.appendChild(s("circle", { class: "golf", r: r * 2.4 }));
      g.appendChild(s("circle", { class: "stip", r: r }));
      svg.appendChild(g);
      kaart.appendChild(h("div", { class: "oefen-kaartvak" }, [svg]));
    }
    if (v.beeld) kaart.appendChild(h("img", { class: "oefen-vlag", src: v.beeld, alt: T.vlag_alt, width: "320", height: "240" }));
    var rij = h("div", { class: "oefen-opties" });
    var klaar = false;
    v.opties.forEach(function (o, i) {
      var b = h("button", { type: "button", class: "oefen-optie", tekst: o });
      if (i === 0) b.setAttribute("data-focus", "1");
      b.addEventListener("click", function () {
        if (klaar) return;
        klaar = true;
        var ok = o === v.goed;
        b.classList.add(ok ? "goed" : "fout");
        if (!ok) rij.querySelectorAll("button").forEach(function (x) { if (x.textContent === v.goed) x.classList.add("goed"); });
        antwoord(v, ok, o, meld);
      });
      rij.appendChild(b);
    });
    kaart.appendChild(rij);
  }

  function einde() {
    el.innerHTML = "";
    var n = ronde.vragen.length, g = ronde.goed;
    var deel = g / n;
    var kaart = h("div", { class: "oefen-kaart oefen-einde" });
    kaart.appendChild(h("div", { class: "oefen-sterren", "aria-hidden": "true", tekst: deel >= .9 ? "★★★" : deel >= .7 ? "★★☆" : deel >= .4 ? "★☆☆" : "☆☆☆" }));
    kaart.appendChild(h("h2", { tekst: f(T.uitslag, { g: g, n: n }) }));
    kaart.appendChild(h("p", { class: "zacht", tekst: (deel >= .9 ? T.top : deel >= .7 ? T.goed_bezig : T.oefenen) + " " + f(T.tijd, { t: tijd(Date.now() - ronde.start) }) }));
    if (ronde.fouten.length) {
      kaart.appendChild(h("h3", { tekst: T.fouten_kop }));
      var ul = h("ul", { class: "oefen-fouten" });
      uniekeFouten().forEach(function (x) {
        var v = x.v;
        var vr = v.soort === "som" ? v.tekst + " = " + v.goed : v.soort === "tik" ? v.naam : v.soort === "punt" ? v.goed : v.tekst + " " + v.goed;
        ul.appendChild(h("li", {}, [h("b", { tekst: vr }), h("span", { class: "zacht", tekst: x.gegeven ? " · " + f(T.jij, { a: x.gegeven }) : "" })]));
      });
      kaart.appendChild(ul);
    }
    var knoppen = h("div", { class: "oefen-knoppen" });
    knoppen.appendChild(h("button", { type: "button", class: "btn groot", tekst: T.opnieuw, klik: function () { begin(); } }));
    if (ronde.fouten.length) knoppen.appendChild(h("button", { type: "button", class: "btn zacht", tekst: T.fouten_oefenen, klik: function () { begin(true); } }));
    knoppen.appendChild(h("button", { type: "button", class: "btn zacht", tekst: T.ander, klik: startscherm }));
    kaart.appendChild(knoppen);
    if (T.app) kaart.appendChild(h("p", { class: "oefen-app zacht", tekst: T.app }));
    el.appendChild(kaart);
  }

  startscherm();
})();
