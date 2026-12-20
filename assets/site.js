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
