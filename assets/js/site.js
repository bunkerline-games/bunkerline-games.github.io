/* BUNKER LINE site: menu, lightbox, copy and share. No libraries, no tracking. */
(function () {
  "use strict";
  var doc = document;

  // mobile menu
  var btn = doc.querySelector(".menu-btn"), nav = doc.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // lightbox for galleries: <a data-lb="group" href="full.jpg"><img alt></a>
  var links = Array.prototype.slice.call(doc.querySelectorAll("a[data-lb]"));
  if (links.length) {
    var rtl = doc.documentElement.dir === "rtl";
    var t = rtl ? { close: "إغلاق", dl: "تنزيل الصورة", prev: "السابق", next: "التالي" }
                : { close: "Close", dl: "Download image", prev: "Previous", next: "Next" };
    var lb = doc.createElement("div");
    lb.className = "lb"; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true");
    lb.innerHTML = '<div class="lb-bar"><a class="lb-dl" href="#" download>' + t.dl + '</a>' +
      '<button type="button" class="lb-x">' + t.close + ' ✕</button></div>' +
      '<button type="button" class="lb-nav lb-prev" aria-label="' + t.prev + '">' + (rtl ? "›" : "‹") + '</button>' +
      '<img alt=""><button type="button" class="lb-nav lb-next" aria-label="' + t.next + '">' + (rtl ? "‹" : "›") + '</button>';
    doc.body.appendChild(lb);
    var img = lb.querySelector("img"), dl = lb.querySelector(".lb-dl"), cur = 0, group = [], last = null;
    function show(i) {
      cur = (i + group.length) % group.length;
      var a = group[cur];
      img.src = a.getAttribute("href");
      img.alt = (a.querySelector("img") || {}).alt || "";
      dl.href = a.getAttribute("href");
    }
    function open(a) {
      last = a;
      group = links.filter(function (x) { return x.getAttribute("data-lb") === a.getAttribute("data-lb"); });
      show(group.indexOf(a));
      lb.classList.add("open"); doc.body.style.overflow = "hidden";
      lb.querySelector(".lb-x").focus();
    }
    function close() { lb.classList.remove("open"); doc.body.style.overflow = ""; img.src = ""; if (last) last.focus(); }
    links.forEach(function (a) { a.addEventListener("click", function (e) { e.preventDefault(); open(a); }); });
    lb.querySelector(".lb-x").addEventListener("click", close);
    lb.querySelector(".lb-prev").addEventListener("click", function () { show(cur - 1); });
    lb.querySelector(".lb-next").addEventListener("click", function () { show(cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    doc.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") show(cur + (rtl ? -1 : 1));
      if (e.key === "ArrowLeft") show(cur + (rtl ? 1 : -1));
    });
  }

  // copy buttons: <button class="copy-btn" data-copy="#id">
  Array.prototype.forEach.call(doc.querySelectorAll("[data-copy]"), function (b) {
    b.addEventListener("click", function () {
      var el = doc.querySelector(b.getAttribute("data-copy"));
      if (!el) return;
      var txt = el.innerText.trim(), label = b.textContent, done = b.getAttribute("data-done") || "Copied";
      function ok() { b.textContent = done; setTimeout(function () { b.textContent = label; }, 1800); }
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(ok, function () {});
    });
  });

  // native share where available, otherwise copy the link
  Array.prototype.forEach.call(doc.querySelectorAll("[data-share]"), function (b) {
    b.addEventListener("click", function () {
      var data = { title: doc.title, url: location.href };
      if (navigator.share) { navigator.share(data).catch(function () {}); return; }
      if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(function () {
        var l = b.getAttribute("aria-label"); b.setAttribute("aria-label", b.getAttribute("data-done") || "Copied");
        setTimeout(function () { b.setAttribute("aria-label", l); }, 1800);
      });
    });
  });
})();
