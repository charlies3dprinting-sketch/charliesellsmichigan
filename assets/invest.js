/* Rental deal analyzer */
(function () {
  "use strict";
  var $ = U.$, $$ = U.$$;
  var form = $("#deal-form"), mode = "hold", touched = false, last = null;

  var EXAMPLES = {
    hold: { "d-price": 160000, "d-rehab": 5000, "d-closing": 3500, "d-rent": 1800, "d-taxes": 4500 },
    brrrr: { "d-price": 120000, "d-rehab": 40000, "d-closing": 4000, "d-rent": 2000, "d-taxes": 4000, "d-down": 20 }
  };
  function applyExample(m) {
    var ex = EXAMPLES[m];
    if (m === "hold") $("#d-down").value = 25;
    Object.keys(ex).forEach(function (k) { $("#" + k).value = ex[k]; });
  }

  $$(".tabs button").forEach(function (b) {
    b.addEventListener("click", function () {
      mode = b.getAttribute("data-mode");
      $$(".tabs button").forEach(function (x) { x.setAttribute("aria-selected", x === b ? "true" : "false"); });
      $("#brrrr-fields").hidden = mode !== "brrrr";
      $("#brrrr-out").hidden = mode !== "brrrr";
      if (!touched) applyExample(mode);
      calc();
    });
  });
  form.addEventListener("input", function () { touched = true; calc(); });
  form.addEventListener("submit", function (e) { e.preventDefault(); });

  var ICONS = {
    good: '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="13" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="m9 15.5 4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    warning: '<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M15 3 28 26H2Z" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><path d="M15 11v7" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/><circle cx="15" cy="22" r="1.7" fill="currentColor"/></svg>',
    critical: '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="13" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="m10 10 10 10M20 10 10 20" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/></svg>'
  };

  function v(id) { return U.num($("#" + id)); }
  function calc() {
    var o = {
      mode: mode, price: v("d-price"), rehab: v("d-rehab"), closingCosts: v("d-closing"), downPct: v("d-down"), ratePct: v("d-rate"),
      termYrs: +U.radio("d-term"), rentMo: v("d-rent"), otherMo: v("d-other"), taxesYr: v("d-taxes"), insYr: v("d-ins"), hoaMo: v("d-hoa"),
      utilitiesMo: v("d-util"), vacancyPct: v("d-vac"), repairsPct: v("d-rep"), capexPct: v("d-capex"), mgmtPct: v("d-mgmt"),
      arv: v("d-arv"), refiLtvPct: v("d-ltv"), refiRatePct: v("d-rrate"), refiCosts: v("d-rcost"), monthsToRefi: v("d-months"),
      appreciationPct: v("d-app"), rentGrowthPct: v("d-rg"), expenseGrowthPct: v("d-eg")
    };
    var r = last = Calc.deal(o), b = r.brrrr;
    var vd = r.verdict;
    $("#stamp").className = "stamp " + vd.level;
    $("#stamp").innerHTML = ICONS[vd.level] + "<b>" + U.esc(vd.label) + "</b><span>" + U.esc(vd.detail) + "</span>";

    var flow = b ? b.newFlow : r.cashFlow, coc = b ? b.newCoc : r.coc, tr = b ? b.totalReturn : r.totalReturn;
    $("#o-cf").textContent = U.money(flow);
    $("#o-cf-sub").textContent = U.money(flow * 12) + " a year" + (b ? " after the refinance" : "") + ", " + (isFinite(coc) ? U.pct(coc) : "∞") + " cash-on-cash";
    $("#o-tr").textContent = isFinite(tr) ? U.pct(tr) : "∞";
    $("#o-tr-sub").textContent = (b ? (b.cashLeft > 0 ? "on " + U.money(b.cashLeft) + " left in the deal" : "no cash left in the deal") : "on " + U.money(r.cashIn) + " invested") +
      ": cash flow, loan paydown and appreciation";

    var m = [
      ["Cash-on-cash", isFinite(coc) ? U.pct(coc) : "∞"], ["Cap rate", U.pct(r.cap)], ["Debt coverage (DSCR)", (b ? b.newDscr : r.dscr).toFixed(2)],
      ["Net operating income", U.money(r.noi) + "/mo"], ["Mortgage payment", U.money(b ? b.newPi : r.pi) + "/mo"],
      ["Cash invested", U.money(r.cashIn)]
    ];
    $("#metrics").innerHTML = m.map(function (x) { return "<div><dt>" + x[0] + "</dt><dd>" + x[1] + "</dd></div>"; }).join("");

    if (b) {
      $("#brrrr-lines").innerHTML = [
        ["New loan at " + o.refiLtvPct + "% of " + U.money(o.arv), U.money(b.newLoan)],
        ["Pays off the purchase loan", "−" + U.money(b.oldBal)],
        ["Refinance closing costs", "−" + U.money(o.refiCosts)],
        ["Cash back to you", U.money(b.cashOut)],
        ["Cash still in the deal", U.money(Math.max(0, b.cashLeft))]
      ].map(function (x, i) { return "<div" + (i === 3 ? ' class="total"' : "") + "><dt>" + x[0] + "</dt><dd>" + x[1] + "</dd></div>"; }).join("");
    }

    var expMap = {};
    r.expenses.forEach(function (e) { expMap[e.label] = e.value; });
    var segs = [
      { label: flow >= 0 ? "Cash flow to you" : "Shortfall you cover", value: Math.abs(flow), color: flow >= 0 ? "--green" : "--critical", always: true },
      { label: "Mortgage", value: b ? b.newPi : r.pi, color: "--s1" },
      { label: "Taxes & insurance", value: expMap["Property taxes"] + expMap["Insurance"], color: "--s2" },
      { label: "Repairs & reserves", value: expMap["Repairs"] + expMap["Capital reserves"], color: "--s3" },
      { label: "Vacancy & management", value: r.vacancy + expMap["Management"], color: "--s4" },
      { label: "HOA & utilities", value: expMap["HOA & utilities"], color: "--s5" }
    ];
    Charts.stackedBar($("#rent-bar"), flow >= 0 ? segs : segs.slice(1), { label: "Monthly rent breakdown" });
    if (flow < 0) {
      $("#rent-bar").insertAdjacentHTML("beforeend", '<p class="small" style="color:#F59A9A;margin-top:8px">Costs exceed rent by ' + U.money(-flow) + " a month.</p>");
    }

    var p = r.projection;
    Charts.lines($("#proj-chart"), {
      x: p.map(function (y) { return y.year === 0 ? "Now" : "Yr " + y.year; }),
      series: [
        { name: "Equity", color: "--line-1", values: p.map(function (y) { return y.equity; }) },
        { name: "Cash flow", color: "--line-2", values: p.map(function (y) { return y.cumCash; }) }
      ],
      yFmt: function (n) { return U.money(n, { short: true }); }, tipFmt: function (n) { return U.money(n); }, endFmt: function (n) { return U.money(n, { short: true }); },
      tipTitle: function (i) { return i === 0 ? "Today" : "After year " + i; }, label: "Ten-year equity and cash flow projection"
    });
    $("#proj-sub").textContent = "Equity from " + o.appreciationPct + "% yearly appreciation and loan paydown" + (b ? ", starting from the " + U.money(o.arv) + " after-repair value" : "") +
      ", plus the cash flow you'd have collected with rent and expenses growing " + o.rentGrowthPct + "% and " + o.expenseGrowthPct + "% a year.";
    $("#proj-table").innerHTML = "<thead><tr><th>Year</th><th>Equity</th><th>Total cash flow</th></tr></thead><tbody>" +
      p.map(function (y) { return "<tr><td>" + (y.year === 0 ? "Now" : y.year) + "</td><td>" + U.money(y.equity) + "</td><td>" + U.money(y.cumCash) + "</td></tr>"; }).join("") + "</tbody>";
  }
  window.dealNote = function () {
    if (!last) return "";
    var f = last.brrrr ? last.brrrr.newFlow : last.cashFlow;
    return "From the deal analyzer (" + (mode === "brrrr" ? "BRRRR" : "buy & hold") + "): price " + U.money(v("d-price")) + ", rent " + U.money(v("d-rent")) +
      "/mo, cash flow " + U.money(f) + "/mo, first-year total return " + (isFinite(last.brrrr ? last.brrrr.totalReturn : last.totalReturn) ? U.pct(last.brrrr ? last.brrrr.totalReturn : last.totalReturn) : "∞") + ".";
  };
  calc();
})();
