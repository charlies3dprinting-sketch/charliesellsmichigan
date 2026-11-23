/* Pure math for every calculator on the site. No DOM access, so it can be tested in Node. */
(function (root) {
  "use strict";

  function pmt(principal, ratePct, years) {
    if (principal <= 0) return 0;
    var r = ratePct / 100 / 12, n = years * 12;
    if (r === 0) return principal / n;
    return principal * r / (1 - Math.pow(1 + r, -n));
  }

  function balanceAfter(principal, ratePct, years, monthsPaid) {
    if (principal <= 0) return 0;
    var r = ratePct / 100 / 12, n = years * 12, k = Math.min(monthsPaid, n);
    if (r === 0) return principal * (1 - k / n);
    var p = pmt(principal, ratePct, years);
    return principal * Math.pow(1 + r, k) - p * (Math.pow(1 + r, k) - 1) / r;
  }

  /* Rough conventional PMI for good credit (740+), annual % of the loan, by loan-to-value. Real quotes depend on credit score. */
  function pmiRate(ltv) {
    if (ltv <= 0.80) return 0;
    if (ltv <= 0.85) return 0.19;
    if (ltv <= 0.90) return 0.30;
    if (ltv <= 0.95) return 0.42;
    return 0.58;
  }

  var MIN_DOWN = { conv: 3, fha: 3.5, va: 0 };

  /* Buyer: cash to close and monthly payment. */
  function buyCost(o) {
    var loanType = o.loanType || "conv";
    var downPct = Math.max(o.downPct, MIN_DOWN[loanType]);
    var price = Math.max(0, o.price);
    var down = price * downPct / 100;
    var baseLoan = price - down;
    var ltv = price > 0 ? baseLoan / price : 0;

    var feePct = 0, feeName = "";
    if (loanType === "fha") { feePct = 1.75; feeName = "FHA upfront mortgage insurance"; }
    if (loanType === "va") { feePct = downPct < 5 ? 2.15 : (downPct < 10 ? 1.5 : 1.25); feeName = "VA funding fee"; }
    var financedFee = baseLoan * feePct / 100;
    var loan = baseLoan + financedFee;

    var pi = pmt(loan, o.ratePct, 30);
    /* Michigan: the first year's taxes stay at the seller's capped level; they reset the year after a sale. */
    var taxReset = price * o.taxPct / 100 / 12;
    var tax = o.firstYearTax != null ? o.firstYearTax / 12 : taxReset;
    var ins = o.insYr / 12;
    var mi = 0;
    if (loanType === "conv") mi = baseLoan * pmiRate(ltv) / 100 / 12;
    if (loanType === "fha") mi = baseLoan * (downPct < 5 ? 0.55 : 0.50) / 100 / 12;
    var hoa = o.hoaMo || 0;
    var monthly = pi + tax + ins + mi + hoa;
    var monthlyReset = pi + taxReset + ins + mi + hoa;

    var closingItems = [
      { label: "Lender fees", value: o.lenderFees },
      { label: "Appraisal", value: o.appraisal },
      { label: "Title & settlement (buyer side)", value: o.titleClosing },
      { label: "County recording", value: o.recording }
    ];
    var closing = closingItems.reduce(function (s, i) { return s + i.value; }, 0);

    var prepaidItems = [
      { label: "First year of homeowners insurance", value: o.insYr },
      { label: "Escrow cushion (3 mo. taxes, 2 mo. insurance)", value: tax * 3 + ins * 2 },
      { label: "Prepaid interest (about 15 days)", value: loan * o.ratePct / 100 / 365 * 15 }
    ];
    var prepaids = prepaidItems.reduce(function (s, i) { return s + i.value; }, 0);

    var concessions = Math.min(Math.max(0, o.concessions || 0), closing + prepaids);
    var beforeDpa = down + closing + prepaids - concessions;
    var dpa = o.dpa ? Math.min(10000, beforeDpa) : 0;
    var cashToClose = beforeDpa - dpa;

    return {
      loanType: loanType, downPct: downPct, downClamped: downPct !== o.downPct,
      price: price, down: down, baseLoan: baseLoan, ltv: ltv, financedFee: financedFee, feeName: feeName, feePct: feePct, loan: loan,
      pi: pi, tax: tax, taxReset: taxReset, ins: ins, mi: mi, hoa: hoa, monthly: monthly, monthlyReset: monthlyReset,
      closingItems: closingItems, closing: closing, prepaidItems: prepaidItems, prepaids: prepaids,
      concessions: concessions, dpa: dpa, cashToClose: cashToClose,
      inspection: o.inspection || 0, totalCash: cashToClose + (o.inspection || 0),
      incomeRule: monthly / 0.31 * 12
    };
  }

  /* Michigan transfer tax, as Liberty Title's net sheet lists it: state $3.75 and county revenue stamps $0.55 per $500. */
  function transferTax(price) {
    var units = Math.ceil(Math.max(0, price) / 500);
    return { state: units * 3.75, county: units * 0.55, total: units * 4.30 };
  }

  /* Owner's title policy, Liberty Title's standard (basic) rate, read from their seller net calculator, Nov 2026. */
  var TITLE_RATES = [[100000, 964], [150000, 1192], [200000, 1419], [250000, 1607], [300000, 1794], [350000, 1955],
    [400000, 2115], [500000, 2436], [600000, 2757], [750000, 3239], [1000000, 4041]];
  function ownerTitleEstimate(price) {
    var t = TITLE_RATES, i;
    if (price <= t[0][0]) return Math.max(500, Math.round(t[0][1] - (t[0][0] - price) * (t[1][1] - t[0][1]) / (t[1][0] - t[0][0])));
    for (i = 1; i < t.length; i++) {
      if (price <= t[i][0]) return Math.round(t[i - 1][1] + (price - t[i - 1][0]) * (t[i][1] - t[i - 1][1]) / (t[i][0] - t[i - 1][0]));
    }
    return Math.round(t[t.length - 1][1] + (price - t[t.length - 1][0]) * 0.003208);
  }

  /* Liberty Title's flat seller fees */
  var SELLER_FEES = [
    { label: "Settlement fee", value: 150 },
    { label: "Deed preparation (attorney fee)", value: 95 },
    { label: "Lien release tracking", value: 35 },
    { label: "Tax coordination", value: 25 }
  ];
  var PAYOFF_PROCESSING = 50;

  function sellerNet(o) {
    var price = Math.max(0, o.price);
    var listFee = price * o.listPct / 100;
    var buyerFee = price * o.buyerPct / 100;
    var tt = transferTax(price);
    var title = o.title != null ? o.title : ownerTitleEstimate(price);
    var fees = SELLER_FEES.reduce(function (s, f) { return s + f.value; }, 0) + (o.payoff > 0 ? PAYOFF_PROCESSING : 0);
    var items = [
      { key: "payoff", label: "Mortgage payoff", value: o.payoff },
      { key: "commission", label: "Agent commissions", value: listFee + buyerFee },
      { key: "transfer", label: "Transfer tax & revenue stamps", value: tt.total },
      { key: "title", label: "Title policy & closing fees", value: title + fees },
      { key: "other", label: "Taxes due, credits & other", value: (o.taxesDue || 0) + (o.concessions || 0) + (o.other || 0) }
    ];
    var costs = items.reduce(function (s, i) { return s + i.value; }, 0);
    var sellingCosts = costs - o.payoff;
    return { price: price, items: items, listFee: listFee, buyerFee: buyerFee, transfer: tt, title: title, fees: fees,
      costs: costs, sellingCosts: sellingCosts, net: price - costs, netBeforePayoff: price - sellingCosts };
  }

  /* Rental analysis: buy and hold, with an optional BRRRR refinance. */
  function deal(o) {
    var down = o.price * o.downPct / 100;
    var loan = o.price - down;
    var pi = pmt(loan, o.ratePct, o.termYrs);
    var gross = o.rentMo + (o.otherMo || 0);
    var vacancy = gross * o.vacancyPct / 100;
    var egi = gross - vacancy;
    var repairs = gross * o.repairsPct / 100;
    var capex = gross * o.capexPct / 100;
    var mgmt = egi * o.mgmtPct / 100;
    var taxes = o.taxesYr / 12, ins = o.insYr / 12, hoa = o.hoaMo || 0, util = o.utilitiesMo || 0;
    var opex = repairs + capex + mgmt + taxes + ins + hoa + util;
    var noi = egi - opex;
    var cashFlow = noi - pi;
    var cashIn = down + o.closingCosts + o.rehab;
    var coc = cashIn > 0 ? cashFlow * 12 / cashIn * 100 : 0;
    var cap = o.price > 0 ? noi * 12 / o.price * 100 : 0;
    var dscr = pi > 0 ? noi / pi : Infinity;
    var onePct = (o.price + o.rehab) > 0 ? o.rentMo / (o.price + o.rehab) * 100 : 0;
    var paydown = loan - balanceAfter(loan, o.ratePct, o.termYrs, 12);
    var apprec = (o.price + (o.rehabValueAdd || 0)) * o.appreciationPct / 100;
    var totalReturn = cashIn > 0 ? (cashFlow * 12 + paydown + apprec) / cashIn * 100 : 0;

    var result = {
      down: down, loan: loan, pi: pi, gross: gross, vacancy: vacancy, egi: egi,
      expenses: [
        { label: "Property taxes", value: taxes }, { label: "Insurance", value: ins },
        { label: "Repairs", value: repairs }, { label: "Capital reserves", value: capex },
        { label: "Management", value: mgmt }, { label: "HOA & utilities", value: hoa + util }
      ],
      opex: opex, noi: noi, cashFlow: cashFlow, cashIn: cashIn, coc: coc, cap: cap, dscr: dscr, onePct: onePct,
      paydown: paydown, apprec: apprec, totalReturn: totalReturn
    };

    var verdict;
    if (cashFlow < 0) verdict = { level: "critical", label: "Loses money monthly", detail: "Rent doesn't cover the mortgage and expenses." };
    else if (cashFlow >= 150 && dscr >= 1.2) verdict = { level: "good", label: "Cash flows", detail: "Rent covers every expense with room to spare, plus equity and appreciation on top." };
    else verdict = { level: "warning", label: "Thin margin", detail: "Positive, but one vacancy or repair could wipe out a year of profit." };

    var brrrr = null;
    if (o.mode === "brrrr") {
      var newLoan = o.arv * o.refiLtvPct / 100;
      var oldBal = balanceAfter(loan, o.ratePct, o.termYrs, o.monthsToRefi || 6);
      var cashOut = newLoan - oldBal - o.refiCosts;
      var cashLeft = cashIn - cashOut;
      var newPi = pmt(newLoan, o.refiRatePct, 30);
      var newFlow = noi - newPi;
      var newPaydown = newLoan - balanceAfter(newLoan, o.refiRatePct, 30, 12);
      brrrr = {
        newLoan: newLoan, oldBal: oldBal, cashOut: cashOut, cashLeft: cashLeft, newPi: newPi, newFlow: newFlow,
        newCoc: cashLeft > 0 ? newFlow * 12 / cashLeft * 100 : Infinity,
        newDscr: newPi > 0 ? noi / newPi : Infinity,
        totalReturn: cashLeft > 0 ? (newFlow * 12 + newPaydown + o.arv * o.appreciationPct / 100) / cashLeft * 100 : Infinity
      };
      if (newFlow < 0) verdict = { level: "critical", label: "Loses money after refi", detail: "The bigger loan's payment is more than the rent can carry." };
      else if (cashLeft <= 0) verdict = { level: "good", label: "All cash back out", detail: "You recover everything you put in and still cash flow." };
      else if (newFlow >= 150 && brrrr.newDscr >= 1.2) verdict = { level: "good", label: "Cash flows after refi", detail: "Rent still covers the bigger loan with room to spare." };
      else verdict = { level: "warning", label: "Thin after refi", detail: "Positive cash flow, but not much cushion on the cash still in the deal." };
      result.brrrr = brrrr;
    }
    result.verdict = verdict;

    /* 10-year projection */
    var years = [], cum = 0, startValue = o.mode === "brrrr" ? o.arv : o.price;
    var projLoan = o.mode === "brrrr" ? brrrr.newLoan : loan;
    var projRate = o.mode === "brrrr" ? o.refiRatePct : o.ratePct;
    var projTerm = o.mode === "brrrr" ? 30 : o.termYrs;
    var projPi = pmt(projLoan, projRate, projTerm);
    for (var y = 0; y <= 10; y++) {
      var value = startValue * Math.pow(1 + o.appreciationPct / 100, y);
      var bal = balanceAfter(projLoan, projRate, projTerm, y * 12);
      if (y > 0) {
        var g = Math.pow(1 + o.rentGrowthPct / 100, y - 1), e = Math.pow(1 + o.expenseGrowthPct / 100, y - 1);
        var yGross = gross * g, yEgi = yGross * (1 - o.vacancyPct / 100);
        var yVar = yGross * (o.repairsPct + o.capexPct) / 100 + yEgi * o.mgmtPct / 100;
        var yFixed = (taxes + ins + hoa + util) * e;
        cum += (yEgi - yVar - yFixed - projPi) * 12;
      }
      years.push({ year: y, equity: value - bal, cumCash: cum });
    }
    result.projection = years;
    return result;
  }

  /* Rent vs buy, month by month. Both sides invest whatever the other side spends more on. */
  function rentVsBuy(o) {
    var horizon = 15;
    var down = o.price * o.downPct / 100;
    var loan = o.price - down;
    var closing = o.price * o.closingPct / 100;
    var pi = pmt(loan, o.ratePct, 30);
    var mr = Math.pow(1 + o.investPct / 100, 1 / 12) - 1;
    var renterPort = down + closing, buyerPort = 0;
    var value = o.price, rent = o.rent, ins = o.insYr / 12;
    var tax = o.price * (o.firstTaxPct != null ? o.firstTaxPct : o.taxPct) / 100 / 12;
    var out = [], firstMonth = null;

    for (var m = 1; m <= horizon * 12; m++) {
      var bal = balanceAfter(loan, o.ratePct, 30, m - 1);
      var pmi = bal / o.price > 0.78 ? loan * pmiRate(loan / o.price) / 100 / 12 : 0;
      var owner = pi + tax + ins + pmi + value * o.maintPct / 100 / 12;
      var renter = rent + 15;
      if (firstMonth === null) firstMonth = { owner: owner, renter: renter, pi: pi, tax: tax, ins: ins, pmi: pmi, maint: value * o.maintPct / 100 / 12 };
      renterPort *= 1 + mr; buyerPort *= 1 + mr;
      var diff = owner - renter;
      if (diff > 0) renterPort += diff; else buyerPort -= diff;
      value *= Math.pow(1 + o.appreciationPct / 100, 1 / 12);
      if (m % 12 === 0) {
        var balEnd = balanceAfter(loan, o.ratePct, 30, m);
        var buyNW = value - balEnd - value * o.sellPct / 100 + buyerPort;
        out.push({ year: m / 12, buy: buyNW, rent: renterPort });
        rent *= 1 + o.rentGrowthPct / 100;
        tax = m === 12 ? o.price * o.taxPct / 100 / 12 : tax * 1.025;
        ins *= 1.03;
      }
    }
    var breakEven = null;
    for (var i = 0; i < out.length; i++) { if (out[i].buy >= out[i].rent) { breakEven = out[i].year; break; } }
    var at = out[Math.min(Math.max(o.years, 1), horizon) - 1];
    return { series: out, breakEven: breakEven, at: at, firstMonth: firstMonth, upfront: down + closing };
  }

  var api = { pmt: pmt, balanceAfter: balanceAfter, pmiRate: pmiRate, buyCost: buyCost, transferTax: transferTax,
    ownerTitleEstimate: ownerTitleEstimate, sellerNet: sellerNet, SELLER_FEES: SELLER_FEES, PAYOFF_PROCESSING: PAYOFF_PROCESSING, deal: deal, rentVsBuy: rentVsBuy, MIN_DOWN: MIN_DOWN };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Calc = api;
})(this);
