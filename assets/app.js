/* قناص الجديد — client-side search & filters. Data comes from the rendered DOM
   cards plus data/items.json is embedded in a script tag by build.py. */
(function () {
  "use strict";
  var DATA = window.QANNAS_ITEMS || [];
  var params = new URLSearchParams(location.search);
  var state = {
    q: params.get("q") || "",
    cat: params.get("cat") || document.body.dataset.category || "",
    sub: params.get("sub") || "",
    kind: params.get("kind") || "",
    date: params.get("date") || ""
  };

  var grid = document.getElementById("cards");
  var countEl = document.getElementById("results-count");
  if (!grid) return;

  var MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];
  function arDate(iso) {
    var p = (iso || "").split("-");
    if (p.length !== 3) return iso;
    return parseInt(p[2], 10) + " " + MONTHS[parseInt(p[1], 10) - 1] + " " + p[0];
  }

  function norm(s) { return (s || "").toString().replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي").toLowerCase(); }

  function matches(it) {
    if (state.cat && it.category !== state.cat) return false;
    if (state.sub && it.subcategory !== state.sub) return false;
    if (state.kind && it.kind !== state.kind) return false;
    if (state.date && it.date !== state.date) return false;
    if (state.q) {
      var hay = norm(it.title + " " + it.excerpt + " " + it.subcategory + " " + it.kind + " " +
        (it.tags || []).join(" ") + " " + (it.slug || "").replace(/-/g, " ") + " " +
        (it.sources || []).map(function (s) { return (s.name || "") + " " + (s.url || ""); }).join(" "));
      if (hay.indexOf(norm(state.q)) === -1) return false;
    }
    return true;
  }

  function cardHTML(it) {
    var p = document.body.dataset.prefix || "";
    var img = it.image || {};
    var src = p + (img.file || "");
    var alt = (img.alt || it.title).replace(/"/g, "&quot;");
    var credit = img.credit ? '<span class="credit">' + img.credit + '</span>' : "";
    var url = p + "item/" + it.slug + "/";
    return '<article class="card" data-slug="' + it.slug + '">' +
      '<figure class="card-media"><a href="' + url + '"><img class="thumb" loading="lazy" src="' + src + '" alt="' + alt + '" width="1200" height="630"></a>' + credit + '</figure>' +
      '<div class="pad"><div class="badges">' +
      '<span class="badge cat" style="--c:' + it.color + '">' + it.catname + '</span>' +
      '<span class="badge kind">' + it.kind + '</span>' +
      '<span class="badge date">' + arDate(it.event_date || it.date) + '</span></div>' +
      '<h3><a href="' + url + '">' + it.title + '</a></h3>' +
      '<p class="excerpt">' + it.excerpt + '</p>' +
      '<div class="card-actions"><a class="btn-detail" href="' + url + '">التفاصيل <span class="arrow">◂</span></a>' +
      (it.direct
        ? '<a class="btn-direct" href="' + it.direct.url + '" target="_blank" rel="noopener">' + it.direct.label + ' <span class="ext" aria-hidden="true">↗</span></a>'
        : '<span class="btn-direct is-empty" aria-hidden="true"></span>') +
      '</div>' +
      '</div></article>';
  }

  function render() {
    var list = DATA.filter(matches);
    grid.dataset.count = String(list.length);
    if (list.length === 0) {
      grid.innerHTML = '<div class="empty">لا نتائج مطابقة الآن. جرّب توسيع البحث أو إزالة بعض المرشحات — نضيف جديداً كل يوم.</div>';
    } else {
      grid.innerHTML = list.map(cardHTML).join("");
    }
    if (countEl) countEl.textContent = "عدد النتائج: " + list.length;
    syncInputs();
    writeUrl();
  }

  // keep the address bar in step with what the visitor sees, so a filtered
  // view can be copied and reloaded; the canonical stays on the clean URL
  function writeUrl() {
    var parts = [];
    Object.keys(ids).forEach(function (k) {
      if (state[k]) parts.push(encodeURIComponent(k) + "=" + encodeURIComponent(state[k]));
    });
    var url = location.pathname + (parts.length ? "?" + parts.join("&") : "");
    try { history.replaceState(null, "", url); } catch (e) { /* file:// or sandboxed */ }
  }

  // wire filter inputs
  var ids = { q: "f-q", cat: "f-cat", sub: "f-sub", kind: "f-kind", date: "f-date" };
  function syncInputs() {
    var subSel = document.getElementById("f-sub");
    if (subSel) fillSubs(subSel);
    var dateSel = document.getElementById("f-date");
    if (dateSel) fillDates(dateSel);
    Object.keys(ids).forEach(function (k) {
      var el = document.getElementById(ids[k]);
      if (el && el.value !== state[k]) el.value = state[k];
    });
  }
  function fillDates(sel) {
    var dates = [];
    DATA.forEach(function (it) { if (dates.indexOf(it.date) === -1) dates.push(it.date); });
    dates.sort().reverse();
    sel.innerHTML = '<option value="">كل التواريخ</option>' +
      dates.map(function (d) {
        return '<option value="' + d + '"' + (d === state.date ? " selected" : "") + ">" + arDate(d) + "</option>";
      }).join("");
  }
  function fillSubs(sel) {
    var current = state.sub;
    var subs = [];
    DATA.forEach(function (it) {
      if ((!state.cat || it.category === state.cat) && subs.indexOf(it.subcategory) === -1) subs.push(it.subcategory);
    });
    sel.innerHTML = '<option value="">كل الأقسام الفرعية</option>' +
      subs.map(function (s) { return '<option value="' + s + '"' + (s === current ? " selected" : "") + '>' + s + "</option>"; }).join("");
  }
  Object.keys(ids).forEach(function (k) {
    var el = document.getElementById(ids[k]);
    if (!el) return;
    var ev = el.tagName === "SELECT" ? "change" : "input";
    el.addEventListener(ev, function () {
      state[k] = el.value;
      if (k === "cat") state.sub = "";
      render();
    });
  });

  // subcategory chips on category pages
  document.querySelectorAll(".sub-chips button").forEach(function (b) {
    if (b.dataset.sub === state.sub) b.classList.add("on");
    b.addEventListener("click", function () {
      document.querySelectorAll(".sub-chips button").forEach(function (x) { x.classList.remove("on"); });
      state.sub = state.sub === b.dataset.sub ? "" : b.dataset.sub;
      if (state.sub) b.classList.add("on");
      render();
    });
  });

  // rerender whenever JS loads so query-string filters (؟q=…) apply immediately
  render();
})();

/* hero field: gentle pointer parallax on desktop, a small scroll response on
   touch, and nothing at all for anyone who asked for reduced motion. */
(function () {
  var art = document.querySelector(".hero-art");
  if (!art) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var hero = art.parentNode;
  var fine = window.matchMedia("(pointer: fine)").matches;
  var raf = 0, tx = 0, ty = 0;
  function apply() {
    raf = 0;
    art.style.setProperty("--mx", tx.toFixed(3));
    art.style.setProperty("--my", ty.toFixed(3));
  }
  if (fine) {
    hero.addEventListener("pointermove", function (e) {
      var r = hero.getBoundingClientRect();
      tx = ((e.clientX - r.left) / r.width - 0.5) * 2;
      ty = ((e.clientY - r.top) / r.height - 0.5) * 2;
      if (!raf) raf = requestAnimationFrame(apply);
    }, { passive: true });
    hero.addEventListener("pointerleave", function () {
      tx = 0; ty = 0;
      if (!raf) raf = requestAnimationFrame(apply);
    }, { passive: true });
  } else {
    window.addEventListener("scroll", function () {
      ty = -Math.min(1, window.scrollY / 320) * 0.8;
      if (!raf) raf = requestAnimationFrame(apply);
    }, { passive: true });
  }
})();
