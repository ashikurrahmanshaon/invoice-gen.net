/* invoice-gen.net: one line in plain words becomes a filled-in invoice.
   "Logo design 300 and hosting 5 x 20 for Acme Ltd, VAT 20%, due in 14 days"
   Runs in the browser only; nothing is sent anywhere. */
(function () {
  "use strict";
  const IG = (window.IG = window.IG || {});
  const N = "(\\d+(?:\\.\\d+)?k?)";
  const UNIT = "(?:hours?|hrs?|h|days?|weeks?|months?|nights?|visits?|sessions?|lessons?|pcs?|pieces?|units?|items?)";
  const MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];
  const SIGN = { "£": "GBP", "€": "EUR", "₹": "INR", "৳": "BDT", "¥": "JPY", "₦": "NGN", "₱": "PHP", "₺": "TRY", "₩": "KRW" };
  const WORD = { euros: "EUR", euro: "EUR", pounds: "GBP", quid: "GBP", taka: "BDT", dirhams: "AED", riyals: "SAR", rupees: "INR", yen: "JPY" };
  const DOLLAR = /^(USD|CAD|AUD|NZD|SGD|HKD|MXN)$/;
  const num = (s) => { const k = /k$/i.test(s); return Math.round(parseFloat(s) * (k ? 1000 : 1) * 100) / 100; };
  const tidy = (s) => String(s).replace(/\s+/g, " ").replace(/^[\s,;:.\-–]+|[\s,;:\-–]+$/g, "").replace(/([^.]{4,})\.$/, "$1").trim();
  const cap = (s) => (s ? s.charAt(0).toUpperCase() + s.slice(1) : s);
  const iso = (d) => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");

  /* opt: { today: Date, currency: "USD", codes: ["USD", ...] } */
  IG.readLine = function (text, opt) {
    opt = opt || {};
    const today = opt.today || new Date(), out = { items: [], to: {} };
    let s = " " + String(text || "").replace(/[\r\n]+/g, ", ").replace(/(\d),(?=\d{3}(?!\d))/g, "$1").replace(/[“”"]/g, "").replace(/\s+/g, " ") + " ";
    const take = (re, fn) => { const m = s.match(re); if (!m) return null; const r = fn(m); if (r === false) return null; s = s.slice(0, m.index) + " , " + s.slice(m.index + m[0].length); return m; };
    const plus = (n) => { const d = new Date(today.getFullYear(), today.getMonth(), today.getDate() + n); return iso(d); };

    // the client's email
    take(/\(?\b([\w.+-]+@[\w-]+\.[\w.-]*\w)\)?/, (m) => { out.to.email = m[1]; });
    // currency
    const sign = s.match(/[£€₹৳¥₦₱₺₩]/);
    if (sign) out.currency = SIGN[sign[0]];
    else if (/\$/.test(s)) { if (!DOLLAR.test(opt.currency || "")) out.currency = "USD"; }
    const code = s.match(/\b[A-Z]{3}\b/g);
    (code || []).some((c) => { if (!(opt.codes || []).includes(c)) return false; if (!new RegExp("(\\d\\s?" + c + "|" + c + "\\s?\\d|\\bin " + c + ")\\b").test(s) && !new RegExp(c + "\\s?\\d").test(s)) return false; out.currency = c; s = s.replace(new RegExp("\\b(in )?" + c + "(?=\\s?\\d|\\b)", "g"), " "); return true; });
    s = s.replace(/\b(euros?|pounds|quid|taka|dirhams|riyals|rupees|yen)\b/gi, (w) => { if (!(/rupees/i.test(w) && /^(PKR|LKR|NPR)$/.test(opt.currency || ""))) out.currency = WORD[w.toLowerCase()]; return " "; });
    s = s.replace(/\b(dollars?|bucks)\b/gi, () => { if (!DOLLAR.test(opt.currency || "")) out.currency = "USD"; return " "; }).replace(/[$£€₹৳¥₦₱₺₩]\s?/g, "");

    // when it is due
    take(/[,\s](?:payment |is |payable )?(?:due|net|payable|pay)\s*(?:in|within|after)?\s*(\d{1,3})\s*(days?|weeks?|months?)?(?=[\s,.;])/i, (m) => {
      if (!m[2] && !/net|in|within|after/i.test(m[0])) return false;
      out.dueDate = plus(+m[1] * (/^w/i.test(m[2] || "") ? 7 : /^m/i.test(m[2] || "") ? 30 : 1));
    }) ||
    take(/[,\s](?:payment |is )?(?:due|payable)\s+(?:on receipt|today|now|immediately)/i, () => { out.dueDate = plus(0); }) ||
    take(/[,\s](?:payment |is )?(?:due|payable)\s+tomorrow/i, () => { out.dueDate = plus(1); }) ||
    take(/[,\s](?:payment |is )?(?:due|payable)\s*(?:on|by)?\s*(\d{4}-\d{2}-\d{2})/i, (m) => { out.dueDate = m[1]; }) ||
    take(/[,\s](?:payment |is )?(?:due|payable)\s*(?:on|by)?\s*(?:the )?(?:(\d{1,2})(?:st|nd|rd|th)?\s+(?:of )?([a-z]{3,9})|([a-z]{3,9})\s+(\d{1,2})(?:st|nd|rd|th)?)(?:\s+(\d{4}))?(?=[\s,.;])/i, (m) => {
      const mo = MONTHS.indexOf((m[2] || m[3]).slice(0, 3).toLowerCase()), da = +(m[1] || m[4]);
      if (mo < 0 || da < 1 || da > 31) return false;
      const d = new Date(m[5] ? +m[5] : today.getFullYear(), mo, da);
      if (!m[5] && iso(d) < iso(today)) d.setFullYear(d.getFullYear() + 1);
      out.dueDate = iso(d);
    });

    // tax, discount, shipping, paid
    const tax = (label, rate) => { out.taxRate = num(rate); if (!/^tax$/i.test(label)) out.taxLabel = /sales/i.test(label) ? "Sales tax" : label.toUpperCase(); };
    take(new RegExp("(?:\\b(?:plus|with|and|add|including)\\s+)?\\b(vat|gst|hst|sales tax|tax)\\s*(?:of|at|:|@)?\\s*" + N + "\\s*(?:%|percent)", "i"), (m) => tax(m[1], m[2])) ||
    take(new RegExp("(?:\\b(?:plus|with|and|add|including)\\s+|\\+\\s*)?" + N + "\\s*(?:%|percent)\\s*(vat|gst|hst|sales tax|tax)\\b", "i"), (m) => tax(m[2], m[1]));
    take(new RegExp("(?:\\b(?:minus|less|with|and|give|a)\\s+)*" + N + "\\s*(?:%|percent)\\s*(?:off|discount)\\b", "i"), (m) => { out.discount = num(m[1]); out.discountType = "%"; }) ||
    take(new RegExp("\\b(?:discount|less|minus)\\s*(?:of|:)?\\s*" + N + "\\s*(%|percent)?", "i"), (m) => { out.discount = num(m[1]); out.discountType = m[2] ? "%" : "flat"; }) ||
    take(new RegExp("\\b" + N + "\\s+(?:off|discount)\\b", "i"), (m) => { out.discount = num(m[1]); out.discountType = "flat"; });
    take(new RegExp("(?:\\b(?:plus|and)\\s+)?\\b(?:shipping|delivery|postage)\\s*(?:of|:|is|at)?\\s*" + N, "i"), (m) => { out.shipping = num(m[1]); });
    take(new RegExp("\\b(?:already |has |have )*(?:paid|deposit(?: of)?)\\s*(?:of|:)?\\s*" + N + "(?:\\s*(?:paid|already|deposit))*", "i"), (m) => { out.paid = num(m[1]); }) ||
    take(new RegExp("\\b" + N + "\\s+(?:already )?(?:paid|deposit)(?: already| paid)?\\b", "i"), (m) => { out.paid = num(m[1]); });
    take(/\b(?:invoice |quote |receipt )?(?:number|no\.?)\s*:?\s*([A-Z]{0,5}-?\d[\w-]*)/i, (m) => { out.number = m[1]; });

    // which document, and "bill Acme Ltd for ..."
    s = s.replace(/^\s*(?:please\s+)?(?:make|create|write|send|new)\s+(?:me\s+)?(?:an?\s+|the\s+)?/i, " ");
    const dm = s.match(/^\s*(?:an?\s+)?(quote|quotation|estimate|receipt|proforma(?: invoice)?|credit note|purchase order|invoice|bill|charge)\b\s*:?/i);
    if (dm) {
      const w = dm[1].toLowerCase(), k = /^quot/.test(w) ? "quote" : w === "estimate" ? "estimate" : w === "receipt" ? "receipt" : /^proforma/.test(w) ? "proforma" : w === "credit note" ? "credit" : w === "purchase order" ? "po" : "";
      if (k) out.doc = k;
      s = " " + s.slice(dm.index + dm[0].length).trim() + " ";
      const c = s.match(/^ (?:(?:for|to)\s+)?([^\d,:]+?)(?:\s+(?:for|:)\s+|\s*[:,]\s*|\s+(?=\d))/i);
      if (c && c[1].trim() && (/[A-Z]/.test(c[1].charAt(0)) || / for /i.test(c[0]) || /^ to /i.test(s)) && /\d/.test(s.slice(c[0].length))) { out.to.name = tidy(c[1]); s = " " + s.slice(c[0].length); }
    }

    // lines
    const parts = [];
    s.split(/[,;]|\s\+\s/).forEach((seg) => {
      let cur = "";
      seg.split(/\s+(?:and|plus|&)\s+/i).forEach((x) => { // "design and build 500" is one line, "design 300 and hosting 20" is two
        if (cur && /\d/.test(cur) && /\d/.test(x)) { parts.push(cur); cur = x; } else cur = cur ? cur + " and " + x : x;
      });
      parts.push(cur);
    });
    parts.map(tidy).filter(Boolean).forEach((p) => {
      let m;
      p = p.replace(/^(?:and|plus|also|then|with)\s+/i, "");
      if (!/\d/.test(p)) {
        if ((m = p.match(/^(?:for|to|client|customer|bill to)\s*:?\s+(.+)$/i))) { if (!out.to.name) out.to.name = tidy(m[1]); }
        else if ((m = p.match(/^(?:from|i am|i'm|my (?:business|company) is)\s+(.+)$/i))) out.from = tidy(m[1]);
        else if (!out.to.name && /^[A-Z]/.test(p) && p.split(" ").length <= 6) out.to.name = p;
        return;
      }
      if ((m = p.match(/^(.*\d.*?)\s+from\s+([^\d]+)$/i))) { out.from = tidy(m[2]); p = m[1]; }
      const bare = (x) => x.replace(new RegExp(N + "|\\b" + UNIT + "\\b|\\b(?:x|at|of|per|each|an?|the)\\b|[@×*/.]", "gi"), "").trim();
      if ((m = p.match(/^(.*\d.*?)\s+(to|for)\s+([^\d]+)$/i)) && (m[2].toLowerCase() === "to" || bare(m[1]) || (new RegExp(UNIT, "i").test(m[1]) && /^[A-Z]/.test(m[3])))) { if (!out.to.name) out.to.name = tidy(m[3]); p = m[1]; }
      else if ((m = p.match(new RegExp("^" + N + "\\s+for\\s+([^\\d]+?)(?:\\s+(?:to|for)\\s+([^\\d]+))?$", "i")))) { if (m[3] && !out.to.name) out.to.name = tidy(m[3]); out.items.push({ desc: cap(tidy(m[2])), qty: 1, rate: num(m[1]) }); return; }
      p = p.replace(/^(?:for|to)\s+/i, "");
      const at = []; const re = new RegExp("(^|[^\\w.])" + N + "(?![\\w.]*[A-Za-z]{2,}\\d)(?=$|[^\\d.])", "gi"); let q;
      while ((q = re.exec(p))) { at.push({ i: q.index + q[1].length, t: q[2] }); re.lastIndex = q.index + q[0].length; }
      if (!at.length) return;
      const isQty = (a) => a.i === 0 || new RegExp("^\\s*(?:" + UNIT + "\\b|[x×*@]|at\\b)", "i").test(p.slice(a.i + a.t.length));
      const last = at[at.length - 1], each1 = /(?:\bat|@|×|\bx)\s*$/i.test(p.slice(0, last.i));
      const qt = at.length > 1 ? at.slice(0, -1).find(isQty) || (each1 ? at[at.length - 2] : null) : null;
      let qty = qt ? num(qt.t) : 1, rate = num(last.t), unit = "";
      if (at.length === 1 && new RegExp("^\\s*" + UNIT + "\\b", "i").test(p.slice(last.i + last.t.length))) { qty = rate; rate = 0; }
      const before = p.slice(0, last.i);
      if (qt && qty > 1 && /\b(?:for|total)\s*$/i.test(before)) { const each = rate / qty; if (Math.abs(each * 100 - Math.round(each * 100)) < 1e-6) rate = each; else qty = 1; }
      let d = p.slice(0, last.i) + " " + p.slice(last.i + last.t.length).replace(new RegExp("^\\s*(?:/|per\\b|an?\\b|each\\b|every\\b)\\s*(?:" + UNIT + "|piece|person)?\\b", "i"), " ");
      if (qt) d = d.slice(0, qt.i) + " " + d.slice(qt.i + qt.t.length);
      const um = d.match(/\b(hours?|hrs?|h|days?)\b/i); if (um && (qt || !rate)) unit = /^d/i.test(um[1]) ? "days" : "hours";
      if (unit) d = d.replace(/\b(hours?|hrs?|h|days?)\b/i, " ");
      d = tidy(d.replace(/[@×*]/g, " ").replace(/(^|\s)x(?=\s|$)/gi, " ").replace(/\s\/\s*|\/$/g, " ").replace(/\s+(?:at|for|of|total|costs?|is|=)\s*(?=$|\s{1,}$)/i, " ").replace(/^\s*(?:of|x|at)\s+/i, "")).replace(/\s+(?:at|for|of|each)$/i, "").replace(/^(?:of|at)\s+/i, "");
      if (/^(?:of|at|for)?$/i.test(d)) d = unit ? "Work" : "";
      out.items.push({ desc: cap(d) + (unit ? " (" + unit + ")" : ""), qty, rate });
    });
    if (out.to.name) out.to.name = tidy(out.to.name.replace(/^(?:for|to|the client)\s+/i, "")).replace(/\s+(?:and|with|plus)$/i, "");
    out.ok = out.items.length > 0 || !!out.to.name;
    return out;
  };
})();
