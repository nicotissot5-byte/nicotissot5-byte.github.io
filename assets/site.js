// Schéma bloc : un bloc choisi éclaire les projets qui le démontrent.
(function () {
  var chain = document.querySelector(".chain");
  var shown = document.getElementById("shown");
  if (!chain || !shown) return;
  var blocks = Array.prototype.slice.call(chain.querySelectorAll(".blk"));
  var apps = Array.prototype.slice.call(document.querySelectorAll(".app[data-blocks]"));

  function render(key) {
    blocks.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.k === key)); });
    apps.forEach(function (a) { a.classList.toggle("lit", !!key && a.dataset.blocks.split(" ").indexOf(key) > -1); });
    shown.textContent = "";
    if (!key) {
      var p0 = document.createElement("p");
      p0.textContent = shown.dataset.empty;
      shown.appendChild(p0);
      return;
    }
    var p = document.createElement("p");
    p.textContent = shown.dataset.label;
    var ul = document.createElement("ul");
    apps.forEach(function (a) {
      if (a.dataset.blocks.split(" ").indexOf(key) < 0) return;
      var li = document.createElement("li");
      var link = document.createElement("a");
      link.href = "#" + a.id;
      link.textContent = a.querySelector("h3").textContent;
      li.appendChild(link);
      ul.appendChild(li);
    });
    shown.appendChild(p);
    shown.appendChild(ul);
  }

  var current = null;
  blocks.forEach(function (b) {
    b.addEventListener("click", function () {
      current = current === b.dataset.k ? null : b.dataset.k;
      render(current);
    });
  });

  // Les liaisons du schéma se tracent une fois à l'affichage.
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce || !("IntersectionObserver" in window)) { chain.classList.remove("pre"); return; }
  var io = new IntersectionObserver(function (entries) {
    if (entries[0].isIntersecting) { chain.classList.remove("pre"); io.disconnect(); }
  }, { threshold: 0.3 });
  io.observe(chain);
})();

// Barre de sections : marque la section visible.
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (!links.length || !("IntersectionObserver" in window)) return;
  var map = {};
  links.forEach(function (l) { map[l.getAttribute("href").slice(1)] = l; });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      links.forEach(function (l) { l.removeAttribute("aria-current"); });
      var l = map[en.target.id];
      if (l) l.setAttribute("aria-current", "true");
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
})();
