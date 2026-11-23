/* Home value wizard and seller net sheet */
(function () {
  "use strict";
  var S = window.SITE, $ = U.$, $$ = U.$$;

  /* Wizard */
  var wiz = $("#wiz"), steps = $$(".wstep", wiz), bars = $$(".progress i", wiz), step = 1;
  var back = $("#w-back"), next = $("#w-next"), err = $("#w-err");
  function show(n) {
    step = n;
    steps.forEach(function (s) { s.hidden = +s.getAttribute("data-step") !== n; });
    bars.forEach(function (b, i) { b.classList.toggle("on", i < n); });
    back.hidden = n === 1;
    next.textContent = n === steps.length ? "Send me my value" : "Next";
    err.textContent = "";
    var first = $('.wstep[data-step="' + n + '"] input, .wstep[data-step="' + n + '"] select', wiz);
    if (first && n > 1) first.focus();
  }
  back.addEventListener("click", function () { show(step - 1); });
  wiz.addEventListener("submit", function (e) {
    e.preventDefault();
    if (step === 1 && !$("#w-street").value.trim()) { err.textContent = "Add the street address so Charlie can pull sales near it."; return; }
    if (step < steps.length) { show(step + 1); return; }
    var name = $("#w-name").value.trim(), phone = $("#w-phone").value.trim(), email = $("#w-email").value.trim();
    if (!name) { err.textContent = "Add your name."; return; }
    if (!phone && !email) { err.textContent = "Add a phone number or an email so Charlie can send your value."; return; }
    var addr = $("#w-street").value.trim() + ", " + $("#w-city").value + " " + $("#w-zip").value.trim();
    var payload = {
      _subject: "Home value request: " + addr, topic: "Home value", name: name, phone: phone, email: email, address: addr,
      type: U.radio("w-type"), beds: $("#w-beds").value, baths: $("#w-baths").value, sqft: $("#w-sqft").value, year: $("#w-year").value,
      condition: U.radio("w-cond"), updates: $("#w-updates").value, timeline: U.radio("w-time")
    };
    next.disabled = true; next.textContent = "Sending…";
    U.sendLead(payload).then(function (res) {
      steps.forEach(function (s) { s.hidden = true; });
      $("#w-nav").hidden = true; $("#w-done").hidden = false;
      bars.forEach(function (b) { b.classList.add("on"); });
      $("#w-addr").textContent = $("#w-street").value.trim();
      $("#w-preview").hidden = !res.preview;
    }).catch(function () {
      err.textContent = "That didn't go through. Call or text Charlie at " + S.phone + " instead.";
    }).then(function () { next.disabled = false; if (!$("#w-done").hidden) return; next.textContent = "Send me my value"; });
  });
  show(1);

  /* Arriving from the homepage's quick value form */
  (function prefill() {
    var d = null;
    try { d = JSON.parse(sessionStorage.getItem("qv") || "null"); sessionStorage.removeItem("qv"); } catch (e) {}
    if (!d) {
      try { var q = new URLSearchParams(location.search); if (q.get("street")) d = { street: q.get("street"), zip: q.get("zip") || "" }; } catch (e) {}
    }
    if (!d || !d.street) return;
    $("#w-street").value = d.street; $("#w-zip").value = d.zip || "";
    var z = d.zip || "", city = null;
    if (/^4819[78]$/.test(z)) city = "Ypsilanti";
    else if (/^481(0[3-9])$/.test(z)) city = "Ann Arbor";
    else if (z === "48176") city = "Saline";
    else if (z === "48130") city = "Dexter";
    else if (/^4811[12]$/.test(z)) city = "Belleville / Van Buren Twp";
    if (city) $("#w-city").value = city;
    show(2);
    wiz.scrollIntoView({ block: "start" });
  })();

  /* Net sheet */
  var form = $("#net-form"), titleEl = $("#n-title"), titleAuto = true, last = null;
  titleEl.addEventListener("input", function () { titleAuto = false; $("#n-title-hint").textContent = "Your number."; });
  form.addEventListener("input", calc);
  form.addEventListener("submit", function (e) { e.preventDefault(); });

  function calc() {
    var price = U.num($("#n-price"));
    if (titleAuto) titleEl.value = Calc.ownerTitleEstimate(price);
    var payoff = U.num($("#n-payoff"));
    var r = last = Calc.sellerNet({
      price: price, payoff: payoff, listPct: U.num($("#n-list")), buyerPct: U.num($("#n-buyer")),
      title: U.num(titleEl), taxesDue: U.num($("#n-taxes")), concessions: U.num($("#n-conc")), other: U.num($("#n-other"))
    });
    $("#n-fees").value = Math.round(r.fees).toLocaleString("en-US");
    $("#n-fees-hint").textContent = Calc.SELLER_FEES.map(function (fe) { return "$" + fe.value + " " + fe.label.toLowerCase(); }).join(", ") +
      (payoff > 0 ? ", $" + Calc.PAYOFF_PROCESSING + " payoff processing" : "") + ".";
    $("#n-net").textContent = U.money(r.net);
    $("#n-net-sub").textContent = r.price > 0
      ? "after " + U.money(r.sellingCosts) + " in commissions and closing costs (" + U.pct(r.sellingCosts / r.price * 100, 1) + " of the price)"
      : "";
    var colors = { payoff: "--s1", commission: "--s2", transfer: "--s3", title: "--s4", other: "--s5" };
    var segs = [];
    r.items.forEach(function (i) { segs.push({ label: i.label, value: i.value, color: colors[i.key] }); });
    segs.push({ label: "Your take-home", value: Math.max(0, r.net), color: "--green", always: true });
    Charts.stackedBar($("#net-bar"), segs, { label: "Sale price breakdown" });
    $("#n-tt").textContent = "Transfer tax here: " + U.money(r.transfer.state) + " state plus " + U.money(r.transfer.county) +
      " county revenue stamps. Some sellers whose home lost value qualify for a state exemption. Ask me.";
  }
  window.sellNote = function () {
    if (!last) return "";
    return "From the net sheet: sale price " + U.money(last.price) + ", estimated take-home " + U.money(last.net) + ".";
  };
  calc();
})();
