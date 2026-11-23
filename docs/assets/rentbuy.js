/* Rent vs. buy */
(function () {
  "use strict";
  var S = window.SITE, $ = U.$;
  var form = $("#rvb-form"), last = null;
  $("#r-rate").value = S.rate.thirty;
  form.addEventListener("input", calc);
  form.addEventListener("submit", function (e) { e.preventDefault(); });

  var ICON_BUY = '<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M4 14 15 5l11 9M7 12v13h16V12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></svg>';
  var ICON_RENT = '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="11" cy="15" r="6" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M17 15h10M23 15v5M27 15v3" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>';

  function v(id) { return U.num($("#" + id)); }
  function calc() {
    var years = v("r-years");
    $("#r-years-out").textContent = years + (years === 1 ? " year" : " years");
    $("#r-app-out").textContent = U.pct(v("r-app"));
    var o = { rent: v("r-rent"), rentGrowthPct: v("r-rg"), price: v("r-price"), downPct: v("r-down"), ratePct: v("r-rate"), taxPct: v("r-tax"),
      insYr: v("r-ins"), maintPct: v("r-maint"), firstTaxPct: S.typicalTaxPct, appreciationPct: v("r-app"), investPct: v("r-inv"), years: years, sellPct: v("r-sell"), closingPct: v("r-close") };
    var r = last = Calc.rentVsBuy(o);
    var diff = r.at.buy - r.at.rent, buyWins = diff >= 0;
    $("#rv-stamp").className = "stamp info";
    $("#rv-stamp").innerHTML = (buyWins ? ICON_BUY : ICON_RENT) + "<b>" + (buyWins ? "Buying wins" : "Renting wins") + "</b><span>if you stay " + years + (years === 1 ? " year" : " years") + "</span>";
    $("#rv-lead-label").textContent = buyWins ? "Buying is ahead by" : "Renting is ahead by";
    $("#rv-lead").textContent = U.money(Math.abs(diff));
    $("#rv-lead-sub").textContent = "in net worth after " + years + (years === 1 ? " year" : " years");
    $("#rv-be").textContent = r.breakEven ? "Year " + r.breakEven : "15+ yrs";
    $("#rv-be-sub").textContent = r.breakEven ? "the first year buying comes out ahead" : "buying doesn't catch up within 15 years at these numbers";

    var f = r.firstMonth;
    $("#rv-lines").innerHTML = [
      ["Mortgage, principal & interest", f.pi], ["Property taxes", f.tax], ["Insurance", f.ins], ["PMI", f.pmi], ["Upkeep", f.maint]
    ].filter(function (x) { return x[1] > 0.5; }).map(function (x) { return "<div><dt>" + x[0] + "</dt><dd>" + U.money(x[1]) + "</dd></div>"; }).join("") +
      '<div class="total"><dt>Owning, per month</dt><dd>' + U.money(f.owner) + "</dd></div>" +
      '<div class="total"><dt>Renting, per month (with renters insurance)</dt><dd>' + U.money(f.renter) + "</dd></div>" +
      "<div><dt>Cash needed to buy</dt><dd>" + U.money(r.upfront) + "</dd></div>";

    Charts.lines($("#rv-chart"), {
      x: r.series.map(function (s) { return "Yr " + s.year; }),
      series: [
        { name: "Buy", color: "--line-1", values: r.series.map(function (s) { return s.buy; }) },
        { name: "Rent", color: "--line-2", values: r.series.map(function (s) { return s.rent; }) }
      ],
      marker: { index: Math.min(years, 15) - 1, label: "You move" },
      yFmt: function (n) { return U.money(n, { short: true }); }, tipFmt: function (n) { return U.money(n); }, endFmt: function (n) { return U.money(n, { short: true }); },
      tipTitle: function (i) { return "After year " + (i + 1); }, label: "Net worth over 15 years, buying versus renting"
    });
    $("#rv-table").innerHTML = "<thead><tr><th>Year</th><th>Buy</th><th>Rent</th><th>Difference</th></tr></thead><tbody>" +
      r.series.map(function (s) { return "<tr><td>" + s.year + "</td><td>" + U.money(s.buy) + "</td><td>" + U.money(s.rent) + "</td><td>" + U.money(s.buy - s.rent) + "</td></tr>"; }).join("") + "</tbody>";
  }
  window.rvbNote = function () {
    if (!last) return "";
    return "From rent vs. buy: rent " + U.money(v("r-rent")) + "/mo vs. a " + U.money(v("r-price")) + " home; buying pulls ahead in " + (last.breakEven ? "year " + last.breakEven : "15+ years") + ".";
  };
  calc();
})();
