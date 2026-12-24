// Menus du site (remplace les scripts Google retirés de la copie).
(function () {
  var side = document.querySelector(".fktJzd");
  var ov = document.getElementById("yuynLe");
  var ham = document.getElementById("s9iPrd");
  function setSide(open) {
    if (!side) return;
    side.classList.toggle("WwqPKb", open);
    if (ov) { ov.classList.toggle("jsnVQ", open); ov.style.display = open ? "block" : "none"; }
    if (ham) ham.setAttribute("aria-expanded", String(open));
  }
  document.addEventListener("click", function (e) {
    if (e.target.closest("#s9iPrd")) { setSide(!side.classList.contains("WwqPKb")); return; }
    if (ov && e.target === ov) { setSide(false); return; }
    var ex = e.target.closest(".j10yRb");
    if (ex) {
      e.preventDefault();
      var li = ex.closest("li");
      var g = li && li.querySelector(":scope > .oGuwee");
      if (!g) return;
      var open = g.style.display === "none";
      g.style.display = open ? "" : "none";
      g.classList.toggle("jymhMd", open);
      var ul = g.querySelector(".VcS63b");
      if (ul) ul.style.marginTop = open ? "0px" : "";
      var a = li.querySelector("a[aria-expanded]");
      if (a) a.setAttribute("aria-expanded", String(open));
    }
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setSide(false); });
})();
// Menu déroulant « Projets » en haut (ordinateur) : survol ou clic.
(function () {
  document.querySelectorAll("li.VsJjtf").forEach(function (li) {
    var g = li.querySelector(":scope > .oGuwee");
    if (!g) return;
    var t;
    function show(open) {
      clearTimeout(t);
      g.style.display = open ? "block" : "none";
      g.classList.toggle("jymhMd", open);
      var a = li.querySelector("a[aria-expanded]");
      if (a) a.setAttribute("aria-expanded", String(open));
    }
    li.addEventListener("mouseenter", function () { show(true); });
    li.addEventListener("mouseleave", function () { t = setTimeout(function () { show(false); }, 150); });
    li.addEventListener("focusin", function () { show(true); });
    li.addEventListener("focusout", function (e) { if (!li.contains(e.relatedTarget)) show(false); });
  });
})();
