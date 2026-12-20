// Mobile menu toggle + Groupe GESTNORD dropdown. No libraries.
(function () {
  var btn = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  var g = document.querySelector(".group");
  if (g) {
    var gb = g.querySelector("button");
    gb.addEventListener("click", function () {
      var open = g.classList.toggle("open");
      gb.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
})();

// Groupe GESTNORD top-bar dropdown: hover on desktop, click/tap toggles (touch), Escape / outside click closes.
(function () {
  var drops = document.querySelectorAll(".gg-drop");
  if (!drops.length) return;
  function setOpen(d, open) {
    d.classList.toggle("open", open);
    var b = d.querySelector(".gg-opener");
    if (b) b.setAttribute("aria-expanded", open ? "true" : "false");
  }
  drops.forEach(function (d) {
    var b = d.querySelector(".gg-opener");
    if (!b) return;
    b.addEventListener("click", function (ev) {
      ev.stopPropagation();
      setOpen(d, !d.classList.contains("open"));
    });
    d.addEventListener("mouseleave", function () { setOpen(d, false); });
  });
  document.addEventListener("click", function (ev) {
    drops.forEach(function (d) { if (!d.contains(ev.target)) setOpen(d, false); });
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    drops.forEach(function (d) {
      if (d.classList.contains("open")) { setOpen(d, false); d.querySelector(".gg-opener").focus(); }
    });
  });
})();
