/* True cost to buy */
(function () {
  "use strict";
  var S = window.SITE, $ = U.$, $$ = U.$$;
  var form = $("#buy-form");
  var ids = ["price", "insYr", "taxNow", "taxPct", "hoa", "downPct", "rate", "concessions", "lenderFees", "appraisal", "titleClosing", "recording", "inspection"];
  var f = {}; ids.forEach(function (id) { f[id] = $("#" + id); });
  var range = $("#downRange");
  f.rate.value = S.rate.thirty;
  $("#rate-hint").textContent = "Default rate is the Freddie Mac 30-year average for the week of " + S.rate.asOf + ". Your rate depends on credit, loan type and points.";

  $$('input[name="taxp"]').forEach(function (r) {
    r.addEventListener("change", function () {
      var p = S.taxPresets.filter(function (t) { return t.id === r.value; })[0];
      if (p) f.taxPct.value = p.pct;
      calc();
    });
  });
  f.taxPct.addEventListener("input", function () { $('input[name="taxp"][value="custom"]').checked = true; });
  var taxNowAuto = true;
  f.taxNow.addEventListener("input", function () { taxNowAuto = false; $("#taxNow-hint").textContent = "Your number. Check the listing or the township's tax records."; });
  range.addEventListener("input", function () { f.downPct.value = range.value; calc(); });
  f.downPct.addEventListener("input", function () { range.value = f.downPct.value; });
  $$('input[name="loanType"]').forEach(function (r) {
    r.addEventListener("change", function () {
      var min = Calc.MIN_DOWN[r.value];
      if (U.num(f.downPct) < min) { f.downPct.value = min; range.value = min; }
      calc();
    });
  });
  form.addEventListener("input", calc);
  form.addEventListener("submit", function (e) { e.preventDefault(); });

  var last = null;
  function calc() {
    if (taxNowAuto) f.taxNow.value = Math.round(U.num(f.price) * S.typicalTaxPct / 100 / 100) * 100;
    var o = {
      price: U.num(f.price), loanType: U.radio("loanType"), downPct: U.num(f.downPct), ratePct: U.num(f.rate),
      firstYearTax: U.num(f.taxNow), taxPct: U.num(f.taxPct), insYr: U.num(f.insYr), hoaMo: U.num(f.hoa), concessions: U.num(f.concessions), dpa: $("#dpa").checked,
      lenderFees: U.num(f.lenderFees), appraisal: U.num(f.appraisal), titleClosing: U.num(f.titleClosing), recording: U.num(f.recording), inspection: U.num(f.inspection)
    };
    var r = last = Calc.buyCost(o);
    $("#down-out").textContent = U.money(r.down) + " (" + r.downPct + "%)";
    $("#o-cash").textContent = U.money(r.cashToClose);
    $("#o-cash-sub").textContent = "plus about " + U.money(r.inspection) + " for the inspection beforehand";
    $("#o-monthly").textContent = U.money(r.monthly);
    $("#o-monthly-sub").textContent = r.monthlyReset > r.monthly + 5
      ? "first year; about " + U.money(r.monthlyReset) + " once taxes reset"
      : "principal, interest, taxes, insurance";

    var notes = [];
    if (r.downClamped) notes.push((r.loanType === "fha" ? "FHA" : "Conventional") + " loans need at least " + Calc.MIN_DOWN[r.loanType] + "% down, so I used that.");
    if (r.financedFee > 0) notes.push("Includes a " + r.feePct + "% " + r.feeName + " (" + U.money(r.financedFee) + ") rolled into the loan." + (r.loanType === "va" ? " Veterans with a service-connected disability rating are usually exempt." : ""));
    if (r.loanType === "conv" && r.mi > 0) notes.push("PMI is a rough estimate. It drops off once you reach 20% equity.");
    if (r.loanType === "fha") notes.push("FHA mortgage insurance usually stays for the life of the loan when you put less than 10% down.");
    $("#notes").innerHTML = notes.map(function (n) { return '<p class="small" style="color:var(--on-deep-2);margin-top:4px">' + U.esc(n) + "</p>"; }).join("");

    Charts.stackedBar($("#monthly-bar"), [
      { label: "Principal & interest", value: r.pi, color: "--s1" },
      { label: "Property taxes", value: r.tax, color: "--s2" },
      { label: "Insurance", value: r.ins, color: "--s3" },
      { label: r.loanType === "fha" ? "FHA mortgage insurance" : "PMI", value: r.mi, color: "--s4" },
      { label: "HOA", value: r.hoa, color: "--s5" }
    ], { label: "Monthly payment breakdown" });

    var rows = [["Down payment", r.down]];
    r.closingItems.forEach(function (i) { rows.push([i.label, i.value]); });
    r.prepaidItems.forEach(function (i) { rows.push([i.label, i.value]); });
    var html = rows.map(function (x) { return "<div><dt>" + U.esc(x[0]) + "</dt><dd>" + U.money(x[1]) + "</dd></div>"; }).join("");
    if (r.concessions > 0) html += '<div class="minus"><dt>Seller credit</dt><dd>−' + U.money(r.concessions) + "</dd></div>";
    if (r.dpa > 0) html += '<div class="minus"><dt>MI 10K DPA</dt><dd>−' + U.money(r.dpa) + "</dd></div>";
    html += '<div class="total"><dt>Cash to close</dt><dd>' + U.money(r.cashToClose) + "</dd></div>";
    $("#cash-lines").innerHTML = html;
    $("#o-income").textContent = "Rule of thumb: keeping this payment near 31% of gross income takes about " + U.money(Math.round(r.incomeRule / 1000) * 1000) + " a year, before other debts.";
  }
  window.buyNote = function () {
    if (!last) return "";
    return "From the true-cost calculator: " + U.money(last.price) + " home, " + last.downPct + "% down (" + last.loanType.toUpperCase() + "), about " +
      U.money(last.cashToClose) + " to close and " + U.money(last.monthly) + "/mo the first year.";
  };
  calc();
})();
