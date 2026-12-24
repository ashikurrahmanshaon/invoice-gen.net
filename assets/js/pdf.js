/* invoice-gen.net — builds the invoice PDF with jsPDF + AutoTable */
(function () {
  "use strict";
  const IG = (window.IG = window.IG || {});

  function hexToRgb(hex) {
    const h = (hex || "#16213a").replace("#", "");
    const n = parseInt(h.length === 3 ? h.split("").map((c) => c + c).join("") : h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }

  // Latin-1 only for the built-in PDF font
  // UNI: this PDF uses Noto Sans, which prints accented, Greek and Cyrillic letters and currency signs
  let UNI = false;
  const UNI_OK = /[^\u0000-\u024f\u0259\u02c6-\u02dd\u0300-\u052f\u1e00-\u1eff\u2000-\u206f\u20a0-\u20cf\u2100-\u214f\u2190-\u2199\u2212\u2215\n]/g;
  function clean(s) {
    s = String(s == null ? "" : s).replace(/[‘’]/g, "'").replace(/[“”]/g, '"');
    if (UNI) return s.replace(UNI_OK, "?");
    return s.replace(/[–—]/g, "-").replace(/…/g, "...")
      // eslint-disable-next-line no-control-regex
      .replace(/[^\u0000-ÿ€\n]/g, "?");
  }
  /* does this invoice have letters the standard PDF font can't print? */
  IG.pdfNeedsFont = function (inv) {
    try { return /[^\u0000-ÿ€‘’“”–—…\n]/.test(JSON.stringify(Object.assign({}, inv, { logo: "" }))); } catch (e) { return false; }
  };
  /* letters no PDF font here can print (Bangla, Arabic, Hindi, Chinese, Thai...) */
  IG.pdfUnsupported = function (inv) {
    try { return /[\u0590-\u1dff\u2e80-\ua4ff\uac00-\ud7af]/.test(JSON.stringify(Object.assign({}, inv, { logo: "" }))); } catch (e) { return false; }
  };
  IG.loadPdfFont = function () {
    if (window.IG_PDF_FONT) return Promise.resolve();
    if (IG._fontP) return IG._fontP;
    IG._fontP = new Promise((res, rej) => {
      const s = document.createElement("script"); s.src = "/assets/vendor/noto-sans-pdf.js?v=1"; s.async = true;
      s.onload = res; s.onerror = () => { IG._fontP = null; rej(new Error("font")); }; document.head.appendChild(s);
    });
    return IG._fontP;
  };
  function useUnicodeFont(doc) {
    const f = window.IG_PDF_FONT;
    if (!f) return false;
    doc.addFileToVFS("NotoSans-Regular.ttf", f.r); doc.addFont("NotoSans-Regular.ttf", "NotoSans", "normal");
    doc.addFileToVFS("NotoSans-Bold.ttf", f.b); doc.addFont("NotoSans-Bold.ttf", "NotoSans", "bold");
    const set = doc.setFont.bind(doc);
    doc.setFont = function (name, style, weight) {
      if (!name || /helvetica/i.test(name)) { name = "NotoSans"; style = /bold/i.test(String(style || "")) ? "bold" : "normal"; }
      return set(name, style, weight);
    };
    doc.setFont("helvetica", "normal");
    return true;
  }

  function imageFormat(dataUrl) {
    const m = /^data:image\/(png|jpe?g|webp)/i.exec(dataUrl || "");
    if (!m) return null;
    const f = m[1].toLowerCase();
    return f === "jpg" || f === "jpeg" ? "JPEG" : f.toUpperCase();
  }

  /* The PDF library (about 400 KB) loads only when it is about to be needed */
  IG.loadPdf = function () {
    if (window.jspdf && window.jspdf.jsPDF && window.jspdf.jsPDF.API && window.jspdf.jsPDF.API.autoTable) return Promise.resolve();
    if (IG._pdfP) return IG._pdfP;
    const add = (src) => new Promise((res, rej) => {
      const s = document.createElement("script"); s.src = src; s.async = false;
      s.onload = res; s.onerror = () => rej(new Error("load failed")); document.head.appendChild(s);
    });
    IG._pdfP = add("/assets/vendor/jspdf.umd.min.js?v=2.5.1").then(() => add("/assets/vendor/jspdf.plugin.autotable.min.js?v=3.8.2"))
      .catch((e) => { IG._pdfP = null; throw e; });
    return IG._pdfP;
  };

  // the "scan to pay" code needs its own small library, fetched along with this one
  const core = IG.loadPdf;
  IG.loadPdf = function () { return Promise.all([core(), IG.loadPay().catch(() => {})]); };
  function payFor(inv, t) {
    if (!String((inv.from && inv.from.payTo) || "").trim() || !IG.canPay(inv)) return null;
    if (!IG.payInfo) throw new Error("The payment code did not load. Check your internet connection and try again.");
    const r = IG.payInfo(inv, t);
    return r && r.text ? r : null;
  }
  /* draws the code as sharp squares, black on white, and makes it a link for people reading on a screen */
  function drawQr(doc, r, x, y, size) {
    const q = IG.qrRuns(r.text), m = size / q.n;
    doc.setFillColor(0, 0, 0);
    q.runs.forEach((k) => doc.rect(x + k[1] * m, y + k[0] * m, k[2] * m + 0.01, m + 0.01, "F"));
    if (r.url) doc.link(x, y, size, size, { url: r.url });
  }

  IG.buildPdf = function (inv) {
    if (!window.jspdf || !window.jspdf.jsPDF) throw new Error("The PDF tool did not load. Check your internet connection and reload the page.");
    const { jsPDF } = window.jspdf;
    IG.setRegion(inv.region);
    const doc = new jsPDF({ unit: "mm", format: (IG.REGIONS[inv.region] || {}).paper || "a4", compress: true });
    UNI = IG.pdfNeedsFont(inv) && useUnicodeFont(doc);
    const t = IG.calc(inv);
    const cur = inv.currency;
    const M = (v) => IG.moneyPdf(v, cur), U = (v) => IG.moneyPdf(v, cur, true); // U: price per unit
    const W = doc.internal.pageSize.getWidth();
    const H = doc.internal.pageSize.getHeight();
    const L = 18, R = W - 18;
    const accent = hexToRgb(inv.accent);
    const ink = [22, 33, 58], soft = [86, 97, 118], faint = [138, 147, 165];

    doc.setProperties({ title: clean((inv.title || "Invoice") + " " + inv.number), creator: "invoice-gen.net" });
    if (IG.isTimesheet && IG.isTimesheet(inv)) return buildTimesheet(doc, inv, t, M, accent);

    const T = ["modern", "minimal"].indexOf(inv.template) >= 0 ? inv.template : "classic";
    const RG = IG.R(inv);
    const DK = IG.doc(inv.title);
    const EU = RG.layout === "eu", IN = RG.layout === "in";
    const BOTTOM = EU ? 34 : 18;
    const mix = (c, w) => c.map((v) => Math.round(v + (255 - v) * w));
    const onBand = T === "modern";
    const extraFields = (inv.fields || []).filter((f) => String(f.label || "").trim() && String(f.value || "").trim());
    const metaCount = 3 + (DK.receipt && inv.payMethod ? 1 : 0) + (DK.receipt && inv.payRef ? 1 : 0) + (inv.poNumber ? 1 : 0) + extraFields.length + (RG.supply && inv.supplyDate ? 1 : 0) + (RG.pos && inv.placeOfSupply ? 1 : 0) + (IN && /invoice/i.test(inv.title || "") ? 1 : 0);
    const bandH = Math.max(46, 18 + 17 + metaCount * 5.5 + 4);

    // top of the page, per design
    if (T === "modern") {
      doc.setFillColor(...accent);
      doc.rect(0, 0, W, bandH, "F");
    }

    // logo
    let y = 18;
    const fmt = imageFormat(inv.logo);
    if (fmt) {
      try {
        const boxW = 50, boxH = 24;
        let w = boxW, h = boxH;
        if (inv.logoW && inv.logoH) {
          const r = Math.min(boxW / inv.logoW, boxH / inv.logoH);
          w = inv.logoW * r; h = inv.logoH * r;
        }
        if (onBand) {
          doc.setFillColor(255, 255, 255);
          doc.roundedRect(L - 3, y - 3, w + 6, h + 6, 2, 2, "F");
        }
        doc.addImage(inv.logo, fmt, L, y, w, h, undefined, "FAST");
      } catch (e) { /* skip a logo jsPDF can't read */ }
    } else if (String(inv.from.name || "").trim()) {
      // no logo: the business name takes its place
      doc.setFont("helvetica", "bold"); doc.setFontSize(16); doc.setTextColor(...(onBand ? [255, 255, 255] : ink));
      const nm = doc.splitTextToSize(clean(inv.from.name.trim()), (R - L) * 0.48);
      doc.text(nm.slice(0, 2), L, y + 7);
      // contact details are printed once, under From
    }

    // title + meta (right)
    doc.setFont("helvetica", T === "minimal" ? "normal" : "bold");
    doc.setFontSize(T === "minimal" ? 28 : 26);
    doc.setTextColor(...(onBand ? [255, 255, 255] : T === "minimal" ? ink : accent));
    doc.text(clean(inv.title || "Invoice"), R, y + 8, { align: "right" });
    doc.setFontSize(9.5);
    let my = y + 17;
    if (IN && /invoice/i.test(inv.title || "")) {
      doc.setFont("helvetica", "bold"); doc.setFontSize(7.5); doc.setTextColor(...(onBand ? mix(accent, 0.7) : faint));
      doc.text("ORIGINAL FOR RECIPIENT", R, y + 13.5, { align: "right" });
      doc.setFontSize(9.5); my += 3;
    }
    const meta = [
      [IG.docLabels(inv.title).no, inv.number],
      [DK.issue || "Issue date", IG.prettyDate(inv.issueDate)],
      [IG.docLabels(inv.title).due, IG.prettyDate(inv.dueDate)]
    ];
    if (DK.receipt && inv.payMethod) meta.push(["Paid by", inv.payMethod]);
    if (DK.receipt && inv.payRef) meta.push(["Reference", inv.payRef]);
    if (RG.supply && inv.supplyDate) meta.push([RG.supply, IG.prettyDate(inv.supplyDate)]);
    if (RG.pos && inv.placeOfSupply) meta.push(["Place of supply", inv.placeOfSupply]);
    if (inv.poNumber) meta.push([(DK.ref || "PO / reference").replace(/ ref\.$/, " reference"), inv.poNumber]);
    extraFields.forEach((f) => meta.push([String(f.label).trim(), String(f.value).trim()]));
    meta.forEach(([k, v]) => {
      if (!v) return;
      // long values (a project name, a card reference) push their label left instead of running into it
      doc.setFont("helvetica", "bold");
      const full = clean(v); let val = full, cut = full.length;
      while (doc.getTextWidth(val) > 70 && cut > 4) { cut--; val = full.slice(0, cut).trim() + "..."; }
      const vw = doc.getTextWidth(val);
      doc.setFont("helvetica", "normal"); doc.setTextColor(...(onBand ? mix(accent, 0.7) : soft));
      doc.text(k, R - Math.max(42, vw + 5), my, { align: "right" });
      doc.setFont("helvetica", "bold"); doc.setTextColor(...(onBand ? [255, 255, 255] : ink));
      doc.text(val, R, my, { align: "right" });
      my += 5.5;
    });
    if (T === "minimal") {
      doc.setDrawColor(219, 226, 234); doc.setLineWidth(0.3);
      doc.line(L, Math.max(my, y + 30) + 2, R, Math.max(my, y + 30) + 2);
    }

    // parties
    y = onBand ? Math.max(bandH, my + 4) + 12 : Math.max(my, y + 30) + (T === "minimal" ? 12 : 8);
    const colW = (R - L - 10) / 2;
    function party(label, p, x, taxLabel) {
      let py = y;
      doc.setFont("helvetica", "bold"); doc.setFontSize(8.5); doc.setTextColor(...faint);
      doc.text(label, x, py); py += 5.5;
      doc.setFontSize(11); doc.setTextColor(...ink);
      if (p.name) { doc.text(doc.splitTextToSize(clean(p.name), colW), x, py); py += 5.5; }
      doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...soft);
      [p.address, p.email, p.phone, p.taxId ? (taxLabel || "Tax ID") + ": " + p.taxId : ""].forEach((line) => {
        if (!line) return;
        const parts = doc.splitTextToSize(clean(line), colW);
        doc.text(parts, x, py); py += parts.length * 4.6;
      });
      return py;
    }
    if (EU && inv.from.name) {
      // sender line above the address, as on European business letters
      const sl = clean([inv.from.name].concat(String(inv.from.address || "").split(/\n+/)).filter(Boolean).join(" - "));
      doc.setFont("helvetica", "normal"); doc.setFontSize(6.8); doc.setTextColor(...faint);
      const sw = Math.min(doc.getTextWidth(sl), colW);
      doc.text(doc.splitTextToSize(sl, colW)[0], L + colW + 10, y - 6);
      doc.setDrawColor(...mix(faint, 0.5)); doc.setLineWidth(0.15); doc.line(L + colW + 10, y - 5, L + colW + 10 + sw, y - 5);
    }
    const endA = party("From", inv.from, L, RG.taxId);
    const endB = party(IN ? "Bill to (recipient)" : DK.to || "Bill to", inv.to, L + colW + 10, RG.clientTaxId || RG.taxId);
    y = Math.max(endA, endB) + 8;
    // delivery address (proforma and other shipped orders)
    if (String(inv.shipTo || "").trim()) {
      doc.setFont("helvetica", "bold"); doc.setFontSize(8.5); doc.setTextColor(...faint);
      doc.text("Ship to", L + colW + 10, y - 2);
      doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...soft);
      const sp = doc.splitTextToSize(clean(inv.shipTo), colW);
      doc.text(sp, L + colW + 10, y + 3.5); y += sp.length * 4.6 + 8;
    }

    // items table
    const CODE = RG.code && inv.items.some((it) => String(it.code || "").trim()) ? RG.code : "";
    const body = inv.items
      .filter((it) => String(it.desc).trim() || Number(it.rate) || Number(it.qty) !== 1)
      .map((it, i) => {
        const r = [clean(it.desc || "-"), String(it.qty || 0), U(Number(it.rate) || 0), M(t.lines[inv.items.indexOf(it)] || 0)];
        if (CODE) r.splice(1, 0, clean(it.code || ""));
        return r;
      });
    const head = ["Description", (IG.UNITS[inv.unit] || IG.UNITS.qty).q, (IG.UNITS[inv.unit] || IG.UNITS.qty).r, "Amount"];
    if (CODE) head.splice(1, 0, CODE);
    const nCols = head.length;
    doc.autoTable({
      startY: y,
      margin: { left: L, right: W - R, bottom: BOTTOM },
      head: [head],
      body: body.length ? body : [CODE ? ["-", "", "", "", M(0)] : ["-", "", "", M(0)]],
      theme: "plain",
      styles: { font: "helvetica", fontSize: 9.5, textColor: ink, cellPadding: { top: 3.2, bottom: 3.2, left: 3, right: 3 }, lineColor: [237, 240, 244], lineWidth: { bottom: 0.3 } },
      headStyles: T === "minimal"
        ? { fillColor: false, textColor: ink, fontStyle: "bold", fontSize: 8.5, lineColor: accent, lineWidth: { bottom: 0.7 } }
        : { fillColor: accent, textColor: [255, 255, 255], fontStyle: "bold", fontSize: 8.5, lineWidth: 0 },
      columnStyles: CODE
        ? { 0: { cellWidth: "auto" }, 1: { cellWidth: 24 }, 2: { halign: "right", cellWidth: 16 }, 3: { halign: "right", cellWidth: 30 }, 4: { halign: "right", cellWidth: 32 } }
        : { 0: { cellWidth: "auto" }, 1: { halign: "right", cellWidth: 20 }, 2: { halign: "right", cellWidth: 32 }, 3: { halign: "right", cellWidth: 34 } },
      didParseCell: (d) => { if (d.section === "head" && d.column.index > (CODE ? 1 : 0)) d.cell.styles.halign = "right"; }
    });
    y = doc.lastAutoTable.finalY + 8;

    // totals
    const rows = [["Subtotal", M(t.subtotal)]];
    if (t.discount) rows.push(["Discount" + (inv.discountType === "%" ? " (" + inv.discount + "%)" : ""), "-" + M(t.discount)]);
    IG.taxLines(inv, t).forEach(([k, v]) => rows.push([clean(k), M(v)]));
    if (t.shipping) rows.push(["Shipping", M(t.shipping)]);
    const needed = rows.length * 6 + 30;
    if (y + needed > H - BOTTOM - 2) { doc.addPage(); y = 20; }
    const TX = R - 78;
    const pay = payFor(inv, t), payY = y - 3, PQ = 29;
    if (pay) {
      drawQr(doc, pay, L, payY, PQ);
      const px = L + PQ + 6, pw = TX - 8 - px;
      let py = payY + 7;
      doc.setFont("helvetica", "bold"); doc.setFontSize(10); doc.setTextColor(...ink);
      doc.text("Scan to pay" + (pay.deposit ? " the deposit" : ""), px, py); py += 6;
      doc.setFontSize(13); doc.text(M(pay.amount), px, py); py += 5.5;
      doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(...soft);
      const pl = doc.splitTextToSize(clean((pay.brand === "Bank transfer" ? "IBAN " : pay.brand === "UPI" ? "UPI " : "") + pay.line), pw).slice(0, 3);
      doc.text(pl, px, py);
      if (pay.url) doc.link(px, payY, pw, py - payY + pl.length * 3.6, { url: pay.url });
    }
    const RA = R - 3; // amounts line up with the table's Amount column; the balance box stays inside the margin
    doc.setFontSize(9.5);
    rows.forEach(([k, v]) => {
      doc.setFont("helvetica", "normal"); doc.setTextColor(...soft); doc.text(k, TX, y);
      doc.setTextColor(...ink); doc.text(v, RA, y, { align: "right" });
      y += 6;
    });
    doc.setDrawColor(...(T === "minimal" ? [219, 226, 234] : ink)); doc.setLineWidth(T === "minimal" ? 0.3 : 0.6); doc.line(TX, y - 2, R, y - 2);
    y += 5;
    doc.setFont("helvetica", "bold"); doc.setFontSize(13);
    doc.text("Total", TX, y); doc.text(M(t.total), RA, y, { align: "right" });
    y += 7;
    if (t.paid && DK.paidRow) {
      doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...soft);
      doc.text(DK.paid || "Amount paid", TX, y); doc.setTextColor(...ink); doc.text("-" + M(t.paid), RA, y, { align: "right" });
      y += 6;
    }
    if (T === "modern") {
      doc.setFillColor(...accent);
      doc.roundedRect(TX - 3, y - 4.5, R - TX + 3, 9, 1.5, 1.5, "F");
      doc.setTextColor(255, 255, 255);
    } else if (T === "minimal") {
      doc.setDrawColor(...accent); doc.setLineWidth(0.7);
      doc.line(TX, y - 4.5, R, y - 4.5);
      doc.setTextColor(...accent);
    } else {
      doc.setFillColor(...mix(accent, 0.9));
      doc.roundedRect(TX - 3, y - 4.5, R - TX + 3, 9, 1.5, 1.5, "F");
      doc.setTextColor(...accent);
    }
    doc.setFont("helvetica", "bold"); doc.setFontSize(10.5);
    doc.text(IG.docLabels(inv.title).bal, TX, y + 1.5); doc.text(M(t.balance), RA, y + 1.5, { align: "right" });
    const balanceY = y;
    const balancePage = doc.getCurrentPageInfo().pageNumber;
    y += 10;
    // deposit asked for up front (quotes, estimates, proformas)
    if (t.deposit > 0) {
      doc.setFont("helvetica", "bold"); doc.setFontSize(9.5); doc.setTextColor(...ink);
      const dl = (DK.accept ? "Deposit due on acceptance" : "Deposit to confirm the order") + " (" + t.depositRate + "%)";
      doc.text(dl, TX, y); doc.text(M(t.deposit), RA, y, { align: "right" });
      y += 7;
    }
    if (pay) y = Math.max(y, payY + PQ + 7);
    // regional lines under the totals
    const after = [];
    if (RG.inclNote && t.tax) after.push("Total includes " + (inv.taxLabel || RG.tax) + " of " + M(t.tax));
    if (RG.rateSummary && t.tax) after.push("Taxable amount at " + inv.taxRate + "%: " + M(t.subtotal - t.discount) + "    " + (inv.taxLabel || RG.tax) + " " + inv.taxRate + "%: " + M(t.tax));
    if (RG.words && t.total) after.push("Amount in words: " + IG.amountInWords(t.total, cur));
    doc.setFont("helvetica", "italic"); doc.setFontSize(8.8); doc.setTextColor(...soft);
    after.forEach((line) => {
      const parts = doc.splitTextToSize(clean(line), R - L);
      doc.text(parts, R, y, { align: "right" }); y += parts.length * 4.4 + 1;
    });
    if (DK.note) {
      doc.setFont("helvetica", "italic"); doc.setFontSize(8.8); doc.setTextColor(...soft);
      const dn = doc.splitTextToSize(clean(DK.note), R - L);
      doc.text(dn, L, y + 2); y += dn.length * 4.4 + 3;
    }
    if (inv.taxNote && IG.TAX_NOTES[inv.taxNote]) {
      doc.setFont("helvetica", "bold"); doc.setFontSize(9); doc.setTextColor(...ink);
      doc.text(clean(IG.TAX_NOTES[inv.taxNote]), L, y + 2); y += 7;
    }
    y += 6;

    // notes & terms
    function block(label, text) {
      if (!String(text || "").trim()) return;
      const lines = doc.splitTextToSize(clean(text), R - L);
      if (y + lines.length * 4.6 + 10 > H - BOTTOM) { doc.addPage(); y = 20; }
      doc.setFont("helvetica", "bold"); doc.setFontSize(8.5); doc.setTextColor(...faint);
      doc.text(label, L, y); y += 5;
      doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...soft);
      doc.text(lines, L, y); y += lines.length * 4.6 + 6;
    }
    block("Notes", inv.notes);
    block("Terms", inv.terms);

    if (DK.accept) {
      if (y + 30 > H - BOTTOM) { doc.addPage(); y = 24; }
      doc.setFont("helvetica", "bold"); doc.setFontSize(8.5); doc.setTextColor(...faint);
      doc.text("Accepted by", L, y + 2);
      doc.setDrawColor(...mix(faint, 0.4)); doc.setLineWidth(0.3);
      const half = (R - L - 12) / 2;
      doc.line(L, y + 18, L + half, y + 18); doc.line(L + half + 12, y + 18, R, y + 18);
      doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(...soft);
      doc.text("Name and signature", L, y + 22.5); doc.text("Date", L + half + 12, y + 22.5);
      y += 30;
    }
    if (RG.sign) {
      if (y + 26 > H - BOTTOM) { doc.addPage(); y = 24; }
      const sx = R - 70;
      doc.setFont("helvetica", "bold"); doc.setFontSize(9); doc.setTextColor(...ink);
      doc.text(clean("For " + (inv.from.name || "")), R, y + 2, { align: "right" });
      doc.setDrawColor(...mix(faint, 0.4)); doc.setLineWidth(0.3); doc.line(sx, y + 18, R, y + 18);
      doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(...soft);
      doc.text("Authorised signatory", R, y + 22.5, { align: "right" });
      y += 28;
    }

    // paid stamp, beside the totals
    if (inv.status === "paid") {
      doc.setPage(balancePage);
      doc.setTextColor(14, 124, 90);
      doc.setFont("helvetica", "bold"); doc.setFontSize(34);
      doc.text("PAID", TX - 52, balanceY - 2, { angle: 12 });
      doc.setPage(doc.getNumberOfPages());
    }

    // footer on every page
    const pages = doc.getNumberOfPages();
    const cols = EU ? [
      [inv.from.name].concat(String(inv.from.address || "").split(/\n+/)),
      [inv.from.email, inv.from.phone, inv.from.taxId ? (RG.taxId + ": " + inv.from.taxId) : ""],
      String(inv.from.bank || "").split(/\n+/)
    ].map((c) => c.filter((x) => String(x || "").trim()).slice(0, 4)) : null;
    for (let i = 1; i <= pages; i++) {
      doc.setPage(i);
      if (cols && cols.some((c) => c.length)) {
        const fy = H - 27, cw = (R - L) / 3;
        doc.setDrawColor(219, 226, 234); doc.setLineWidth(0.3); doc.line(L, fy - 4, R, fy - 4);
        doc.setFont("helvetica", "normal"); doc.setFontSize(7.2); doc.setTextColor(...soft);
        cols.forEach((c, ci) => c.forEach((line, li) => doc.text(doc.splitTextToSize(clean(line), cw - 4)[0], L + ci * cw, fy + li * 3.6)));
      }
      doc.setFont("helvetica", "normal"); doc.setFontSize(8); doc.setTextColor(...faint);
      if (pages > 1) doc.text("Page " + i + " of " + pages, R, H - 8, { align: "right" });
    }
    return doc;
  };

  /* Timesheet invoice: header, Bill to | Ship to, a one-line summary, then the
     shift table on the left with the totals and notes beside it */
  function buildTimesheet(doc, inv, t, M, accent) {
    const U = (v) => IG.moneyPdf(v, inv.currency, true);
    const W = doc.internal.pageSize.getWidth();
    const H = doc.internal.pageSize.getHeight();
    const L = 15, R = W - 15;
    const ink = [24, 32, 48], soft = [84, 94, 112], faint = [134, 143, 160], rule = [222, 227, 234];
    const mix = (c, w) => c.map((v) => Math.round(v + (255 - v) * w));
    const head = accent;
    const totalH = IG.totalHours(inv);
    const rate = Number(inv.hourRate) || 0;
    const H2 = (h) => IG.fmtHours(h);

    // left: logo, then the worker or business name and contact lines
    let y = 16;
    let ly = y + 5;
    const fmt = imageFormat(inv.logo);
    if (fmt) {
      try {
        const boxW = 46, boxH = 20;
        let w = boxW, h = boxH;
        if (inv.logoW && inv.logoH) { const r = Math.min(boxW / inv.logoW, boxH / inv.logoH); w = inv.logoW * r; h = inv.logoH * r; }
        doc.addImage(inv.logo, fmt, L, y, w, h, undefined, "FAST");
        ly = y + h + 8;
      } catch (e) { /* skip a logo jsPDF can't read */ }
    }
    const leftW = 92;
    doc.setFont("helvetica", "bold"); doc.setFontSize(17); doc.setTextColor(...ink);
    const nm = doc.splitTextToSize(clean(inv.from.name || ""), leftW);
    doc.text(nm, L, ly); ly += nm.length * 6.6;
    doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...soft);
    const RGt = IG.R(inv);
    [inv.from.address, inv.from.email, inv.from.phone, inv.from.taxId ? (RGt.taxId || "Tax / VAT ID") + ": " + inv.from.taxId : ""].forEach((line) => {
      if (!String(line || "").trim()) return;
      const parts = doc.splitTextToSize(clean(line), leftW);
      doc.text(parts, L, ly); ly += parts.length * 4.5;
    });

    // right: big title, number, dates and the balance box
    doc.setFont("helvetica", "bold"); doc.setFontSize(28); doc.setTextColor(...ink);
    doc.text(clean((inv.title || "Invoice").toUpperCase()), R, y + 9, { align: "right" });
    doc.setFont("helvetica", "normal"); doc.setFontSize(11.5); doc.setTextColor(...faint);
    doc.text(clean("# " + (inv.number || "")), R, y + 16.5, { align: "right" });
    let my = y + 26;
    const meta = [["Date:", IG.prettyDate(inv.issueDate)], [IG.docLabels(inv.title).due + ":", IG.prettyDate(inv.dueDate)]];
    if (inv.poNumber) meta.push(["PO / ref.:", inv.poNumber]);
    (inv.fields || []).forEach((f) => { if (String(f.label || "").trim() && String(f.value || "").trim()) meta.push([String(f.label).trim() + ":", String(f.value).trim()]); });
    doc.setFontSize(9.5);
    meta.forEach(([k, v]) => {
      if (!v) return;
      doc.setFont("helvetica", "normal"); doc.setTextColor(...soft); doc.text(clean(k), R - 40, my, { align: "right" });
      doc.setTextColor(...ink); doc.text(clean(v), R - 2, my, { align: "right" });
      my += 5.6;
    });
    my += 0.6;
    doc.setFillColor(243, 245, 248);
    doc.roundedRect(R - 86, my - 5, 86, 9, 1.2, 1.2, "F");
    doc.setFont("helvetica", "bold"); doc.setFontSize(10.5); doc.setTextColor(...ink);
    doc.text(clean(IG.docLabels(inv.title).bal + ":"), R - 40, my + 0.8, { align: "right" });
    doc.text(M(t.balance), R - 2, my + 0.8, { align: "right" });
    my += 8;

    // Bill to | Ship to, under the name, beside the dates and balance
    y = ly + 7;
    const hasShip = !!String(inv.shipTo || "").trim();
    const leftEnd = R - 92;
    const colW = hasShip ? (leftEnd - L - 10) / 2 : leftEnd - L;
    function party(label, lines, boldFirst, x) {
      let py = y;
      doc.setFont("helvetica", "normal"); doc.setFontSize(9); doc.setTextColor(...faint);
      doc.text(label, x, py); py += 5.2;
      lines.forEach((line, i) => {
        if (!String(line || "").trim()) return;
        const strong = boldFirst ? i === 0 : true;
        doc.setFont("helvetica", strong ? "bold" : "normal"); doc.setFontSize(strong ? 10 : 9); doc.setTextColor(...(strong ? ink : soft));
        const parts = doc.splitTextToSize(clean(line), colW);
        doc.text(parts, x, py); py += parts.length * (strong ? 4.8 : 4.3);
      });
      return py;
    }
    const endA = party("Bill To:", [inv.to.name, inv.to.address, inv.to.email, inv.to.phone, inv.to.taxId ? (RGt.clientTaxId || RGt.taxId) + ": " + inv.to.taxId : ""], true, L);
    let endB = endA;
    if (hasShip) {
      const DX = L + colW + 5;
      endB = party("Ship To:", [inv.shipTo], false, DX + 5);
      doc.setDrawColor(...rule); doc.setLineWidth(0.4);
      doc.line(DX, y - 3.5, DX, Math.max(endA, endB) - 2);
    }
    y = Math.max(endA, endB, my) + 5;

    // summary line
    doc.autoTable({
      startY: y,
      margin: { left: L, right: W - R },
      head: [["Item", "Quantity", "Rate", "Amount"]],
      body: [[clean((inv.service || "").trim() || "Hours worked"), H2(totalH), U(rate), M(t.lines[0] || 0)]],
      theme: "plain",
      styles: { font: "helvetica", fontSize: 9.5, textColor: ink, cellPadding: { top: 3, bottom: 3, left: 3, right: 3 }, lineColor: rule, lineWidth: { bottom: 0.3 } },
      headStyles: { fillColor: head, textColor: [255, 255, 255], fontStyle: "bold", fontSize: 9, lineWidth: 0 },
      columnStyles: { 0: { cellWidth: "auto" }, 1: { halign: "right", cellWidth: 26 }, 2: { halign: "right", cellWidth: 32 }, 3: { halign: "right", cellWidth: 34 } },
      didParseCell: (d) => { if (d.section === "head" && d.column.index > 0) d.cell.styles.halign = "right"; }
    });
    const y0 = doc.lastAutoTable.finalY + 7;
    const page0 = doc.getCurrentPageInfo().pageNumber;

    // shift table (left)
    const TW = 118;
    const tw = inv.region === "us" ? 17 : 13.5;
    const shifts = (inv.shifts || []).filter((s) => IG.shiftHours(s) > 0 || String(s.type || "").trim() || s.start || s.end);
    const body = shifts.map((s) => [IG.formatDate(s.date, inv.region) || "", clean(s.type || ""), IG.fmtTime(s.start), IG.fmtTime(s.end), IG.fmtBreak(s.brk), H2(IG.shiftHours(s))]);
    doc.autoTable({
      startY: y0,
      margin: { left: L, right: W - (L + TW), top: 16, bottom: 18 },
      head: [["Date", "Work type", "Start", "End", "Break", "Hours"]],
      body: body.length ? body : [["", "", "", "", "", "0"]],
      foot: [["", "Total", "", "", "", H2(totalH)]],
      showFoot: "lastPage",
      showHead: "everyPage",
      theme: "plain",
      styles: { font: "helvetica", fontSize: 8, textColor: ink, cellPadding: { top: 1.9, bottom: 1.9, left: 2, right: 2 }, overflow: "linebreak" },
      headStyles: { fillColor: head, textColor: [255, 255, 255], fontStyle: "bold", fontSize: 8 },
      footStyles: { fillColor: mix(head, 0.88), textColor: ink, fontStyle: "bold", fontSize: 8.5 },
      alternateRowStyles: { fillColor: [246, 247, 249] },
      columnStyles: { 0: { cellWidth: inv.region === "us" ? 22 : 20 }, 1: { cellWidth: "auto" }, 2: { cellWidth: tw, halign: "center" }, 3: { cellWidth: tw, halign: "center" }, 4: { cellWidth: 15, halign: "center" }, 5: { cellWidth: 13, halign: "right" } },
      rowPageBreak: "avoid",
      didParseCell: (d) => {
        if (d.section !== "body" && d.column.index >= 2) d.cell.styles.halign = d.column.index === 5 ? "right" : "center";
      }
    });
    const lastPage = doc.getNumberOfPages();

    // totals and notes (right column, beside the table)
    const RX = L + TW + 8;
    const RW = R - RX;
    doc.setPage(page0);
    let pg = page0;
    let ry = y0 + 4;
    const room = (h) => {
      if (ry + h <= H - 16) return;
      pg += 1;
      if (pg > doc.getNumberOfPages()) doc.addPage();
      doc.setPage(pg); ry = 20;
    };
    const line = (k, v, bold, size) => {
      room(6);
      doc.setFont("helvetica", bold ? "bold" : "normal"); doc.setFontSize(size || 9.5);
      doc.setTextColor(...(bold ? ink : soft)); doc.text(clean(k), RX, ry);
      doc.setTextColor(...ink); doc.text(clean(v), R, ry, { align: "right" });
      ry += bold ? 6.6 : 6;
    };
    const divider = () => { doc.setDrawColor(...rule); doc.setLineWidth(0.35); doc.line(RX, ry - 3, R, ry - 3); ry += 2.6; };
    line("Total Hours:", H2(totalH) + " h");
    line("Rate:", U(rate) + " / h");
    line("Subtotal:", M(t.subtotal));
    if (t.discount) line("Discount" + (inv.discountType === "%" ? " (" + inv.discount + "%)" : "") + ":", "-" + M(t.discount));
    if (Number(inv.taxRate) > 0) IG.taxLines(inv, t).forEach(([k, v]) => line(k + ":", M(v)));
    if (t.shipping) line("Shipping:", M(t.shipping));
    divider();
    line("Total:", M(t.total), true, 11);
    if (t.paid) {
      line((DK.paid || "Amount paid") + ":", "-" + M(t.paid));
      room(10);
      doc.setFillColor(...mix(accent, 0.9));
      doc.roundedRect(RX - 2, ry - 5, RW + 2, 8.6, 1.2, 1.2, "F");
      doc.setFont("helvetica", "bold"); doc.setFontSize(10); doc.setTextColor(...accent);
      doc.text(clean(IG.docLabels(inv.title).bal + ":"), RX, ry); doc.text(M(t.balance), R - 1.5, ry, { align: "right" });
      ry += 8;
    }
    divider();
    const pay = payFor(inv, t);
    if (pay) {
      const lines = doc.setFontSize(8.5).splitTextToSize(clean((pay.brand === "Bank transfer" ? "IBAN " : pay.brand === "UPI" ? "UPI " : "") + pay.line), RW).slice(0, 3);
      room(40 + lines.length * 4);
      doc.setFont("helvetica", "bold"); doc.setFontSize(9.5); doc.setTextColor(...ink);
      doc.text("Scan to pay " + M(pay.amount), RX, ry + 1); ry += 4;
      drawQr(doc, pay, RX, ry, 28); ry += 32.5;
      doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(...soft);
      doc.text(lines, RX, ry); ry += lines.length * 4 + 4;
    }
    const block = (label, text) => {
      if (!String(text || "").trim()) return;
      room(10);
      doc.setFont("helvetica", "bold"); doc.setFontSize(9); doc.setTextColor(...ink);
      doc.text(label, RX, ry); ry += 4.8;
      doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(...soft);
      doc.splitTextToSize(clean(text), RW).forEach((ln) => { room(4.2); doc.text(ln, RX, ry); ry += 4.1; });
      ry += 3;
    };
    block("Notes:", inv.notes);
    block("Terms:", inv.terms);

    if (inv.status === "paid") {
      doc.setPage(1);
      doc.setTextColor(14, 124, 90); doc.setFont("helvetica", "bold"); doc.setFontSize(34);
      doc.text("PAID", W / 2 - 4, 36, { angle: 12 });
    }

    const pages = doc.getNumberOfPages();
    for (let i = 1; pages > 1 && i <= pages; i++) {
      doc.setPage(i);
      doc.setFont("helvetica", "normal"); doc.setFontSize(8); doc.setTextColor(...faint);
      doc.text(clean((inv.title || "Invoice") + " " + (inv.number || "")), L, H - 9);
      doc.text("Page " + i + " of " + pages, R, H - 9, { align: "right" });
    }
    doc.setPage(Math.max(lastPage, pg));
    return doc;
  }

  IG.pdfFileName = function (inv) {
    const base = (inv.number || "invoice") + (inv.to && inv.to.name ? "-" + inv.to.name : "");
    return base.replace(/[^\w\-]+/g, "-").replace(/-+/g, "-").replace(/^-|-$/g, "").slice(0, 80) + ".pdf";
  };

  IG.pdfBase64 = function (inv) {
    const uri = IG.buildPdf(inv).output("datauristring");
    return uri.slice(uri.indexOf(",") + 1);
  };
})();

