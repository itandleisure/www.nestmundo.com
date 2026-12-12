// Nesto vliegt langs de route mee terwijl je naar beneden scrolt.
(function () {
  var r = document.querySelector(".reis-route");
  if (!r) return;
  function zet() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var f = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    r.style.setProperty("--f", f.toFixed(4));
    r.style.setProperty("--p", (f * 100).toFixed(2) + "%");
  }
  window.addEventListener("scroll", zet, { passive: true });
  window.addEventListener("resize", zet);
  zet();
})();
