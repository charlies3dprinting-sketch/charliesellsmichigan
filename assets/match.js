/* Neighborhood matcher: scores each area on budget, commute and what the buyer cares about. */
(function () {
  "use strict";
  var data = JSON.parse(document.getElementById("match-data").textContent);
  var budget = U.$("#m-budget"), out = U.$("#m-budget-out"), maxEl = U.$("#m-max"), res = U.$("#match-out");
  var TO = { a2: "Ann Arbor", emu: "Ypsi and EMU", dtw: "the airport", det: "downtown Detroit" };
  var TAG = { walkable: "Walkable downtown", historic: "Older, historic houses", newer: "Newer construction", water: "Lake or river nearby",
    smalltown: "Small-town feel", lowtax: "Lower-tax options", trails: "Trails and parks", transit: "All-day bus to Ann Arbor" };

  function score(a, b, to, max, tags) {
    var s = 0, why = [], ratio = a.median / b;
    if (ratio <= 1) { s += 4; why.push("Median " + U.money(a.median) + " fits your budget"); }
    else if (ratio <= 1.15) { s += 1.5; why.push("Median " + U.money(a.median) + " is a little over; smaller homes and condos fit"); }
    else { s -= (ratio - 1) * 30; why.push("Median " + U.money(a.median) + " is above your budget"); }
    if (to !== "none") {
      var t = a.commute[to];
      if (t <= max) { s += 3 - t / 20; why.push("About " + t + " minutes to " + TO[to]); }
      else { s -= (t - max) / 5; why.push("About " + t + " minutes to " + TO[to] + ", longer than you wanted"); }
    }
    var hits = tags.filter(function (t) { return a.tags.indexOf(t) >= 0; });
    s += hits.length * 2;
    if (tags.indexOf("lowtax") >= 0) s += (55 - a.lowMills) / 6;
    if (hits.length) why.push(hits.map(function (t) { return TAG[t]; }).join(", "));
    return { a: a, s: s, why: why };
  }

  function render() {
    var b = +budget.value, to = U.radio("m-to") || "a2", max = +maxEl.value;
    var tags = U.$$("#m-tags input:checked").map(function (i) { return i.value; });
    out.textContent = U.money(b);
    var ranked = data.map(function (a) { return score(a, b, to, max, tags); }).sort(function (x, y) { return y.s - x.s; });
    var top = ranked.slice(0, 3), rest = ranked.slice(3);
    res.innerHTML = top.map(function (r, i) {
      var a = r.a;
      return '<div class="match-card' + (r.s < 2 ? " dim" : "") + '">' +
        '<span class="rank">' + (i === 0 ? "Best fit" : "Also fits") + "</span>" +
        "<h3>" + U.esc(a.name) + "</h3>" +
        "<ul>" + r.why.map(function (w) { return "<li>" + U.esc(w) + "</li>"; }).join("") + "</ul>" +
        '<div class="figs"><span><b>' + U.money(a.median) + "</b>median</span>" +
        "<span><b>" + a.mills.toFixed(1) + "</b>homestead mills (" + U.esc(a.unit) + ")</span>" +
        (a.lowMills < a.mills - 1 ? "<span><b>" + a.lowMills.toFixed(1) + "</b>lowest nearby</span>" : "") + "</div>" +
        '<div class="acts"><a class="btn btn-green btn-sm" href="' + (window.ROOT || "") + a.id + '/">' + U.esc(a.name) + " guide</a></div></div>";
    }).join("") +
      '<p class="small">Next best: ' + rest.slice(0, 3).map(function (r) { return '<a href="' + (window.ROOT || "") + r.a.id + '/">' + U.esc(r.a.name) + "</a>"; }).join(", ") + ".</p>";
    var areasField = U.$("#m-areas"), priceField = U.$("#m-price");
    if (areasField) areasField.value = top.map(function (r) { return r.a.name; }).join(", ");
    if (priceField) priceField.value = U.money(b);
  }

  budget.addEventListener("input", render);
  maxEl.addEventListener("change", render);
  U.$$('input[name="m-to"], #m-tags input').forEach(function (i) { i.addEventListener("change", render); });
  render();
})();
