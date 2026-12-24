/* Analytics consent for visitors in Europe (EEA, UK, Switzerland).
   Google Consent Mode keeps analytics off there until the visitor agrees; everyone else
   gets cookieless-by-default ads and normal analytics. Choice is kept in localStorage. */
(function () {
  var KEY = "ig-consent";
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    if (window.gtag) window.gtag("consent", "update", { analytics_storage: v });
  }
  function inEurope() {
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
      return /^Europe\//.test(tz) || /^(Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe))$/.test(tz);
    } catch (e) { return false; }
  }
  function banner() {
    if (document.getElementById("ig-consent")) return;
    var b = document.createElement("div");
    b.id = "ig-consent";
    b.setAttribute("role", "region");
    b.setAttribute("aria-label", "Cookie choice");
    b.style.cssText = "position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;background:#fff;color:#111827;border:1px solid #e5e7eb;border-radius:14px;box-shadow:0 28px 56px -28px rgba(6,34,25,.4);padding:16px 18px;font-size:15px;line-height:1.5";
    b.innerHTML = '<p style="margin:0 0 12px">We use Google Analytics to see which pages help people, so we can make the site better. No ads, and your invoices are never shared. <a href="/privacy/" style="color:#0a7a53">Privacy</a></p>' +
      '<div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap">' +
      '<button type="button" data-v="denied" style="min-height:40px;padding:8px 16px;border-radius:8px;border:1px solid #d1d5db;background:#fff;color:#111827;font:inherit;cursor:pointer">Decline</button>' +
      '<button type="button" data-v="granted" style="min-height:40px;padding:8px 16px;border-radius:8px;border:0;background:#0a7a53;color:#fff;font:inherit;font-weight:600;cursor:pointer">Accept</button></div>';
    b.addEventListener("click", function (e) {
      var v = e.target && e.target.getAttribute && e.target.getAttribute("data-v");
      if (v) { set(v); b.remove(); }
    });
    document.body.appendChild(b);
  }
  // A link or button with data-cookie-settings opens the choice again (privacy page)
  document.addEventListener("click", function (e) {
    var t = e.target && e.target.closest && e.target.closest("[data-cookie-settings]");
    if (t) { e.preventDefault(); banner(); }
  });
  if (!get() && inEurope()) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", banner);
    else banner();
  }
})();
