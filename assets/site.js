/* 東海生科系網互動：手機選單、師資篩選、截止日／演講狀態、預覽版頁面切換 */
(function () {
  var today = new Date(); today.setHours(0, 0, 0, 0);
  function parse(d) { var p = d.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }

  // 截止日：過期自動標示
  document.querySelectorAll("[data-deadline]").forEach(function (el) {
    if (parse(el.dataset.deadline) < today) { el.classList.add("closed"); el.textContent += "（已截止）"; }
  });
  // 演講：即將舉行／已結束
  document.querySelectorAll("[data-event]").forEach(function (el) {
    var s = document.createElement("span");
    var past = parse(el.dataset.event) < today;
    s.className = "status " + (past ? "past" : "upcoming");
    s.textContent = past ? "已結束" : "即將舉行";
    el.after(s);
  });

  // 首頁輪播（每 6 秒切換；尊重「減少動態效果」設定）
  document.querySelectorAll(".hero-bg").forEach(function (bg) {
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    setInterval(function () {
      var s = bg.querySelectorAll(".slide"); if (s.length < 2) return;
      var i = Array.prototype.findIndex.call(s, function (x) { return x.classList.contains("on"); });
      s[i < 0 ? 0 : i].classList.remove("on"); s[(i + 1) % s.length].classList.add("on");
    }, 6000);
  });

  // 手機選單
  document.querySelectorAll(".menu-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var nav = btn.parentElement.querySelector(".main-nav");
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
  });

  // 師資篩選
  document.querySelectorAll(".filter").forEach(function (bar) {
    bar.addEventListener("click", function (ev) {
      var b = ev.target.closest("button"); if (!b) return;
      bar.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      var f = b.dataset.filter;
      ["biomed", "ecology"].forEach(function (g) {
        var sec = bar.parentElement.querySelector("#" + g);
        if (sec) sec.hidden = !(f === "all" || f === g);
      });
    });
  });

  // 預覽版（單一檔案）：#/page/anchor 切換頁面
  if (window.PREVIEW) {
    var pages = document.querySelectorAll(".pv-page");
    function route() {
      var h = location.hash;
      if (h.indexOf("#/") !== 0) return;
      var parts = h.slice(2).split("/");
      var pid = parts[0] || "index", anchor = parts[1];
      var target = null;
      pages.forEach(function (p) { var on = p.dataset.page === pid; p.hidden = !on; if (on) target = p; });
      if (!target) { pages[0].hidden = false; }
      document.querySelectorAll(".main-nav.open").forEach(function (n) { n.classList.remove("open"); });
      var el = anchor && target && target.querySelector("#" + CSS.escape(anchor));
      if (el) { el.scrollIntoView(); } else { window.scrollTo(0, 0); }
    }
    window.addEventListener("hashchange", route);
    route();
  }
})();
