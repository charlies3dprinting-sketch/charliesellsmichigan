/* Michigan transfer tax calculator, with the principal residence exemption from the state portion. */
(function () {
  "use strict";
  var $ = U.$, price = $("#tt-price");
  if (!price) return;
  function render() {
    var p = U.num(price), tt = Calc.transferTax(p);
    var pre = U.radio("tt-pre") === "yes", sev = U.radio("tt-sev");
    var exempt = pre && sev === "yes";
    var state = exempt ? 0 : tt.state;
    $("#tt-state").textContent = exempt ? "$0 (exempt)" : U.money(tt.state);
    $("#tt-county").textContent = U.money(tt.county);
    $("#tt-total").textContent = U.money(state + tt.county);
    var note = $("#tt-note");
    if (exempt) note.innerHTML = "The state portion likely doesn't apply, which saves about <b>" + U.money(tt.state) + "</b>. Make sure your title company knows before closing, or claim a refund with Treasury Form 2796.";
    else if (pre && sev === "unsure") note.innerHTML = "If your SEV hasn't risen since you bought, you'd save about <b>" + U.money(tt.state) + "</b>. Check the SEV history on your tax bills or ask me to look it up.";
    else note.textContent = "Usually paid by the seller at closing, along with the owner's title policy. It's negotiable in the purchase agreement.";
  }
  price.addEventListener("input", render);
  price.addEventListener("blur", function () { var v = U.num(price); if (v) price.value = Math.round(v).toLocaleString("en-US"); });
  U.$$('input[name="tt-pre"], input[name="tt-sev"]').forEach(function (i) { i.addEventListener("change", render); });
  render();
})();
