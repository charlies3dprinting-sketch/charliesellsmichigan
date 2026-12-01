/* Shared behavior: navigation, booking dialog, lead forms, number formatting. */
(function () {
  "use strict";
  var S = window.SITE, CFG = window.SITE_CONFIG || { live: false, formEndpoint: "" };

  var U = window.U = {
    $: function (sel, root) { return (root || document).querySelector(sel); },
    $$: function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); },
    money: function (n, opts) {
      opts = opts || {};
      if (!isFinite(n)) return "—";
      var neg = n < 0, a = Math.abs(n), s;
      if (opts.short && a >= 1e6) s = "$" + (a / 1e6).toFixed(a >= 1e7 ? 0 : 2).replace(/\.?0+$/, "") + "M";
      else if (opts.short && a >= 1e4) s = "$" + Math.round(a / 1e3) + "K";
      else s = "$" + Math.round(a).toLocaleString("en-US");
      return (neg ? "−" : "") + s;
    },
    pct: function (n, d) { return isFinite(n) ? n.toFixed(d == null ? 1 : d) + "%" : "∞"; },
    num: function (el) { var v = parseFloat(String(el.value).replace(/[^0-9.\-]/g, "")); return isFinite(v) ? v : 0; },
    radio: function (name, root) { var c = (root || document).querySelector('input[name="' + name + '"]:checked'); return c ? c.value : null; },
    esc: function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  };

  /* Contact details everywhere */
  U.$$("[data-phone]").forEach(function (el) { el.textContent = S.phone; });
  U.$$("[data-email]").forEach(function (el) { el.textContent = S.email; if (el.tagName === "A") el.href = "mailto:" + S.email; });
  U.$$("[data-tel]").forEach(function (el) { el.href = "tel:+1" + S.phoneRaw; });
  U.$$("[data-sms]").forEach(function (el) { el.href = "sms:+1" + S.phoneRaw; });
  U.$$("[data-link]").forEach(function (el) { var k = el.getAttribute("data-link"); if (S.links[k]) el.href = S.links[k]; });
  U.$$("[data-copy-phone]").forEach(function (b) {
    b.addEventListener("click", function () {
      var done = function () { var t = b.textContent; b.textContent = "Copied"; setTimeout(function () { b.textContent = t; }, 1600); };
      try { navigator.clipboard.writeText(S.phone).then(done, function () {}); } catch (e) {}
    });
  });
  var nmlsCo = U.$("[data-nmls-company]");
  if (nmlsCo && S.mloCompanyNmls) { nmlsCo.textContent = " (company NMLS #" + S.mloCompanyNmls + ")"; }
  U.$$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* Mobile nav */
  var menuBtn = U.$(".menu-btn"), nav = U.$(".nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.textContent = open ? "Close" : "Menu";
    });
  }

  /* Lead submission. On the live site this posts to the form service; in preview it only confirms. */
  U.sendLead = function (payload) {
    payload._subject = payload._subject || "Website request: " + (payload.topic || "General");
    if (!CFG.live || !CFG.formEndpoint) return Promise.resolve({ preview: true });
    return fetch(CFG.formEndpoint, {
      method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(payload)
    }).then(function (r) { if (!r.ok) throw new Error("bad status"); return { preview: false }; });
  };

  /* Inline lead forms (listing alerts, investor list, guide questions). Any <form data-lead="Topic"> works:
     named fields are sent as-is, and a sibling .lead-done replaces the form once it's sent. */
  U.$$("form[data-lead]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var err = U.$(".lead-err", f), payload = { topic: f.getAttribute("data-lead"), page: document.title, url: location.href };
      U.$$("input, select, textarea", f).forEach(function (el) {
        if (!el.name) return;
        if ((el.type === "checkbox" || el.type === "radio")) {
          if (!el.checked) return;
          payload[el.name] = payload[el.name] ? payload[el.name] + ", " + el.value : el.value;
        } else if (el.value.trim()) payload[el.name] = el.value.trim();
      });
      if (!payload.name) { err.textContent = "Add your name so Charlie knows who's asking."; return; }
      if (!payload.email && !payload.phone) { err.textContent = "Add an email or a phone number so Charlie can reach you."; return; }
      if (payload.email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(payload.email)) { err.textContent = "That email doesn't look right."; return; }
      err.textContent = "";
      payload._subject = (f.getAttribute("data-subject") || "Website request") + ": " + (payload.area || payload.topic);
      var btn = U.$('button[type="submit"]', f), label = btn.textContent;
      btn.disabled = true; btn.textContent = "Sending…";
      U.sendLead(payload).then(function (res) {
        f.hidden = true;
        var done = f.parentNode.querySelector(".lead-done");
        if (done) { done.hidden = false; var pv = U.$(".lead-preview", done); if (pv) pv.hidden = !res.preview; done.focus && done.focus(); }
      }).catch(function () {
        err.textContent = "That didn't go through. Call or text Charlie at " + S.phone + " instead.";
      }).then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });

  /* Booking dialog */
  var dlg = U.$("#book");
  if (!dlg) return;
  var form = U.$("#book-form", dlg), done = U.$("#book-done", dlg), err = U.$("#book-err", dlg);

  var days = U.$("#book-days", dlg);
  if (days) {
    var d = new Date(), added = 0, html = "";
    d.setHours(12, 0, 0, 0);
    while (added < 6) {
      d.setDate(d.getDate() + 1);
      var wd = d.getDay();
      if (wd === 0) continue;
      var label = d.toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric" });
      html += '<label><input type="radio" name="bday" value="' + label + '"' + (added === 0 ? " checked" : "") + '><span>' + label + "</span></label>";
      added++;
    }
    days.innerHTML = html;
  }
  if (S.bookingUrl) {
    var exact = U.$("#book-exact", dlg);
    if (exact) { exact.hidden = false; exact.href = S.bookingUrl; }
  }

  window.openBooking = function (opts) {
    opts = opts || {};
    form.hidden = false; done.hidden = true; err.textContent = "";
    if (opts.topic) {
      var r = U.$('input[name="btopic"][value="' + opts.topic + '"]', dlg);
      if (r) r.checked = true;
    }
    var note = U.$("#b-note", dlg);
    if (note) note.value = opts.note || "";
    if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
    var first = U.$("#b-name", dlg); if (first) setTimeout(function () { first.focus(); }, 30);
  };
  U.$$("[data-book]").forEach(function (el) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      var noteFn = el.getAttribute("data-note-from");
      var note = noteFn && window[noteFn] ? window[noteFn]() : "";
      window.openBooking({ topic: el.getAttribute("data-book") || "", note: note });
    });
  });
  U.$$("[data-close]", dlg).forEach(function (b) { b.addEventListener("click", function () { dlg.close ? dlg.close() : dlg.removeAttribute("open"); }); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg && dlg.close) dlg.close(); });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var name = U.$("#b-name", dlg).value.trim(), phone = U.$("#b-phone", dlg).value.trim(), email = U.$("#b-email", dlg).value.trim();
    if (!name) { err.textContent = "Add your name so Charlie knows who he's calling."; return; }
    if (!phone && !email) { err.textContent = "Add a phone number or an email so Charlie can confirm the time."; return; }
    err.textContent = "";
    var payload = {
      name: name, phone: phone, email: email,
      topic: U.radio("btopic", dlg) || "General", day: U.radio("bday", dlg) || "", time: U.radio("btime", dlg) || "",
      note: U.$("#b-note", dlg).value.trim(), page: document.title
    };
    var btn = U.$('button[type="submit"]', form); btn.disabled = true; btn.textContent = "Sending…";
    U.sendLead(payload).then(function (res) {
      form.hidden = true; done.hidden = false;
      U.$("#book-when", dlg).textContent = payload.day + (payload.time ? ", " + payload.time.toLowerCase() : "");
      U.$("#book-preview", dlg).hidden = !res.preview;
    }).catch(function () {
      err.textContent = "That didn't go through. Call or text Charlie at " + S.phone + " instead.";
    }).then(function () { btn.disabled = false; btn.textContent = "Request this time"; });
  });
})();