/* Saving the PDF in every browser.
   Desktop and Android: a normal download.
   iPhone/iPad and in-app browsers (Facebook, Instagram, Messenger…): they often ignore
   downloads, so we hand back a link the person taps themselves: Save, Open or Share. */
(function () {
  "use strict";
  const IG = (window.IG = window.IG || {});
  const ua = navigator.userAgent || "";
  IG.isIOS = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  IG.isInApp = /FBAN|FBAV|FB_IAB|Instagram|Messenger|Line\/|MicroMessenger|Snapchat|TikTok|; wv\)/i.test(ua);
  let lastUrl = null;

  IG.pdfBlob = function (inv) {
    const blob = IG.buildPdf(inv).output("blob");
    if (lastUrl) setTimeout(((u) => () => URL.revokeObjectURL(u))(lastUrl), 60000);
    lastUrl = URL.createObjectURL(blob);
    return { blob, url: lastUrl, name: IG.pdfFileName(inv) };
  };

  IG.canShareFile = function (blob, name) {
    try {
      if (!navigator.canShare || typeof File === "undefined") return false;
      return navigator.canShare({ files: [new File([blob], name, { type: "application/pdf" })] });
    } catch (e) { return false; }
  };

  /* returns {direct:true} when the browser downloaded it, otherwise the file for the "ready" sheet */
  IG.savePdf = function (inv) {
    const f = IG.pdfBlob(inv);
    if (IG.isIOS || IG.isInApp) return Object.assign({ direct: false }, f);
    if (window.navigator.msSaveOrOpenBlob) { window.navigator.msSaveOrOpenBlob(f.blob, f.name); return Object.assign({ direct: true }, f); }
    const a = document.createElement("a");
    a.href = f.url;
    a.download = f.name;
    a.rel = "noopener";
    a.style.display = "none";
    document.body.appendChild(a);
    a.click();
    setTimeout(() => a.remove(), 0);
    return Object.assign({ direct: true }, f);
  };

  /* open the PDF in a new tab (must be called straight from a click) */
  IG.openPdf = function (inv) {
    const f = IG.pdfBlob(inv);
    const w = IG.isInApp ? null : window.open(f.url, "_blank");
    return Object.assign({ opened: !!w }, f);
  };

  IG.sharePdf = function (blob, name, title) {
    const file = new File([blob], name, { type: "application/pdf" });
    return navigator.share({ files: [file], title: title || name });
  };
})();
