// Eigen bezoekersteller van Nestmundo (geen Google Analytics, geen Hotjar).
// - Geen cookies, geen localStorage, geen IP-adres, geen ID: elke paginaweergave staat los.
// - We bewaren: welke pagina, taal, van welke site je kwam (alleen het domein), soort apparaat,
//   tijdzone, hoe lang en hoe ver je scrolde, en waar op de pagina geklikt is (nooit wat je typt).
// - Staat "Do Not Track" of "Global Privacy Control" aan in je browser, dan meten we niets.
// - De cijfers staan in onze eigen database (Supabase, Frankfurt) en alleen het team ziet ze, opgeteld.
(function () {
  var cfg = window.NESTMUNDO || {};
  var nav = navigator;
  if (!cfg.supabaseUrl || !cfg.supabaseKey) return;
  if (!/(^|\.)nestmundo\.com$/.test(location.hostname)) return;
  if (window.top !== window) return; // bv. de heatmap in Beheer
  if (nav.webdriver || /bot|crawl|spider|slurp|headless|lighthouse|preview/i.test(nav.userAgent || "")) return;
  if (nav.globalPrivacyControl === true || nav.doNotTrack === "1" || window.doNotTrack === "1") return;

  var basis = cfg.supabaseUrl.replace(/\/$/, "") + "/rest/v1/rpc/";
  var headers = { "Content-Type": "application/json", apikey: cfg.supabaseKey };
  if (cfg.supabaseKey.indexOf("eyJ") === 0) headers.Authorization = "Bearer " + cfg.supabaseKey;
  function stuur(fn, body, blijf) {
    try {
      return fetch(basis + fn, { method: "POST", headers: headers, body: JSON.stringify(body), keepalive: !!blijf, credentials: "omit" });
    } catch (e) { return null; }
  }

  var doc = document.documentElement;
  var breedte = doc.clientWidth || window.innerWidth;
  var apparaat = breedte < 600 ? "telefoon" : breedte < 1024 ? "tablet" : "computer";

  var verwijzer = null, nieuw = true;
  try {
    if (document.referrer) {
      var r = new URL(document.referrer);
      if (r.hostname === location.hostname) nieuw = false;
      else verwijzer = r.hostname.replace(/^www\./, "");
    }
  } catch (e) {}

  var q = new URLSearchParams(location.search);
  var bron = (q.get("utm_source") || q.get("ref") || "").toLowerCase().replace(/[^a-z0-9._-]/g, "").slice(0, 60) || null;
  var tz = null;
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || null; } catch (e) {}

  var id = null, sleutel = null;
  var p = stuur("website_meet_start", {
    p_pad: location.pathname.slice(0, 200),
    p_taal: (doc.lang || "").slice(0, 2),
    p_verwijzer: verwijzer,
    p_bron: bron,
    p_apparaat: apparaat,
    p_nieuw: nieuw,
    p_tijdzone: tz,
    p_breedte: breedte
  });
  if (p) p.then(function (res) { return res.ok ? res.json() : null; })
    .then(function (d) { if (d && d.id) { id = d.id; sleutel = d.sleutel; } })
    .catch(function () {});

  // Zichtbare tijd op de pagina
  var zichtbaar = 0, sinds = document.visibilityState === "visible" ? Date.now() : 0;
  function duur() { return Math.round((zichtbaar + (sinds ? Date.now() - sinds : 0)) / 1000); }

  // Hoe ver naar beneden
  function hoogte() { return Math.max(doc.scrollHeight, document.body ? document.body.scrollHeight : 0); }
  var scroll = 0;
  function meetScroll() {
    var h = hoogte();
    if (h > 0) scroll = Math.max(scroll, Math.min(100, Math.round(((window.scrollY + window.innerHeight) / h) * 100)));
  }
  window.addEventListener("scroll", meetScroll, { passive: true });
  meetScroll();

  // Klikken: alleen de plek en welke knop of link, nooit ingevulde tekst
  var klikken = [];
  function doel(el) {
    var t = el && el.closest ? el.closest("a,button,summary,label,input,select,textarea,[role=button]") : null;
    if (!t) return null;
    var tag = t.tagName.toLowerCase();
    if (tag === "a") {
      try {
        var u = new URL(t.href, location.href);
        return ("a " + (u.hostname === location.hostname ? u.pathname + u.hash : u.hostname)).slice(0, 80);
      } catch (e) { return "a"; }
    }
    if (tag === "input" || tag === "select" || tag === "textarea") return (tag + " " + (t.name || t.type || "")).trim().slice(0, 80);
    return (tag + " " + (t.getAttribute("aria-label") || t.textContent || "").replace(/\s+/g, " ").trim().slice(0, 50)).trim().slice(0, 80);
  }
  document.addEventListener("click", function (e) {
    if (klikken.length >= 50) return;
    var w = doc.scrollWidth || breedte, h = hoogte();
    if (!w || !h) return;
    klikken.push({
      x: Math.round((e.pageX / w) * 1000),
      y: Math.round((e.pageY / h) * 1000),
      doel: doel(e.target)
    });
  }, { capture: true, passive: true });

  function verstuur() {
    if (!id) return;
    meetScroll();
    var k = klikken; klikken = [];
    stuur("website_meet_einde", {
      p_id: id, p_sleutel: sleutel, p_duur: duur(), p_scroll: scroll, p_hoogte: hoogte(), p_klikken: k
    }, true);
  }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") {
      if (sinds) { zichtbaar += Date.now() - sinds; sinds = 0; }
      verstuur();
    } else if (!sinds) {
      sinds = Date.now();
    }
  });
  window.addEventListener("pagehide", function () { if (document.visibilityState !== "hidden") verstuur(); });
})();
