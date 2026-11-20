/* Homepage: budget map, path figures, reviews. */
(function () {
  "use strict";
  var S = window.SITE, $ = U.$, NS = "http://www.w3.org/2000/svg";
  var areas = S.areas.slice();
  var budgetEl = $("#budget"), out = $("#budget-out"), placesG = $("#places"), chips = $("#area-chips"), panel = $("#area-panel"), fitLine = $("#fit-line");
  var selected = "ypsi";

  function el(tag, attrs, text) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; return e; }

  function payment(price) {
    return Calc.buyCost({ price: price, loanType: "conv", downPct: 5, ratePct: S.rate.thirty, taxPct: 2.5, insYr: 1400, hoaMo: 0,
      concessions: 0, dpa: false, lenderFees: 1800, appraisal: 600, titleClosing: 950, recording: 60, inspection: 500 });
  }

  areas.forEach(function (a) {
    var g = el("g", { "class": "place", tabindex: "0", role: "button", "data-id": a.id, "aria-label": a.name + ", median " + U.money(a.median) });
    g.appendChild(el("circle", { "class": "ring", cx: a.x, cy: a.y, r: 14 }));
    g.appendChild(el("circle", { "class": "dot", cx: a.x, cy: a.y, r: 8 }));
    g.appendChild(el("circle", { cx: a.x, cy: a.y, r: 22, fill: "transparent" }));
    g.appendChild(el("text", { x: a.lx, y: a.ly, "text-anchor": a.la }, a.short));
    g.appendChild(el("text", { "class": "price", x: a.lx, y: a.ly + 15, "text-anchor": a.la }, U.money(a.median, { short: true })));
    g.addEventListener("click", function () { select(a.id); });
    g.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(a.id); } });
    placesG.appendChild(g);

    var b = document.createElement("button");
    b.type = "button"; b.setAttribute("data-id", a.id); b.textContent = a.name + " " + U.money(a.median, { short: true });
    b.addEventListener("click", function () { select(a.id); });
    chips.appendChild(b);
  });

  function select(id) { selected = id; render(); }

  function render() {
    var budget = +budgetEl.value;
    out.textContent = U.money(budget);
    var fits = 0;
    areas.forEach(function (a) {
      var ok = a.median <= budget;
      if (ok) fits++;
      var g = placesG.querySelector('[data-id="' + a.id + '"]');
      g.classList.toggle("fits", ok); g.classList.toggle("sel", a.id === selected);
      var c = chips.querySelector('[data-id="' + a.id + '"]');
      c.classList.toggle("fits", ok); c.setAttribute("aria-pressed", a.id === selected ? "true" : "false");
    });
    fitLine.innerHTML = fits === 0
      ? "None of these areas has a median under " + U.money(budget) + ". Condos and fixers still do. Ask me where to look."
      : "<b>" + fits + " of " + areas.length + "</b> areas have a median sale price at or under " + U.money(budget) + ".";

    var a = areas.filter(function (x) { return x.id === selected; })[0];
    var p = payment(a.median);
    var yoy = a.yoy == null ? "" : (a.yoy > 0 ? "+" : "") + a.yoy.toFixed(1) + "% vs. last year";
    panel.innerHTML =
      "<h3>" + U.esc(a.name) + "</h3>" +
      '<p class="vibe">' + U.esc(a.vibe) + "</p>" +
      '<div class="area-figs">' +
      "<div><b>" + U.money(a.median) + "</b><span>median sale price" + (yoy ? ", " + yoy : "") + "</span></div>" +
      "<div><b>" + U.money(p.cashToClose) + "</b><span>cash to close, 5% down</span></div>" +
      "<div><b>" + U.money(p.monthly) + "</b><span>per month, all-in</span></div>" +
      "</div>" +
      '<p class="src">' + U.esc(a.period) + ", " + U.esc(a.source) + ". Payment uses a " + S.rate.thirty + "% rate (Freddie Mac, " + S.rate.asOf + ") with estimated taxes, insurance and PMI.</p>" +
      '<button class="btn btn-green btn-sm" type="button" id="ask-area">Ask Charlie about ' + U.esc(a.name) + "</button>";
    $("#ask-area").addEventListener("click", function () {
      window.openBooking({ topic: "Buying", note: "I'm curious about " + a.name + " (budget around " + U.money(budget) + ")." });
    });
  }
  budgetEl.addEventListener("input", render);
  render();

  /* Path figures, computed from the same math as the calculators */
  var buy = Calc.buyCost({ price: 300000, loanType: "conv", downPct: 5, ratePct: S.rate.thirty, taxPct: 2.4, insYr: 1500, hoaMo: 0, concessions: 0, dpa: false, lenderFees: 1800, appraisal: 600, titleClosing: 950, recording: 60, inspection: 500 });
  $("#fig-buy").textContent = U.money(buy.cashToClose);
  $("#fig-sell").textContent = U.money(Calc.transferTax(350000));
  var d = Calc.deal({ mode: "hold", price: 160000, closingCosts: 4000, rehab: 8000, downPct: 25, ratePct: 7.6, termYrs: 30, rentMo: 1750, otherMo: 0,
    vacancyPct: 5, repairsPct: 5, capexPct: 5, mgmtPct: 0, taxesYr: 4800, insYr: 1200, hoaMo: 0, utilitiesMo: 0, appreciationPct: 3, rentGrowthPct: 3, expenseGrowthPct: 3 });
  $("#fig-invest").textContent = U.pct(d.coc);
  var rv = Calc.rentVsBuy({ rent: 2100, rentGrowthPct: 3.5, price: 280000, downPct: 5, ratePct: S.rate.thirty, taxPct: 2.4, insYr: 1400, maintPct: 1,
    appreciationPct: 3.5, investPct: 6, years: 10, sellPct: 7, closingPct: 3 });
  $("#fig-rent").textContent = rv.breakEven ? "Year " + rv.breakEven : "15+ yrs";

  /* Quick home value: hand the address to the full form on the Sell page */
  $("#quick-value").addEventListener("submit", function (e) {
    e.preventDefault();
    var street = $("#qv-street").value.trim(), zip = $("#qv-zip").value.trim();
    if (!street) { $("#qv-err").textContent = "Add your street address to get started."; $("#qv-street").focus(); return; }
    var stored = false;
    try { sessionStorage.setItem("qv", JSON.stringify({ street: street, zip: zip })); stored = true; } catch (err) {}
    location.href = stored ? "sell.html#value" : "sell.html?street=" + encodeURIComponent(street) + "&zip=" + encodeURIComponent(zip) + "#value";
  });

  /* Reviews */
  $("#quotes").innerHTML = S.testimonials.map(function (t) {
    return '<figure class="quote"><p>' + U.esc(t.quote) + "</p><footer><b>" + U.esc(t.name) + "</b>, " + U.esc(t.role.toLowerCase()) + ", " + U.esc(t.date) + "</footer></figure>";
  }).join("");
  $("#review-list").innerHTML = S.recentReviews.map(function (r) {
    return '<li><span class="stars" aria-label="5 stars">★★★★★</span><span class="w">' + U.esc(r.what) + '</span><span class="m">' + U.esc(r.name) + ", " + U.esc(r.note) + ", " + U.esc(r.date) + "</span></li>";
  }).join("");
})();
