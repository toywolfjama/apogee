/* Labeled code diagrams: point at, focus or tap a part of the code (or a label) to highlight both and show its explanation. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function init(root) {
    var now = root.querySelector(".ana-now"), key = root.querySelector(".ana-key"), cur = null, items = {};
    root.querySelectorAll(".ana-i").forEach(function (el) { items[el.dataset.k] = el; });
    function show(k, scroll) {
      if (!k) return;
      if (cur !== k) {
        cur = k;
        root.querySelectorAll(".on").forEach(function (e) { e.classList.remove("on"); });
        root.querySelectorAll('[data-k="' + k + '"]').forEach(function (e) { e.classList.add("on"); });
        var it = items[k];
        if (it) {
          var cat = Array.prototype.find.call(it.classList, function (c) { return /^ana-(mod|type|name|param|stmt|struct)$/.test(c); });
          now.className = "ana-now " + (cat || "");
          now.innerHTML = '<span class="ana-b">' + k + "</span>" + it.querySelector(".ana-t").innerHTML;
        }
      }
      var li = items[k];
      if (scroll && li && key.scrollHeight > key.clientHeight + 4) {
        var top = li.offsetTop - key.offsetTop - 8;
        if (top < key.scrollTop || top > key.scrollTop + key.clientHeight - li.offsetHeight - 16)
          key.scrollTo({ top: Math.max(0, top), behavior: reduce ? "auto" : "smooth" });
      }
    }
    function pick(e) { var t = e.target.closest && e.target.closest("[data-k]"); return t && root.contains(t) ? t : null; }
    root.addEventListener("mouseover", function (e) { var t = pick(e); if (t) show(t.dataset.k, t.classList.contains("ana-s")); });
    root.addEventListener("focusin", function (e) { var t = pick(e); if (t) show(t.dataset.k, t.classList.contains("ana-s")); });
    root.addEventListener("click", function (e) { var t = pick(e); if (t) show(t.dataset.k, t.classList.contains("ana-s")); });
    var tog = root.querySelector(".ana-tog");
    if (tog) tog.addEventListener("click", function () {
      var off = root.classList.toggle("ana-hide");
      tog.setAttribute("aria-pressed", off ? "false" : "true");
      tog.textContent = off ? "Numbers off" : "Numbers on";
    });
  }
  function top() {
    var bar = document.querySelector(".topbar");
    if (bar) document.documentElement.style.setProperty("--ana-top", Math.round(bar.getBoundingClientRect().height) + "px");
  }
  function go() { top(); window.addEventListener("resize", top); document.querySelectorAll(".ana").forEach(init); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
