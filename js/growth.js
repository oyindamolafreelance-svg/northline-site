// Kayonne Growth pages: the job-value calculator and the mobile "Book a free call" bar.
// The animations are CSS only; this file adds no motion of its own.
(function () {
  var v = document.getElementById("calc-value"), j = document.getElementById("calc-jobs"), out = document.getElementById("calc-out");
  if (v && j && out) {
    var usd = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
    var calc = function () {
      var a = parseFloat(v.value), b = parseFloat(j.value);
      if (!(a > 0) || !(b > 0)) { out.textContent = "Enter your numbers to see the total."; return; }
      var m = a * b;
      out.textContent = "That's " + usd.format(m) + " a month, or " + usd.format(m * 12) + " a year.";
    };
    v.addEventListener("input", calc); j.addEventListener("input", calc);
  }
  // Service pages: buttons open a short pop-up form, sent in the background so the visitor stays on the page.
  var dlg = document.getElementById("trial"), tf = document.getElementById("trial-form");
  if (dlg && tf && dlg.showModal) {
    var opener = null;
    [].slice.call(document.querySelectorAll('[data-dialog="trial"], a[href$="#trial"]')).forEach(function (b) {
      b.addEventListener("click", function (e) { e.preventDefault(); opener = b; dlg.showModal(); var f = document.getElementById("t-name"); if (f) f.focus(); });
    });
    dlg.addEventListener("close", function () { if (opener) opener.focus(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg || e.target.hasAttribute("data-close")) dlg.close(); });
    var msg = tf.querySelector(".trial-msg");
    tf.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!tf.reportValidity()) return;
      var btn = tf.querySelector('button[type="submit"]'); btn.disabled = true;
      var data = {}; new FormData(tf).forEach(function (v, k) { data[k] = v; });
      fetch(tf.action, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function () {
          [].slice.call(tf.querySelectorAll(".trial-fields, .check, button[type=submit]")).forEach(function (el) { (el.closest("p") || el).hidden = true; });
          msg.textContent = msg.dataset.thanks; msg.hidden = false; msg.classList.remove("err");
        })
        .catch(function () {
          btn.disabled = false; msg.hidden = false; msg.classList.add("err");
          msg.textContent = "Sorry, that did not send. Please try again, or email hello@kayonnecreatives.com.";
        });
    });
  }

  // The bar shows on phones and hides while the closing button is on screen.
  var bar = document.getElementById("book-bar"), close = document.getElementById("g-close");
  if (bar && close && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { bar.classList.toggle("hide", e.isIntersecting); });
    }).observe(close);
  }
})();
