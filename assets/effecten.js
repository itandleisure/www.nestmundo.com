// Zachte animaties: elementen met class "reveal" schuiven in beeld; de kop krijgt een schaduw na scrollen.
(function () {
  var kop = document.querySelector("header.top");
  function scroll() { if (kop) kop.classList.toggle("gescrold", window.scrollY > 10); }
  window.addEventListener("scroll", scroll, { passive: true }); scroll();

  var els = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    els.forEach(function (el) { el.classList.add("zichtbaar"); });
    return;
  }
  var io = new IntersectionObserver(function (items) {
    items.forEach(function (it) {
      if (it.isIntersecting) { it.target.classList.add("zichtbaar"); io.unobserve(it.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
  els.forEach(function (el) { io.observe(el); });
})();
