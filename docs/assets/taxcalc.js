/* Property tax calculator: estimated taxes the year after a purchase, from window.TAXES. */
(function () {
  "use strict";
  var T = window.TAXES, $ = U.$;
  var price = $("#tc-price"), seller = $("#tc-seller"), place = $("#tc-place");
  if (!price) return;

  /* Group the rows by county, cities first, then townships */
  var groups = {};
  T.rows.forEach(function (r) { (groups[r.county] = groups[r.county] || []).push(r); });
  place.innerHTML = Object.keys(groups).map(function (c) {
    var rows = groups[c].slice().sort(function (a, b) {
      var ca = a.unit.indexOf("City") === 0 ? 0 : 1, cb = b.unit.indexOf("City") === 0 ? 0 : 1;
      return ca - cb || a.unit.localeCompare(b.unit) || a.school.localeCompare(b.school);
    });
    return '<optgroup label="' + c + ' County">' + rows.map(function (r) {
      return '<option value="' + r.id + '"' + (r.id === "ypsi-city" ? " selected" : "") + ">" + U.esc(r.unit + " · " + r.school) + "</option>";
    }).join("") + "</optgroup>";
  }).join("");

  /* Pre-select from ?place= so area pages can link straight to their row */
  try {
    var q = new URLSearchParams(location.search);
    if (q.get("place") && T.rows.some(function (r) { return r.id === q.get("place"); })) place.value = q.get("place");
    if (q.get("price")) price.value = Number(q.get("price")).toLocaleString("en-US");
  } catch (e) {}

  function fmt(el) { var v = U.num(el); if (v) el.value = Math.round(v).toLocaleString("en-US"); }

  function render() {
    var p = U.num(price), r = T.rows.filter(function (x) { return x.id === place.value; })[0];
    var use = U.radio("tc-use") || "pre", mills = use === "pre" ? r.pre : r.non;
    var tv = p * T.sevPct / 100, yr = tv * mills / 1000;
    $("#tc-year").textContent = U.money(yr);
    $("#tc-month").textContent = U.money(yr / 12);
    $("#tc-mills").textContent = mills.toFixed(2);
    $("#tc-tv").textContent = U.money(tv);
    $("#tc-eff").textContent = p ? U.pct(yr / p * 100, 2) : "—";
    var s = U.num(seller), jump = $("#tc-jump");
    if (s > 0) {
      var d = yr - s;
      jump.innerHTML = d > 0
        ? "That's about <b>" + U.money(d) + " a year more</b> than the seller pays now (" + U.money(d / 12) + " a month). Plan your budget on the higher number."
        : "That's about the same as or less than the seller's current bill.";
    } else {
      var other = use === "pre" ? r.non : r.pre;
      jump.textContent = use === "pre"
        ? "As a rental or second home it would be about " + U.money(tv * other / 1000) + " a year."
        : "As your primary home with the homestead exemption it would be about " + U.money(tv * other / 1000) + " a year.";
    }
  }
  [price, seller].forEach(function (el) {
    el.addEventListener("input", render);
    el.addEventListener("blur", function () { fmt(el); });
  });
  place.addEventListener("change", render);
  U.$$('input[name="tc-use"]').forEach(function (i) { i.addEventListener("change", render); });
  render();
})();
