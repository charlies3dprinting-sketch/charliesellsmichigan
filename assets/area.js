/* Area and neighborhood guides: payment figures from the same math as the calculators, and sortable tables. */
(function () {
  "use strict";
  var S = window.SITE;

  /* taxPct is this area's own rate after the reset (taxable value x millage), so the payment is the real long-run one */
  function cost(price, taxPct) {
    return Calc.buyCost({ price: price, loanType: "conv", downPct: 3, ratePct: S.rate.thirty, firstYearTax: price * S.typicalTaxPct / 100, taxPct: taxPct || 2.2,
      insYr: 1400, hoaMo: 0, concessions: 0, dpa: false, lenderFees: 1800, appraisal: 600, titleClosing: 950, recording: 60, inspection: 500 });
  }
  U.$$("[data-pay]").forEach(function (el) {
    el.textContent = U.money(cost(+el.getAttribute("data-pay"), +el.getAttribute("data-taxpct")).monthlyReset) + "/mo";
  });
  U.$$("[data-ctc]").forEach(function (el) { el.textContent = U.money(cost(+el.getAttribute("data-ctc")).cashToClose); });

  /* Sortable comparison table: click a column header button */
  U.$$("table [data-sort]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var table = btn.closest("table"), col = +btn.getAttribute("data-sort"), tbody = table.tBodies[0];
      var asc = btn.getAttribute("aria-sort") !== "ascending";
      U.$$("[data-sort]", table).forEach(function (b) { b.removeAttribute("aria-sort"); });
      btn.setAttribute("aria-sort", asc ? "ascending" : "descending");
      var rows = Array.prototype.slice.call(tbody.rows);
      rows.sort(function (a, b) {
        var x = parseFloat(a.cells[col].getAttribute("data-v")), y = parseFloat(b.cells[col].getAttribute("data-v"));
        return asc ? x - y : y - x;
      });
      rows.forEach(function (r) { tbody.appendChild(r); });
    });
  });
})();
