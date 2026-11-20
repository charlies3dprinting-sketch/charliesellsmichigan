/* About page: reviews */
(function () {
  "use strict";
  var S = window.SITE, $ = U.$;
  $("#quotes").innerHTML = S.testimonials.map(function (t) {
    return '<figure class="quote"><p>' + U.esc(t.quote) + "</p><footer><b>" + U.esc(t.name) + "</b>, " + U.esc(t.role.toLowerCase()) + ", " + U.esc(t.date) + "</footer></figure>";
  }).join("");
  $("#review-list").innerHTML = S.recentReviews.map(function (r) {
    return '<li><span class="stars" aria-label="5 stars">★★★★★</span><span class="w">' + U.esc(r.what) + '</span><span class="m">' + U.esc(r.name) + ", " + U.esc(r.note) + ", " + U.esc(r.date) + "</span></li>";
  }).join("");
})();
