/* Small hand-drawn SVG charts: a stacked bar with a value legend, and a line chart with a hover crosshair. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  function svgEl(tag, attrs) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); return e; }
  function cssVar(name, el) { return getComputedStyle(el || document.documentElement).getPropertyValue(name).trim(); }

  function tipFor(el) {
    var t = el.querySelector(".tip");
    if (!t) { t = document.createElement("div"); t.className = "tip"; t.hidden = true; el.appendChild(t); }
    return t;
  }

  /* segments: [{label, value, color: "--s1"}] ; legend is a <dl> rendered after the bar */
  function stackedBar(el, segments, opts) {
    opts = opts || {};
    var total = segments.reduce(function (s, x) { return s + Math.max(0, x.value); }, 0);
    el.innerHTML = "";
    var W = 600, H = opts.height || 26, gap = 2;
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": opts.label || "Breakdown" });
    var visible = segments.filter(function (s) { return s.value > 0.5; });
    var x = 0, avail = W - gap * Math.max(0, visible.length - 1);
    var tip = null;
    visible.forEach(function (s, i) {
      var w = total > 0 ? avail * s.value / total : 0;
      var r = svgEl("rect", { x: x, y: 0, width: Math.max(w, 0.5), height: H, fill: "var(" + s.color + ")" });
      if (i === 0 || i === visible.length - 1) { r.setAttribute("rx", 4); }
      r.style.cursor = "default";
      r.addEventListener("mousemove", function (e) {
        tip = tipFor(el);
        var box = el.getBoundingClientRect();
        tip.innerHTML = "<b>" + U.esc(s.label) + "</b>" + U.money(s.value) + " · " + Math.round(s.value / total * 100) + "%";
        tip.style.left = (e.clientX - box.left) + "px"; tip.style.top = "0px"; tip.hidden = false;
      });
      r.addEventListener("mouseleave", function () { if (tip) tip.hidden = true; });
      svg.appendChild(r);
      x += w + gap;
    });
    el.appendChild(svg);
    if (opts.legend !== false) {
      var dl = document.createElement("dl"); dl.className = "bar-legend";
      segments.forEach(function (s) {
        if (s.value <= 0.5 && !s.always) return;
        dl.insertAdjacentHTML("beforeend", '<div><i style="background:var(' + s.color + ')"></i><dt>' + U.esc(s.label) + "</dt><dd>" + (s.fmt ? s.fmt(s.value) : U.money(s.value)) + "</dd></div>");
      });
      el.appendChild(dl);
    }
  }

  function niceStep(range, target) {
    var raw = range / target, mag = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / mag;
    return (n < 1.5 ? 1 : n < 3 ? 2 : n < 7 ? 5 : 10) * mag;
  }

  /* cfg: {x: [labels], series: [{name, color, values}], yFmt, marker: {index, label}, xTitle} */
  function lines(el, cfgIn) {
    el._cfg = cfgIn;
    function draw() {
      var cfg = el._cfg;
      el.innerHTML = "";
      var W = Math.max(300, Math.round(el.clientWidth || 600)), H = cfg.height || 280;
      var narrow = W < 480;
      var m = { t: 16, r: narrow ? 78 : 104, b: 34, l: narrow ? 52 : 64 };
      var all = [];
      cfg.series.forEach(function (s) { all = all.concat(s.values); });
      var lo = Math.min(0, Math.min.apply(null, all)), hi = Math.max.apply(null, all);
      if (hi === lo) hi = lo + 1;
      var step = niceStep(hi - lo, 4);
      lo = Math.floor(lo / step) * step; hi = Math.ceil(hi / step) * step;
      var n = cfg.x.length;
      var X = function (i) { return m.l + (W - m.l - m.r) * (n === 1 ? 0.5 : i / (n - 1)); };
      var Y = function (v) { return m.t + (H - m.t - m.b) * (1 - (v - lo) / (hi - lo)); };
      var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, width: W, height: H, role: "img", "aria-label": cfg.label || "Line chart" });

      for (var v = lo; v <= hi + step / 2; v += step) {
        svg.appendChild(svgEl("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v), "class": Math.abs(v) < 1e-9 ? "base-l" : "grid-l" }));
        var t = svgEl("text", { x: m.l - 8, y: Y(v) + 4, "text-anchor": "end", "class": "axis-t" });
        t.textContent = cfg.yFmt ? cfg.yFmt(v) : v; svg.appendChild(t);
      }
      var every = Math.ceil(n / (narrow ? 5 : 8));
      cfg.x.forEach(function (lab, i) {
        if (i % every !== 0 && i !== n - 1) return;
        var t = svgEl("text", { x: X(i), y: H - m.b + 18, "text-anchor": "middle", "class": "axis-t" });
        t.textContent = lab; svg.appendChild(t);
      });
      if (cfg.xTitle) {
        var xt = svgEl("text", { x: W - m.r, y: H - 2, "text-anchor": "end", "class": "axis-t" }); xt.textContent = cfg.xTitle; svg.appendChild(xt);
      }
      if (cfg.marker && cfg.marker.index != null && cfg.marker.index < n) {
        var mx = X(cfg.marker.index);
        svg.appendChild(svgEl("line", { x1: mx, x2: mx, y1: m.t, y2: H - m.b, "class": "mark-l" }));
        var mt = svgEl("text", { x: mx + 6, y: m.t + 10, "class": "mark-t" }); mt.textContent = cfg.marker.label; svg.appendChild(mt);
      }
      var ends = [];
      cfg.series.forEach(function (s) {
        var d = s.values.map(function (v, i) { return (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(v).toFixed(1); }).join("");
        svg.appendChild(svgEl("path", { d: d, "class": "series", stroke: "var(" + s.color + ")" }));
        var li = s.values.length - 1;
        ends.push({ s: s, y: Y(s.values[li]), x: X(li) });
      });
      ends.sort(function (a, b) { return a.y - b.y; });
      for (var k = 1; k < ends.length; k++) { if (ends[k].y - ends[k - 1].y < 30) ends[k].y = ends[k - 1].y + 30; }
      ends.forEach(function (e) {
        svg.appendChild(svgEl("circle", { cx: e.x, cy: Y(e.s.values[e.s.values.length - 1]), r: 4, fill: "var(" + e.s.color + ")", stroke: "var(--surface)", "stroke-width": 2 }));
        var t1 = svgEl("text", { x: e.x + 10, y: e.y - 2, "class": "end-t" }); t1.textContent = e.s.name; svg.appendChild(t1);
        var t2 = svgEl("text", { x: e.x + 10, y: e.y + 13, "class": "axis-t" }); t2.textContent = cfg.endFmt ? cfg.endFmt(e.s.values[e.s.values.length - 1]) : ""; svg.appendChild(t2);
      });

      var xh = svgEl("line", { y1: m.t, y2: H - m.b, "class": "xhair", visibility: "hidden" });
      svg.appendChild(xh);
      var dots = cfg.series.map(function (s) {
        var c = svgEl("circle", { r: 5, fill: "var(" + s.color + ")", stroke: "var(--surface)", "stroke-width": 2, visibility: "hidden" });
        svg.appendChild(c); return c;
      });
      var hit = svgEl("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, fill: "transparent" });
      svg.appendChild(hit);
      el.appendChild(svg);
      var tip = tipFor(el);
      function move(clientX) {
        var box = svg.getBoundingClientRect();
        var px = (clientX - box.left) * (W / box.width);
        var i = Math.round((px - m.l) / (W - m.l - m.r) * (n - 1));
        i = Math.max(0, Math.min(n - 1, i));
        xh.setAttribute("x1", X(i)); xh.setAttribute("x2", X(i)); xh.setAttribute("visibility", "visible");
        var rows = "";
        cfg.series.forEach(function (s, j) {
          dots[j].setAttribute("cx", X(i)); dots[j].setAttribute("cy", Y(s.values[i])); dots[j].setAttribute("visibility", "visible");
          rows += '<div class="row"><i style="background:var(' + s.color + ')"></i>' + U.esc(s.name) + ": <b style=\"display:inline;margin:0\">" + (cfg.tipFmt ? cfg.tipFmt(s.values[i]) : s.values[i]) + "</b></div>";
        });
        tip.innerHTML = "<b>" + U.esc(cfg.tipTitle ? cfg.tipTitle(i) : cfg.x[i]) + "</b>" + rows;
        tip.style.left = (X(i) / W * box.width) + "px"; tip.style.top = (m.t / H * box.height + 4) + "px"; tip.hidden = false;
      }
      function leave() { xh.setAttribute("visibility", "hidden"); dots.forEach(function (d) { d.setAttribute("visibility", "hidden"); }); tip.hidden = true; }
      hit.addEventListener("mousemove", function (e) { move(e.clientX); });
      hit.addEventListener("touchstart", function (e) { if (e.touches[0]) move(e.touches[0].clientX); }, { passive: true });
      hit.addEventListener("touchmove", function (e) { if (e.touches[0]) move(e.touches[0].clientX); }, { passive: true });
      hit.addEventListener("mouseleave", leave);
    }
    draw();
    if (!el._ro && window.ResizeObserver) {
      el._draw = draw;
      var lastW = el.clientWidth;
      el._ro = new ResizeObserver(function () { if (Math.abs(el.clientWidth - lastW) > 8) { lastW = el.clientWidth; el._draw(); } });
      el._ro.observe(el);
    }
  }

  window.Charts = { stackedBar: stackedBar, lines: lines, cssVar: cssVar };
})();
