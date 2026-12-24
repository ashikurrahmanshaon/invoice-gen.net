/* invoice-gen.net: the "scan to pay" code on an invoice.
   One field takes a payment link, a euro IBAN or a UPI ID and works out which it is.
   Everything is made in the browser; the money goes straight from the client to the sender. */
(function () {
  "use strict";
  const IG = (window.IG = window.IG || {});
  // bank codes follow the European Payments Council guideline EPC069-12, which leaves the BIC out only inside the EEA
  const EEA = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IS IE IT LV LI LT LU MT NL NO PL PT RO SK SI ES SE".split(" ");
  // the currencies a PayPal.Me link can ask for
  const PAYPAL = "AUD CAD CZK DKK EUR HKD HUF ILS JPY MXN TWD NZD NOK PHP PLN GBP SGD SEK CHF THB USD".split(" ");
  const WHOLE = ["JPY", "HUF", "TWD"];
  const BRANDS = [[/(^|\.)paypal\.(me|com)$/, "PayPal"], [/(^|\.)stripe\.com$/, "Stripe"], [/(^|\.)wise\.com$/, "Wise"], [/(^|\.)revolut\.(me|com)$/, "Revolut"], [/(^|\.)(square\.link|squareup\.com)$/, "Square"], [/(^|\.)venmo\.com$/, "Venmo"], [/(^|\.)cash\.app$/, "Cash App"], [/(^|\.)payoneer\.com$/, "Payoneer"], [/(^|\.)razorpay\.(me|com)$/, "Razorpay"], [/(^|\.)mollie\.(me|com)$/, "Mollie"]];

  function ibanOk(s) {
    if (!/^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$/.test(s)) return false;
    let r = 0;
    for (const c of s.slice(4) + s.slice(0, 4)) for (const d of String(parseInt(c, 36))) r = (r * 10 + +d) % 97;
    return r === 1;
  }
  const amt = (v, cur) => (WHOLE.includes(cur) ? String(Math.round(v)) : Number.isInteger(v) ? String(v) : v.toFixed(2));
  const cut = (s, n) => Array.from(String(s || "").replace(/\s+/g, " ").trim()).slice(0, n).join("");

  /* o: { amount, currency, name, ref }
     gives { text, brand, line, url?, filled } or { off: "why it is not shown" } or { error: "what to fix" } */
  IG.payCode = function (raw, o) {
    const v = String(raw || "").trim(), flat = v.replace(/[\s-]+/g, "").toUpperCase();
    if (!v) return null;
    // UPI (India): name@bank, with no dot after the @
    if (/^[\w.-]{2,}@[a-z][a-z0-9]{1,}$/i.test(v)) {
      if (o.currency !== "INR") return { off: "UPI works in Indian rupees only. Change the currency to INR, or use a payment link." };
      if (!cut(o.name, 9)) return { off: "Add your business name to show the code." };
      return { brand: "UPI", line: v, filled: true, text: "upi://pay?pa=" + v + "&pn=" + encodeURIComponent(cut(o.name, 60)) + "&am=" + o.amount.toFixed(2) + "&cu=INR&tn=" + encodeURIComponent(cut(o.ref, 50)) };
    }
    if (/^\S+@\S+\.\S+$/.test(v)) return { error: "That is an email address. Paste a payment link, an IBAN or a UPI ID." };
    // bank transfer in euros
    if (/^[A-Z]{2}\d{2}[A-Z0-9]{8,}$/.test(flat)) {
      if (!ibanOk(flat)) return { error: "This IBAN has a mistake in it. Check it against your bank app." };
      if (!EEA.includes(flat.slice(0, 2))) return { off: "Bank codes work for euro accounts in Europe. Paste a payment link instead." };
      if (o.currency !== "EUR") return { off: "Bank codes work for invoices in euros. Change the currency to EUR, or use a payment link." };
      if (!cut(o.name, 9)) return { off: "Add your business name to show the code." };
      return { brand: "Bank transfer", line: flat.replace(/(.{4})(?=.)/g, "$1 "), filled: true,
        text: ["BCD", "002", "1", "SCT", "", cut(o.name, 70), flat, "EUR" + o.amount.toFixed(2), "", "", cut(o.ref, 35)].join("\n").replace(/\n+$/, "") };
    }
    // a payment page
    let u = null;
    const w = /^[a-z][a-z0-9+.-]*:/i.test(v) && !/^[\w-]+(\.[\w-]+)+:\d/.test(v) ? v : "https://" + v;
    try { u = new URL(w); } catch (e) { /* not a link */ }
    if (!u || /\s/.test(v) || !/^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/i.test(u.hostname) || u.username || u.password) return { error: "Paste a payment link such as paypal.me/yourname, an IBAN or a UPI ID." };
    if (u.protocol !== "https:") return { error: "Use a secure link that starts with https://" };
    if (w.length > 300) return { error: "This link is too long for a code. Use the short link from your payment provider." };
    const host = u.hostname.replace(/^www\./, ""), brand = (BRANDS.find((b) => b[0].test(host)) || [0, ""])[1];
    // PayPal.Me takes the amount and the currency at the end of the link
    const me = host === "paypal.me" ? /^\/([\w.-]+)/.exec(u.pathname) : host === "paypal.com" ? /^\/paypalme\/([\w.-]+)/i.exec(u.pathname) : null;
    if (host === "paypal.me" && !me) return { error: "Add your name to the link, like paypal.me/yourname." };
    if (me) {
      const ok = PAYPAL.includes(o.currency);
      const url = "https://paypal.me/" + me[1] + (ok ? "/" + amt(o.amount, o.currency) + o.currency : "");
      return { brand: "PayPal", line: "paypal.me/" + me[1], url, text: url, filled: ok };
    }
    if (u.pathname === "/" && !u.search && !u.hash) return { error: "This link has no payment page in it. Paste the full link from your payment provider." };
    return { brand, line: host + u.pathname.replace(/\/$/, ""), url: u.href, text: u.href, filled: false };
  };

  /* the code for this invoice, or null when it should not have one (quotes, receipts, already paid, nothing owed) */
  IG.payInfo = function (inv, t) {
    const raw = inv.from && inv.from.payTo;
    if (!String(raw || "").trim() || !IG.canPay(inv)) return null;
    const dep = IG.doc(inv.title).deposit && t.deposit > 0 && !t.paid, amount = dep ? t.deposit : t.balance;
    if (!(amount > 0)) return { off: "The code shows once there is an amount to pay." };
    const r = IG.payCode(raw, { amount, currency: inv.currency, name: inv.from.name, ref: inv.number });
    return r && r.text ? Object.assign(r, { amount, deposit: !!dep }) : r;
  };

  /* dark squares of the code as [row, column, length] runs */
  IG.qrRuns = function (text) {
    window.qrcode.stringToBytes = (s) => Array.from(new TextEncoder().encode(s));
    const q = window.qrcode(0, "M"); q.addData(text, "Byte"); q.make();
    const n = q.getModuleCount(), runs = [];
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
      if (!q.isDark(r, c)) continue;
      const s = c; while (c + 1 < n && q.isDark(r, c + 1)) c++;
      runs.push([r, s, c - s + 1]);
    }
    return { n, runs };
  };
  IG.qrSvg = function (text) {
    const q = IG.qrRuns(text);
    return '<svg class="qr" viewBox="0 0 ' + q.n + " " + q.n + '" shape-rendering="crispEdges" role="img" aria-label="Payment QR code"><path fill="#000" d="' + q.runs.map((r) => "M" + r[1] + " " + r[0] + "h" + r[2] + "v1h-" + r[2] + "z").join("") + '"/></svg>';
  };
})();
