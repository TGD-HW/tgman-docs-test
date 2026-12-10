// Fallback for plain `zensical serve`: make the language selector keep the current page,
// e.g. /tgmanGH/Manual/.../mark.html  <->  /tgmanGH/en/Manual/.../mark.html
(function () {
  function rewrite() {
    var links = document.querySelectorAll("a.md-select__link[hreflang]");
    if (!links.length) return;
    // tools/build_i18n.py already points the links at the current page: nothing to do
    for (var i = 0; i < links.length; i++) if (!/\/$/.test(links[i].getAttribute("href"))) return;
    var lang = document.documentElement.lang;
    var roots = {};
    links.forEach(function (a) { roots[a.hreflang] = new URL(a.href, location.href).pathname; });
    var here = roots[lang];
    if (!here || location.pathname.indexOf(here) !== 0) return;
    var rest = location.pathname.slice(here.length) + location.hash;
    links.forEach(function (a) { a.href = roots[a.hreflang] + rest; });
  }
  if (typeof document$ !== "undefined") document$.subscribe(rewrite);  // instant navigation
  else document.addEventListener("DOMContentLoaded", rewrite);
})();
