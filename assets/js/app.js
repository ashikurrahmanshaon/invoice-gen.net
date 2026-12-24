/* invoice-gen.net — invoice generator: type straight onto the invoice, options in the side panel */
(function () {
  "use strict";
  const IG = window.IG;
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const reduce = () => window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  let inv = null;
  let user = null;
  let clients = [];
  let saveTimer = null;
  let cloudSaving = false;

  const INSERTS = {
    bank: "Bank transfer\nBank: \nAccount name: \nAccount number / IBAN: \nSWIFT / BIC: \nPlease use the invoice number as the reference.",
    online: "Online payment\nPayPal: \nWise: ",
    link: "Pay online\nPayment link: "
  };

  function getPath(obj, path) { return path.split(".").reduce((o, k) => (o == null ? o : o[k]), obj); }
  function setPath(obj, path, value) {
    const keys = path.split("."), last = keys.pop();
    keys.reduce((o, k) => (o[k] = o[k] || {}), obj)[last] = value;
  }
  const esc = (s) => IG.esc(s);
  const M = (v) => IG.money(v, inv.currency);

  function autosize(el) { el.style.height = "auto"; el.style.height = el.scrollHeight + 2 + "px"; }

  /* ---------- state -> page ---------- */
  function fillFields() {
    $$("[data-f]").forEach((el) => {
      const v = getPath(inv, el.dataset.f);
      el.value = v == null ? "" : v;
    });
    IG.setRegion(inv.region);
    $("#region").value = inv.region;
    regionHint();
    $("#currency").value = inv.currency;
    $("#status").value = inv.status || "draft";
    renderFields();
    regionApply();
    docDefaults();
    docApply();
    syncDueIn();
    $$("[data-disc]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.disc === (inv.discountType === "%" ? "%" : "flat"))));
    setAccent(inv.accent, false);
    applyTemplate(inv.template, false);
    showLogo();
    renderItems();
    unitLabels();
    setMode(inv.mode, false);
    renderShifts();
    partyMore(true);
    $$("#sheet textarea").forEach(autosize);
  }

  /* ---------- timesheet mode ---------- */
  const ICO_COPY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>';
  const ICO_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  const isTs = () => IG.isTimesheet(inv);
  function setMode(m, save) {
    m = m === "timesheet" ? "timesheet" : "standard";
    const was = inv.mode;
    inv.mode = m;
    if (!Array.isArray(inv.shifts) || !inv.shifts.length) inv.shifts = [IG.blankShift(inv.issueDate)];
    $("#create").classList.toggle("is-ts", m === "timesheet");
    $("#sheet").classList.toggle("has-code", !!IG.R(inv).code && m !== "timesheet");
    $$("#modeSwitch [data-mode]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.mode === m)));
    if (save && was !== m) {
      const sec = $(m === "timesheet" ? ".sh-time" : ".sh-items");
      if (sec && !reduce()) { sec.classList.remove("mode-in"); void sec.offsetWidth; sec.classList.add("mode-in"); }
      if (m === "timesheet") renderShifts();
      update(); changed();
    }
  }
  function hoursValue(sh) {
    if (sh.manual) return sh.hours == null ? "" : String(sh.hours);
    const h = IG.autoHours(sh);
    return h == null ? (sh.hours ? String(sh.hours) : "") : String(h);
  }
  function renderShifts() {
    const box = $("#tsRows"); if (!box) return;
    inv.shifts = Array.isArray(inv.shifts) && inv.shifts.length ? inv.shifts : [IG.blankShift(inv.issueDate)];
    const brk = IG.BREAKS.map((b) => '<option value="' + b + '">' + (b ? b + " min" : "None") + "</option>").join("");
    box.innerHTML = inv.shifts.map((sh, i) => {
      const n = i + 1;
      return '<div class="ts-row" data-row="' + i + '">' +
        '<label class="tr-date"><span class="ir-l">Date</span><input class="fi" type="date" data-s="' + i + '" data-sk="date" aria-label="Date, shift ' + n + '"></label>' +
        '<label class="tr-type"><span class="ir-l">Work type</span><input class="fi" list="workTypes" data-s="' + i + '" data-sk="type" placeholder="Kitchen" autocomplete="off" aria-label="Work type, shift ' + n + '"></label>' +
        '<label class="tr-start"><span class="ir-l">Start</span><input class="fi" type="time" data-s="' + i + '" data-sk="start" aria-label="Start time, shift ' + n + '"></label>' +
        '<label class="tr-end"><span class="ir-l">End</span><input class="fi" type="time" data-s="' + i + '" data-sk="end" aria-label="End time, shift ' + n + '"></label>' +
        '<label class="tr-brk"><span class="ir-l">Break</span><select class="fi" data-s="' + i + '" data-sk="brk" aria-label="Break, shift ' + n + '">' + brk + "</select></label>" +
        '<label class="tr-hrs"><span class="ir-l">Hours</span><input class="fi" inputmode="decimal" data-s="' + i + '" data-sk="hours" placeholder="0" aria-label="Hours, shift ' + n + '"></label>' +
        '<span class="tr-act"><button type="button" class="ir-x" data-sdup="' + i + '" aria-label="Copy shift ' + n + ' to the next day" title="Copy to next day">' + ICO_COPY + '</button>' +
        '<button type="button" class="ir-x" data-sx="' + i + '" aria-label="Remove shift ' + n + '" title="Remove shift">' + ICO_X + "</button></span></div>";
    }).join("");
    inv.shifts.forEach((sh, i) => {
      const q = (k) => $('[data-s="' + i + '"][data-sk="' + k + '"]', box);
      q("date").value = sh.date || ""; q("type").value = sh.type || ""; q("start").value = sh.start || ""; q("end").value = sh.end || "";
      q("brk").value = String(IG.BREAKS.indexOf(+sh.brk) >= 0 ? +sh.brk : 0);
      q("hours").value = hoursValue(sh);
      q("hours").classList.toggle("is-manual", !!sh.manual);
      ["date", "start", "end"].forEach((k) => q(k).classList.toggle("has-v", !!sh[k]));
    });
    update();
  }
  function nextShift(from) {
    const c = Object.assign({}, from, { id: IG.uid() });
    if (from.date) c.date = IG.addDays(from.date, 1);
    return c;
  }
  function shiftsDone() { return Number(inv.hourRate) > 0 && IG.totalHours(inv) > 0; }

  /* ---------- document type rules: quote, estimate, receipt, proforma ---------- */
  let lastKind = null;
  function docApply() {
    const kind = IG.docKind(inv.title), D = IG.DOCS[kind];
    $("#create").dataset.kind = kind;
    // the document picker follows the title; Timesheet (an invoice billed by shifts) is one of the choices
    const pick = $("#docType"); if (pick) pick.value = isTs() ? "timesheet" : kind;
    $$(".doc-pay").forEach((e) => (e.hidden = !D.receipt));
    $("#acceptBox").hidden = !D.accept;
    const dn = $("#tDocNote"); dn.hidden = !D.note; dn.textContent = D.note || "";
    $("#dueInLabel").textContent = D.validity ? "Valid for" : "Payment due";
    $$("#dueIn option").forEach((o) => {
      if (o.value === "") o.textContent = "Custom date";
      else if (o.value === "0") o.textContent = D.validity ? "Today only" : "On receipt";
      else o.textContent = (D.validity ? "" : "In ") + o.value + " days";
    });
    $("#dueInWrap").hidden = !!D.receipt;
    $("#statusWrap").hidden = !!D.receipt;
    // each type's own words: who it is for, the reference, the paid row, the delivery address
    const txt = (sel, t) => { const e = $(sel); if (e && e.textContent !== t) e.textContent = t; };
    txt("#toWord", isTs() && kind === "invoice" ? "Bill to" : D.to || "Bill to");
    txt('label[for="f-po"]', D.ref || "PO / ref.");
    txt("#paidLabel", D.paid || "Amount paid");
    const sl = $("#shipLabel");
    if (sl) sl.innerHTML = D.ship ? "Ship to <small>delivery address, if different</small>" : "Work address <small>shown as Ship to</small>";
    const sta = $('[data-f="shipTo"]'); if (sta) sta.placeholder = D.ship ? "Company, street, city, postcode, country" : "Where the work was done (optional)";
    $("#depRow").hidden = !D.deposit;
    if (D.receipt) { inv.status = "paid"; $("#status").value = "paid"; }
    if (!D.paidRow && Number(inv.paid)) { inv.paid = "0"; const pf = $('[data-f="paid"]'); if (pf) pf.value = "0"; }
  }
  /* one tap on the row above the page changes the document type; typing your own title still works */
  function setDoc(which) {
    const ts = which === "timesheet", kind = ts ? "invoice" : which;
    if (!IG.DOC_NAME[kind] || (ts === isTs() && IG.docKind(inv.title) === kind)) return;
    const go = () => {
      if (IG.docKind(inv.title) !== kind) {
        inv.title = kind === "invoice" ? (IG.R(inv).title || "Invoice") : IG.DOC_NAME[kind];
        const ti = $('[data-f="title"]'); if (ti) ti.value = inv.title;
        docDefaults();
      }
      if (ts !== isTs()) setMode(ts ? "timesheet" : "standard", true);
      docApply(); update(); changed();
      // phones: a long title ("Proforma Invoice") gets the number on a line of its own, so neither is cut short
      const ms = $("#metaSum"); if (ms) ms.classList.toggle("ms-long", String(inv.title || "").length >= 11);
    };
    go();
    if (ts) IG.toast("Timesheet: add each shift and the hours are worked out for you.", "ok");
  }
  /* switching type: swap in that type's standard terms and dates, keep anything the person wrote */
  function docDefaults() {
    const kind = IG.docKind(inv.title), D = IG.DOCS[kind];
    if (kind === lastKind) return;
    const was = lastKind ? IG.DOCS[lastKind] : null;
    lastKind = kind;
    if (IG.isDefaultTerms(inv.terms) && inv.terms !== D.terms) { inv.terms = D.terms; const t = $('[data-f="terms"]'); if (t) { t.value = D.terms; autosize(t); } }
    const days = inv.issueDate && inv.dueDate ? Math.round((new Date(inv.dueDate + "T00:00:00") - new Date(inv.issueDate + "T00:00:00")) / 864e5) : null;
    const defDays = was ? was.dueDays : IG.DOCS.invoice.dueDays;
    if (inv.issueDate && (days == null || days === defDays || D.receipt)) {
      inv.dueDate = IG.addDays(inv.issueDate, D.dueDays);
      const d = $('[data-f="dueDate"]'); if (d) d.value = inv.dueDate;
      syncDueIn();
    }
    if (D.receipt) inv.paidManual = false;
    // proforma: offer the shipping fields buyers and customs expect; drop them again, unfilled, on other types
    inv.fields = Array.isArray(inv.fields) ? inv.fields : [];
    const presets = [].concat(...Object.values(IG.DOCS).map((d) => d.fields || []));
    const before = inv.fields.length;
    inv.fields = inv.fields.filter((f) => !(presets.indexOf(f.label) >= 0 && !String(f.value || "").trim() && (D.fields || []).indexOf(f.label) < 0));
    (D.fields || []).forEach((l) => { if (!inv.fields.some((f) => f.label === l) && inv.fields.length < 6) inv.fields.push({ label: l, value: "" }); });
    if (inv.fields.length !== before || (D.fields || []).length) renderFields();
    if (!inv.id && IG.isAutoNumber(inv.number) && inv.number.indexOf(IG.docPrefix(inv.title) + "-") !== 0) {
      inv.number = IG.nextNumber(inv.title);
      const n = $("#f-number"); if (n) n.value = inv.number;
    }
  }

  /* ---------- region rules: labels, extra boxes, checklist ---------- */
  function setLabel(input, text) {
    if (!input) return;
    const l = input.closest(".pf") && input.closest(".pf").querySelector(".pf-l");
    if (l && !l.querySelector("em")) l.textContent = text;
    input.setAttribute("aria-label", text);
  }
  function regionApply() {
    const R = IG.R(inv), sheet = $("#sheet");
    sheet.dataset.region = inv.region;
    const ft = $('[data-f="from.taxId"]');
    if (ft) { setLabel(ft, R.taxId || "Tax / VAT ID"); ft.placeholder = R.taxIdPh || "Optional"; }
    const ct = $(".reg-ctax");
    if (ct) { ct.hidden = !R.clientTaxId; if (R.clientTaxId) setLabel($('[data-f="to.taxId"]'), R.clientTaxId); }
    const bk = $(".reg-bank"); if (bk) bk.hidden = !R.bank;
    $$(".reg-supply").forEach((e) => (e.hidden = !R.supply));
    const ls = $('label[for="f-supply"]'); if (ls && R.supply) ls.textContent = R.supply;
    $$(".reg-pos").forEach((e) => (e.hidden = !R.pos));
    sheet.classList.toggle("has-code", !!R.code && !isTs());
    const hc = $("#hCode"); if (hc) hc.textContent = R.code || "";
    $$(".ir-code .ir-l").forEach((e) => (e.textContent = R.code || ""));
    $("#gstWrap").hidden = !R.split;
    $$("#gstSeg [data-gst]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.gst === (inv.gstSplit === "inter" ? "inter" : "intra"))));
    const tn = $("#taxNote"), allowed = R.notes || [];
    $("#taxNoteWrap").hidden = !allowed.length;
    $$("#taxNote option").forEach((o) => (o.hidden = !!o.value && allowed.indexOf(o.value) < 0));
    if (inv.taxNote && allowed.indexOf(inv.taxNote) < 0) inv.taxNote = "";
    tn.value = inv.taxNote || "";
    rateHint();
    renderCheck();
  }
  function rateHint() {
    const R = IG.R(inv), box = $("#regRate"); if (!box) return;
    const same = R.rate != null && Number(inv.taxRate) === R.rate;
    box.innerHTML = '<p>' + esc(R.rateHint || "") + '</p>' +
      (R.rate != null && !same ? '<button type="button" class="chip" id="useRate">Use ' + R.rate + "% " + esc(R.tax) + "</button>" : "");
  }
  function checkItems() {
    const R = IG.R(inv);
    const has = (v) => !!String(v || "").trim();
    const all = {
      title: ['The words "Tax Invoice" at the top', () => /tax invoice/i.test(inv.title || "")],
      number: ["Invoice number", () => has(inv.number)],
      date: ["Issue date", () => has(inv.issueDate)],
      supply: [(R.supply || "Date of supply") + ", if different", () => has(inv.supplyDate)],
      from: ["Your name and address", () => has(inv.from.name) && has(inv.from.address)],
      taxId: ["Your " + (R.taxId || "tax ID"), () => has(inv.from.taxId)],
      to: ["Client name and address", () => has(inv.to.name) && has(inv.to.address)],
      pos: ["Place of supply (state)", () => has(inv.placeOfSupply)],
      items: ["Each item with quantity and price", () => itemsDone()],
      rate: [(inv.taxLabel || R.tax) + " rate and amount", () => Number(inv.taxRate) > 0 || !!inv.taxNote],
      due: ["Due date or payment terms", () => has(inv.dueDate)]
    };
    return (R.check || []).map((k) => [all[k][0], all[k][1]()]);
  }
  function renderCheck() {
    const list = $("#regCheckList"); if (!list) return;
    const items = checkItems(), done = items.filter((x) => x[1]).length;
    $("#regCheckTitle").textContent = IG.R(inv).name + " checklist";
    $("#regCheckCount").textContent = done + "/" + items.length;
    $("#regCheckCount").classList.toggle("all", done === items.length);
    list.innerHTML = items.map(([t, ok]) => '<li class="' + (ok ? "ok" : "") + '"><i aria-hidden="true"></i>' + esc(t) + "</li>").join("");
  }

  /* ---------- region, units, extra fields ---------- */
  function regionHint() {
    const h = $("#regionHint"); if (!h) return;
    const R = IG.REGIONS[inv.region] || IG.REGIONS.us;
    h.textContent = IG.money(1234.5, inv.currency) + ", " + IG.formatDate(IG.isoDate(new Date()), inv.region) + ", " + (R.paper === "letter" ? "US Letter" : "A4") + " paper";
  }
  function unitLabels() {
    const U = IG.UNITS[inv.unit] || IG.UNITS.qty;
    $$("#unitSeg [data-unit]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.unit === (inv.unit || "qty"))));
    const hq = $("#hQty"), hr = $("#hRate");
    if (hq) hq.textContent = U.q; if (hr) hr.textContent = U.r;
    $$(".ir-qty .ir-l").forEach((e) => (e.textContent = U.q));
    $$(".ir-rate .ir-l").forEach((e) => (e.textContent = U.r));
  }
  function renderFields() {
    const box = $("#metaExtra"); if (!box) return;
    box.removeAttribute("data-rows"); // the room kept for these lines until now
    inv.fields = Array.isArray(inv.fields) ? inv.fields : [];
    box.innerHTML = inv.fields.map((f, i) =>
      '<input class="fi mf-l" data-fi="' + i + '" data-fk="label" placeholder="Field name" aria-label="Field name ' + (i + 1) + '">' +
      '<span class="mf-v"><input class="fi" data-fi="' + i + '" data-fk="value" placeholder="Value" aria-label="Field value ' + (i + 1) + '">' +
      '<button type="button" class="mf-x" data-fx="' + i + '" aria-label="Remove field ' + (i + 1) + '" title="Remove field"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button></span>').join("");
    inv.fields.forEach((f, i) => {
      $('[data-fi="' + i + '"][data-fk="label"]', box).value = f.label || "";
      $('[data-fi="' + i + '"][data-fk="value"]', box).value = f.value || "";
    });
  }

  function syncDueIn() {
    const days = inv.issueDate && inv.dueDate ? Math.round((new Date(inv.dueDate + "T00:00:00") - new Date(inv.issueDate + "T00:00:00")) / 864e5) : null;
    $("#dueIn").value = [0, 7, 14, 15, 30].indexOf(days) >= 0 ? String(days) : "";
  }

  function renderItems() {
    const box = $("#itemRows");
    box.innerHTML = "";
    inv.items.forEach((it, i) => {
      const row = document.createElement("div");
      row.className = "item-row";
      row.innerHTML =
        '<label class="ir-desc"><span class="ir-l">Item ' + (i + 1) + '</span><textarea class="fi" rows="1" data-i="' + i + '" data-k="desc" enterkeyhint="next" placeholder="Description of item or service"></textarea></label>' +
        '<label class="ir-code"><span class="ir-l">' + esc(IG.R(inv).code || "Code") + '</span><input class="fi" data-i="' + i + '" data-k="code" placeholder="' + esc(IG.R(inv).code || "") + '" aria-label="Code, item ' + (i + 1) + '"></label>' +
        '<label class="ir-qty"><span class="ir-l">Qty</span><input class="fi" inputmode="decimal" enterkeyhint="next" data-i="' + i + '" data-k="qty" aria-label="Quantity, item ' + (i + 1) + '"></label>' +
        '<label class="ir-rate"><span class="ir-l">Rate</span><input class="fi" inputmode="decimal" enterkeyhint="next" data-i="' + i + '" data-k="rate" placeholder="0.00" aria-label="Rate, item ' + (i + 1) + '"></label>' +
        '<span class="ir-amt"><span class="ir-l">Amount</span><b data-amount="' + i + '"></b></span>' +
        '<button type="button" class="ir-x" data-remove="' + i + '" aria-label="Remove item ' + (i + 1) + '" title="Remove line"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>';
      box.appendChild(row);
      $('[data-k="desc"]', row).value = it.desc || "";
      $('[data-k="qty"]', row).value = it.qty;
      $('[data-k="code"]', row).value = it.code || "";
      $('[data-k="rate"]', row).value = it.rate ? it.rate : "";
      autosize($('[data-k="desc"]', row));
    });
    unitLabels();
    update();
  }

  const docWord = () => (inv.title || "Invoice").trim().toLowerCase();
  function docLabels() {
    const L = IG.docLabels(inv.title), set = (sel, txt) => { const e = $(sel); if (e && e.textContent !== txt) e.textContent = txt; };
    set('label[for="f-number"]', L.no); set('label[for="f-due"]', L.due); set(".t-due > span", L.bal);
  }
  /* phones: the number and dates are one line that opens, and the less used boxes of each party wait behind one button */
  function metaSum() {
    const t = $("#msTitle"); if (!t) return;
    const set = (el, txt) => { if (el && el.textContent !== txt) el.textContent = txt; };
    set(t, String(inv.title || "").trim() || "Invoice");
    set($("#msNo"), String(inv.number || "").trim());
    const due = $("#f-due"), word = String(IG.docLabels(inv.title).due || "Due").replace(/\.$/, "");
    const d1 = inv.issueDate ? IG.prettyDate(inv.issueDate) : "";
    const d2 = inv.dueDate && due && !due.hidden ? (/^due/i.test(word) ? "Due" : word) + " " + IG.prettyDate(inv.dueDate) : "";
    set($("#msDate"), d1 || (d2 ? "" : "Add the number and dates"));
    set($("#msDue"), d2);
  }
  let metaTouched = false;
  /* receipts and documents with their own extra lines open by themselves: those boxes are the point of the document */
  function metaAuto() {
    if (metaTouched) return;
    const pay = $("#f-pay");
    if ((pay && !pay.hidden) || (inv.fields && inv.fields.length)) metaFold(true);
  }
  function metaFold(open) {
    const top = $("#shTop"), b = $("#metaSum"); if (!top || !b) return;
    if (top.classList.contains("is-folded") === !open) return;
    top.classList.toggle("is-folded", !open);
    b.setAttribute("aria-expanded", String(!!open));
    $("#msEdit").textContent = open ? "Done" : "Edit";
  }
  function partyMore(exact) {
    $$(".party").forEach((p) => {
      const box = $(".pf-more", p), b = $(".more-btn", p); if (!box || !b) return;
      const has = $$(".fi", box).some((f) => String(f.value).trim());
      if (exact) p.classList.toggle("is-more", has); else if (has) p.classList.add("is-more");
      b.setAttribute("aria-expanded", String(p.classList.contains("is-more")));
    });
  }
  /* a box that is tucked away is brought out before it is pointed at */
  function reveal(el) {
    if (!el) return;
    stpOpenFor(el);
    if (el.closest("#shTitle")) { metaTouched = true; metaFold(true); }
    const p = el.closest(".pf-more"); if (p) { p.parentElement.classList.add("is-more"); partyMore(false); }
  }
  function progress() {
    const steps = { from: !!inv.from.name.trim(), to: !!inv.to.name.trim(), items: itemsDone() };
    const n = Object.values(steps).filter(Boolean).length;
    $$(".spp-list li").forEach((li) => li.classList.toggle("done", !!steps[li.dataset.step]));
    const bar = $("#progBar"), txt = $("#progText"), box = $(".sp-progress");
    if (bar) bar.style.width = (n / 3) * 100 + "%";
    if (txt) txt.textContent = n === 3 ? "Ready to download" : n + " of 3 done";
    if (box) box.classList.toggle("ready", n === 3);
    const mb = $(".mobile-bar"); if (mb) mb.style.setProperty("--prog", n / 3);
    $$("[data-section]").forEach((el) => el.classList.toggle("sec-done", !!steps[el.dataset.section]));
    const ih = $("#itemsHint"); if (ih) ih.hidden = steps.items;
    // phones: one clear "next step" above the action bar
    const ns = $("#nextStep");
    if (ns) {
      const order = ["from", "to", "items"], next = order.find((k) => !steps[k]);
      const text = { from: "Add your business name", to: "Add who it's for", items: isTs() ? "Add your shifts and rate per hour" : "Add an item and its price" };
      ns.hidden = !next;
      if (next) { ns.dataset.step = next; $("#nsNum").textContent = order.indexOf(next) + 1; $("#nsText").textContent = text[next]; }
    }
  }
  function focusStep(step) {
    let el = step === "from" ? $('[data-f="from.name"]') : step === "to" ? $('[data-f="to.name"]') : null;
    if (step === "items" && isTs()) {
      el = !(Number(inv.hourRate) > 0) ? $("#f-hourRate") : $('[data-s="' + Math.max(0, inv.shifts.findIndex((x) => !IG.shiftHours(x))) + '"][data-sk="start"]');
    } else if (step === "items") {
      const i = Math.max(0, inv.items.findIndex((it) => !String(it.desc).trim() || !(Number(it.rate) > 0)));
      el = !String(inv.items[i].desc).trim() ? $('[data-i="' + i + '"][data-k="desc"]') : $('[data-i="' + i + '"][data-k="rate"]');
    }
    if (!el) return;
    if (document.documentElement.classList.contains("sheet-open")) closeOptions();
    stpOpenFor(el);
    el.scrollIntoView({ behavior: reduce() ? "auto" : "smooth", block: "center" });
    if (el.closest(".sec")) el.focus({ preventScroll: true }); else setTimeout(() => el.focus({ preventScroll: true }), 250);
  }
  function update() {
    docLabels();
    progress();
    metaSum();
    metaAuto();
    partyMore(false);
    let t = IG.calc(inv);
    if (IG.doc(inv.title).receipt && !inv.paidManual && Number(inv.paid) !== t.total) {
      inv.paid = String(t.total);
      const pf = $('[data-f="paid"]'); if (pf && document.activeElement !== pf) pf.value = inv.paid;
      t = IG.calc(inv);
    }
    if (isTs()) {
      const th = $("#tsHours"); if (th) th.textContent = IG.fmtHours(IG.totalHours(inv)) + " h";
      const tr = $("#tsRate"); if (tr) tr.textContent = M(+inv.hourRate || 0) + " / h";
      const ta = $("#tsAmount"); if (ta) ta.textContent = M(t.lines[0] || 0);
    }
    t.lines.forEach((amt, i) => { const c = $('[data-amount="' + i + '"]'); if (c) c.textContent = M(amt); });
    $("#tSub").textContent = M(t.subtotal);
    $("#tDisc").textContent = t.discount ? "-" + M(t.discount) : M(0);
    $("#tTax").textContent = M(t.tax);
    $("#tShip").textContent = M(t.shipping);
    $("#tTotal").textContent = M(t.total);
    $("#tPaid").textContent = t.paid ? "-" + M(t.paid) : M(0);
    const td = $("#tDep"); if (td) td.textContent = M(t.deposit || 0);
    const bal = $("#tBal"), nb = M(t.balance);
    if (bal.textContent && bal.textContent !== nb && !reduce()) { const r = bal.parentElement; r.classList.remove("bump"); void r.offsetWidth; r.classList.add("bump"); }
    bal.textContent = nb;
    const st = $("#stamp"); if (st) st.hidden = inv.status !== "paid";
    const R = IG.R(inv);
    const sp = $("#tSplit");
    if (sp) {
      const lines = R.split ? IG.taxLines(inv, t) : [];
      sp.hidden = !lines.length;
      sp.innerHTML = lines.map(([k, v]) => '<span>' + esc(k) + "</span><b>" + M(v) + "</b>").join("");
    }
    const tw = $("#tWords"); if (tw) { tw.hidden = !R.words || !t.total; tw.textContent = R.words ? "Amount in words: " + IG.amountInWords(t.total, inv.currency) : ""; }
    const ti = $("#tIncl"); if (ti) { ti.hidden = !R.inclNote || !t.tax; ti.textContent = R.inclNote ? "Total includes " + (inv.taxLabel || R.tax) + " of " + M(t.tax) : ""; }
    const tn = $("#tNote"); if (tn) { tn.hidden = !inv.taxNote; tn.textContent = inv.taxNote ? IG.TAX_NOTES[inv.taxNote] : ""; }
    renderCheck();
    stpDraw(t);
    return t;
  }

  /* ---------- design ---------- */
  function setAccent(color, save) {
    inv.accent = color;
    if (save) inv.accentPicked = true;
    if (STP()) $$(".paper").forEach((x) => x.style.setProperty("--accent", color)); else $("#sheet").style.setProperty("--accent", color);
    $$("button.swatch").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.color === color)));
    // a colour that is not one of the six is the person's own: the picker shows it
    const pick = $("#accentPick");
    if (pick) {
      const own = !IG.ACCENTS.some((a) => a[0] === color);
      pick.parentElement.classList.toggle("is-on", own);
      pick.parentElement.style.setProperty("--c", color);
      if (own && !save && /^#[0-9a-f]{6}$/i.test(color)) pick.value = color;
    }
    if (save) changed();
  }
  function setTemplate(t, save) {
    if (IG.TEMPLATES.indexOf(t) < 0) t = "classic";
    if (save && !reduce() && document.startViewTransition && inv.template !== t) {
      document.startViewTransition(() => applyTemplate(t, save));
      return;
    }
    applyTemplate(t, save);
  }
  function applyTemplate(t, save) {
    if (IG.TEMPLATES.indexOf(t) < 0) t = "classic";
    inv.template = t;
    if (save) inv.tplPicked = true;
    const show = STP() ? $$(".paper") : [$("#sheet")];
    show.forEach((x) => IG.TEMPLATES.forEach((k) => x.classList.toggle((STP() ? "p-" : "t-") + k, k === t)));
    $$(".tpl-btn").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.template === t)));
    if (save) changed();
  }

  /* ---------- logo ---------- */
  function showLogo() {
    const img = $("#logoImg"), has = !!inv.logo;
    if (has) { img.src = inv.logo; img.hidden = false; } else { img.hidden = true; img.removeAttribute("src"); }
    $("#logoDrop").hidden = !has; $("#logoDrop").classList.toggle("has-logo", has);
    $("#logoRemove").hidden = !has;
    $("#addLogo").hidden = has;
    brandName();
  }
  /* no logo: the business name stands in its place, as on most real invoices */
  function brandName() {
    const n = $("#brandName"); if (!n) return;
    const name = String(inv.from.name || "").trim();
    n.textContent = name || "Your business";
    n.parentElement.classList.toggle("is-empty", !name);
  }
  function readLogo(file) {
    if (!file) return;
    if (!/^image\/(png|jpe?g|webp)$/i.test(file.type)) return IG.toast("Use a PNG or JPG image for the logo.", "err");
    if (file.size > 3 * 1024 * 1024) return IG.toast("That logo is over 3 MB. Use a smaller image.", "err");
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => {
        const scale = Math.min(1, 900 / Math.max(img.width, img.height)); // sharp in print, still light
        const c = document.createElement("canvas");
        c.width = Math.round(img.width * scale); c.height = Math.round(img.height * scale);
        c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
        inv.logo = c.toDataURL("image/png"); inv.logoW = c.width; inv.logoH = c.height;
        showLogo(); update(); changed();
        IG.toast("Logo added.", "ok");
      };
      img.onerror = () => IG.toast("That image could not be read. Try another file.", "err");
      img.src = reader.result;
    };
    reader.readAsDataURL(file);
  }

  /* ---------- checks ---------- */
  function itemsDone() { return isTs() ? shiftsDone() : inv.items.some((it) => String(it.desc).trim() && Number(it.rate) > 0); }
  function flag(el, msg) {
    if (!el) return;
    reveal(el);
    el.scrollIntoView({ behavior: "auto", block: "center" });
    el.classList.remove("shake"); void el.offsetWidth; el.classList.add("shake", "invalid");
    if (el.closest(".sec")) el.focus({ preventScroll: true }); else setTimeout(() => el.focus({ preventScroll: true }), 300);
    const m = el.closest(".sec") && $(".stp-msg", el.closest(".sec"));
    if (m) { m.textContent = msg; m.hidden = false; } else IG.toast(msg, "err");
  }
  function checkReady() {
    if (!inv.from.name.trim()) { flag($('[data-f="from.name"]'), "Add your business name."); return false; }
    if (!inv.to.name.trim()) { flag($('[data-f="to.name"]'), "Add who this is for."); return false; }
    if (isTs() && !(Number(inv.hourRate) > 0)) { flag($("#f-hourRate"), "Add your rate per hour."); return false; }
    if (isTs() && !(IG.totalHours(inv) > 0)) { flag($('[data-s="0"][data-sk="start"]'), "Add at least one shift with a start and end time."); return false; }
    if (!itemsDone()) {
      const first = inv.items.findIndex((it) => !String(it.desc).trim() || !(Number(it.rate) > 0));
      const i = first < 0 ? 0 : first;
      const el = !String(inv.items[i].desc).trim() ? $('[data-i="' + i + '"][data-k="desc"]') : $('[data-i="' + i + '"][data-k="rate"]');
      flag(el, "Add at least one item with a rate.");
      return false;
    }
    const pr = IG.payInfo && IG.payInfo(inv, IG.calc(inv));
    if (pr && pr.error) { flag($('[data-f="from.payTo"]'), pr.error + " Or clear the box to leave the code out."); return false; }
    if (!String(inv.number).trim()) { { const w = IG.docLabels(inv.title).no.replace(/\.$/, "").toLowerCase().replace(" no", " number"); flag($("#f-number"), "Add " + (/^[aeiou]/.test(w) ? "an " : "a ") + w + "."); } return false; }
    return true;
  }

  /* ---------- saving ---------- */
  let autoTimer = null;
  let exFrom = null, exTo = null;
  let noStore = false; // account storage not set up yet: stop retrying the autosave
  function changed() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => IG.draft.set(inv), 300);
    wsHead();
    // logged in: save to the account automatically once the basics are filled in
    if (user && !(inv.from.name.trim() && inv.to.name.trim()) && !inv.id) wsSave("need");
    if (inv.isExample && (inv.from.name !== exFrom || inv.to.name !== exTo)) delete inv.isExample;
    if (user && inv.from.name.trim() && inv.to.name.trim() && !inv.isExample && !noStore) {
      clearTimeout(autoTimer);
      setStatus("saving");
      const run = async () => { if (cloudSaving) { autoTimer = setTimeout(run, 800); return; } const ok = await saveCloud(true); setStatus(ok ? "saved" : "error"); };
      autoTimer = setTimeout(run, 1200);
    }
  }
  /* ---------- realistic examples, one per document type ---------- */
  function exampleFor(kind) {
    const today = inv.issueDate || IG.isoDate(new Date());
    const day = (n) => IG.addDays(today, n);
    const it = (desc, qty, rate) => ({ id: IG.uid(), desc, qty: String(qty), rate: String(rate), code: "" });
    const base = { notes: "", poNumber: "", payMethod: "", payRef: "", shipTo: "", deposit: "", discount: 0, shipping: 0, paid: 0, paidManual: false, fields: [] };
    if (isTs()) {
      const sh = (d, type, start, end, brk) => Object.assign(IG.blankShift(day(d)), { type, start, end, brk });
      return Object.assign(base, {
        from: { name: "Maria Lopez", email: "maria.lopez@example.com", address: "14 Harbour Street\nBristol BS1 4RN", phone: "", taxId: "" },
        to: { name: "The Copper Kettle Restaurant", email: "accounts@copperkettle.example", address: "2 Market Square\nBristol BS1 1JA", phone: "", taxId: "" },
        shipTo: "The Copper Kettle, 2 Market Square, Bristol", service: "Line cook", hourRate: "18.50",
        shifts: [sh(-6, "Breakfast", "06:30", "14:30", 30), sh(-5, "Lunch", "10:00", "18:00", 30), sh(-4, "Dinner", "15:00", "23:00", 30), sh(-2, "Dinner", "16:00", "00:30", 30), sh(-1, "Brunch", "08:00", "15:00", 30)],
        notes: "Thank you! Hours as signed off on the kitchen rota."
      });
    }
    const ex = {
      invoice: { from: ["Northline Studio", "hello@northline.example", "48 Clerkenwell Road\nLondon EC1M 5PS"], to: ["Acme Trading Ltd", "accounts@acme.example", "200 Market Street\nManchester M1 1PN"],
        items: [it("Website design, 5 pages", 1, 2400), it("Copywriting (hours)", 6, 75), it("Domain and hosting setup", 1, 150)], poNumber: "PO-7781", notes: "Thank you for your business!" },
      quote: { from: ["Oakline Kitchens", "quotes@oakline.example", "Unit 4, Riverside Park\nLeeds LS10 1DJ"], to: ["Sarah and Tom Bennett", "sarah.bennett@example.com", "17 Elm Grove\nLeeds LS6 2AH"],
        items: [it("Remove old cabinets and worktop", 1, 650), it("Supply and fit kitchen cabinets", 12, 185), it("Quartz worktop, 4.2 m, cut and fitted", 1, 1450), it("Electrics: 6 sockets and under-cabinet lights", 1, 780)],
        poNumber: "Kitchen renovation, 17 Elm Grove", deposit: "30", notes: "Work can start within 2 weeks of acceptance and takes about 5 working days." },
      estimate: { from: ["Rapid Flow Plumbing", "office@rapidflow.example", "9 Station Road\nAustin, TX 78701"], to: ["Daniel Reyes", "dan.reyes@example.com", "402 Cedar Lane\nAustin, TX 78704"],
        items: [it("Labour, 2 plumbers (hours)", 16, 55), it("Copper pipe and fittings", 1, 320), it("Thermostatic shower valve", 1, 210), it("Remove and dispose of old fixtures", 1, 90)],
        poNumber: "Main bathroom refit", deposit: "25", notes: "Price may change if hidden damage is found behind the walls. We will call you first." },
      receipt: { from: ["Bright Smile Dental Clinic", "front.desk@brightsmile.example", "21 King Street\nToronto, ON M5H 1A1"], to: ["Priya Sharma", "priya.sharma@example.com", ""],
        items: [it("Dental check-up and cleaning", 1, 180), it("Two X-rays", 2, 35)], poNumber: "INV-0042", payMethod: "Card", payRef: "VISA **** 4821, auth 58210", notes: "Next check-up due in 6 months." },
      proforma: { from: ["Sunrise Textiles Ltd", "export@sunrisetextiles.example", "House 12, Road 7, Uttara\nDhaka 1230, Bangladesh"], to: ["Green Thread GmbH", "einkauf@greenthread.example", "Lagerstraße 12\n20457 Hamburg, Germany"],
        items: [it("Organic cotton T-shirt, size M", 300, 4.8), it("Organic cotton T-shirt, size L", 200, 4.8), it("Screen printing, 2 colours", 500, 0.9)],
        shipping: 380, poNumber: "GT-PO-2291", deposit: "30", shipTo: "Green Thread GmbH, Warehouse 3, Lagerstraße 12, 20457 Hamburg, Germany",
        fields: [{ label: "Incoterms", value: "FOB Chattogram" }, { label: "Country of origin", value: "Bangladesh" }, { label: "Shipping date", value: IG.prettyDate(day(21)) }] },
      credit: { from: ["Northline Studio", "hello@northline.example", "48 Clerkenwell Road\nLondon EC1M 5PS"], to: ["Acme Trading Ltd", "accounts@acme.example", "200 Market Street\nManchester M1 1PN"],
        items: [it("Refund: copywriting hours not used", 2, 75), it("Discount agreed on website design", 1, 120)], poNumber: "INV-0042", notes: "Credit for invoice INV-0042, as agreed by email." },
      po: { from: ["Bean There Cafe", "orders@beanthere.example", "5 High Street\nBrighton BN1 1AA"], to: ["Coastal Coffee Roasters", "sales@coastalcoffee.example", "Unit 9, Dockside\nShoreham BN43 5EG"],
        items: [it("House espresso blend, 1 kg bag", 20, 18.5), it("Decaf beans, 1 kg bag", 5, 21), it("Takeaway cups, 12 oz, box of 1000", 2, 64)],
        poNumber: "Quote Q-3318", shipTo: "Bean There Cafe, 5 High Street, Brighton BN1 1AA",
        fields: [{ label: "Payment terms", value: "Net 30" }, { label: "Delivery method", value: "Courier, ground" }] },
      commercial: { from: ["Sunrise Textiles Ltd", "export@sunrisetextiles.example", "House 12, Road 7, Uttara\nDhaka 1230, Bangladesh"], to: ["Green Thread GmbH", "einkauf@greenthread.example", "Lagerstraße 12\n20457 Hamburg, Germany"],
        items: [it("Organic cotton T-shirt, size M", 300, 4.8), it("Organic cotton T-shirt, size L", 200, 4.8)],
        shipping: 380, poNumber: "GT-PO-2291", shipTo: "Green Thread GmbH, Warehouse 3, Lagerstraße 12, 20457 Hamburg, Germany",
        fields: [{ label: "Incoterms", value: "FOB Chattogram" }, { label: "Country of origin", value: "Bangladesh" }, { label: "HS code", value: "6109.10" }, { label: "Shipping date", value: IG.prettyDate(day(14)) }] }
    }[kind];
    const party = (a) => ({ name: a[0], email: a[1], address: a[2], phone: "", taxId: "" });
    return Object.assign(base, ex, { from: party(ex.from), to: party(ex.to) });
  }
  function fillExample() {
    const hasWork = inv.to.name.trim() || inv.items.some((x) => String(x.desc).trim());
    if (hasWork && !inv.isExample && !window.confirm("Replace what you have typed with an example? You can press New afterwards to start blank.")) return;
    const kind = IG.docKind(inv.title);
    const keep = { title: inv.title, mode: inv.mode, region: inv.region, currency: inv.currency, template: inv.template, accent: inv.accent, accentPicked: inv.accentPicked, tplPicked: inv.tplPicked, taxLabel: inv.taxLabel, taxRate: inv.taxRate, terms: inv.terms, unit: inv.unit, logo: inv.logo, logoW: inv.logoW, logoH: inv.logoH, number: inv.number, issueDate: inv.issueDate, dueDate: inv.dueDate, id: inv.id };
    inv = Object.assign(IG.blankInvoice(), keep, exampleFor(kind), { isExample: true });
    exFrom = inv.from.name; exTo = inv.to.name;
    quickReset();
    if (kind === "receipt") inv.status = "paid";
    if (document.documentElement.classList.contains("sheet-open")) closeOptions();
    fillFields();
    changed();
    const sh = STP() ? null : $("#sheet"); if (sh) sh.scrollIntoView({ behavior: reduce() ? "auto" : "smooth", block: "start" });
    IG.toast("Example filled in. Change anything you like, or choose Start a new one.", "ok");
  }

  /* ---------- one line in plain words fills the form (assets/js/quick.js, loaded when it is first used) ---------- */
  let quickJs = null, quickSet = null; // quickSet: what the last line changed, so the next line starts clean
  const QUICK_KEYS = ["title", "number", "currency", "taxRate", "taxLabel", "taxNote", "discount", "discountType", "shipping", "paid", "paidManual", "dueDate", "to"];
  const quickLoad = () => quickJs || (quickJs = new Promise((ok, no) => {
    const me = document.querySelector('script[src*="/js/app.js"]'), s = document.createElement("script");
    s.src = me.getAttribute("src").replace("app.js", "quick.js"); s.onload = ok;
    s.onerror = () => { quickJs = null; s.remove(); no(); };
    document.head.appendChild(s);
  }));
  function quickMsg(text, undo, bad, set) {
    const m = $("#quickMsg"); m.textContent = text; m.classList.toggle("is-bad", !!bad);
    if (undo) {
      const b = document.createElement("button"); b.type = "button"; b.className = "link-btn"; b.textContent = "Undo";
      b.addEventListener("click", () => { inv = undo; quickSet = set || null; lastKind = IG.docKind(inv.title); fillFields(); changed(); quickMsg("Undone. Your invoice is back as it was."); $("#quickIn").focus({ preventScroll: true }); });
      m.append(" ", b);
    }
  }
  const quickReset = () => { quickSet = null; const q = $("#quickIn"); if (q && q.value) { q.value = ""; quickMsg(""); } };
  function quickFill(text) {
    const r = IG.readLine(text, { currency: inv.currency, codes: IG.CURRENCIES.map((c) => c[0]) });
    if (!r.ok) { quickMsg("Write the work, the price and who it is for. For example: Logo design 300 for Acme Ltd", null, true); return; }
    const old = JSON.parse(JSON.stringify(inv)), oldSet = quickSet, said = [];
    if (quickSet) QUICK_KEYS.forEach((k) => { const c = quickSet[k]; if (c && JSON.stringify(inv[k]) === c.now) inv[k] = c.was === undefined ? undefined : JSON.parse(c.was); });
    if (inv.isExample) { // the example's people and lines go, the look stays
      const b = IG.blankInvoice();
      ["from", "to", "items", "fields", "notes", "poNumber", "shipTo", "deposit", "shipping", "payMethod", "payRef", "discount", "paid"].forEach((k) => { inv[k] = b[k]; });
      delete inv.isExample;
    }
    const was = {}; QUICK_KEYS.forEach((k) => { was[k] = JSON.stringify(inv[k]); });
    if (r.doc && IG.docKind(inv.title) !== r.doc) inv.title = IG.DOC_NAME[r.doc];
    if (r.number) inv.number = r.number;
    if (r.currency && r.currency !== inv.currency) { inv.currency = r.currency; said.push(r.currency); }
    if (r.from) inv.from.name = r.from;
    if (r.to.name) { if (inv.to.name && inv.to.name !== r.to.name) inv.to = { name: "", email: "", address: "", phone: "", taxId: "" }; inv.to.name = r.to.name; }
    if (r.to.email) inv.to.email = r.to.email;
    if (r.items.length) {
      // lines typed by hand stay; lines from an earlier try are replaced
      const own = inv.items.filter((it) => !it.quick && (String(it.desc).trim() || Number(it.rate) > 0));
      inv.items = own.concat(r.items.map((it) => ({ id: IG.uid(), desc: it.desc, qty: it.qty, rate: it.rate, quick: true })));
    }
    if (r.taxRate != null) { inv.taxRate = String(r.taxRate); inv.taxNote = ""; if (r.taxLabel) inv.taxLabel = r.taxLabel; }
    if (r.discount != null) { inv.discount = String(r.discount); inv.discountType = r.discountType; }
    if (r.shipping != null) inv.shipping = String(r.shipping);
    if (r.paid != null) { inv.paid = String(r.paid); inv.paidManual = true; }
    fillFields();
    if (r.dueDate) { inv.dueDate = r.dueDate < inv.issueDate ? inv.issueDate : r.dueDate; const d = $('[data-f="dueDate"]'); if (d) d.value = inv.dueDate; syncDueIn(); }
    quickSet = {}; QUICK_KEYS.forEach((k) => { const now = JSON.stringify(inv[k]); if (now !== was[k]) quickSet[k] = { was: was[k], now }; });
    update(); changed();
    const n = r.items.length, free = inv.items.find((it) => it.quick && !(Number(it.rate) > 0));
    if (n) said.unshift(n === 1 ? "1 line" : n + " lines");
    if (r.to.name) said.push(r.to.name); else if (r.to.email) said.push(r.to.email);
    if (r.taxRate != null) said.push((inv.taxLabel || "Tax") + " " + r.taxRate + "%");
    if (r.discount != null) said.push("discount " + (r.discountType === "%" ? r.discount + "%" : IG.money(r.discount, inv.currency)));
    if (r.shipping != null) said.push("shipping " + IG.money(r.shipping, inv.currency));
    if (r.paid != null) said.push("paid " + IG.money(r.paid, inv.currency));
    if (r.dueDate) said.push("due " + IG.prettyDate(inv.dueDate));
    const next = free ? "items" : !inv.from.name.trim() ? "from" : !inv.to.name.trim() ? "to" : "";
    const ask = { items: " Now add the price.", from: " Now add your business name below.", to: " Now add your client below.", "": " It is ready to download." }[next];
    quickMsg("Filled in: " + said.join(", ") + "." + ask, old, false, oldSet);
    if (matchMedia("(pointer: coarse)").matches) $("#quickIn").blur(); // put the keyboard away so the result shows
    IG.track("quick_fill", { lines: n });
  }
  function quickBind() {
    const f = $("#quick"); if (!f) return;
    const q = $("#quickIn"), go = () => {
      if (!q.value.trim()) { q.focus(); return quickMsg("Write the work, the price and who it is for. For example: Logo design 300 for Acme Ltd", null, true); }
      quickLoad().then(() => quickFill(q.value), () => quickMsg("That did not load. Check your connection and press Fill in again.", null, true));
    };
    q.addEventListener("focus", () => { quickLoad().catch(() => {}); }, { once: true });
    f.addEventListener("submit", (e) => { e.preventDefault(); go(); });
    $("#quickTry").addEventListener("click", (e) => { q.value = e.target.textContent.replace(/^Try: /, "").replace(/^w/, "W"); go(); });
  }

  /* ---------- logged-in app (/app/): title, save status, menu ---------- */
  const WS = () => !!document.querySelector(".ws");
  function wsHead() {
    if (!WS() || !inv) return;
    const word = (inv.title || "Invoice").trim() || "Invoice";
    const title = inv.id ? word + " " + (inv.number || "") : "New " + word.toLowerCase();
    $("#wsTitle").textContent = title.trim();
    $("#wsCrumb").textContent = inv.id ? (inv.number || word) : "New";
    document.title = title.trim() + " | invoice-gen.net";
  }
  function wsSave(state) {
    const pill = $("#wsSave"); if (!pill) return;
    const small = window.innerWidth < 600;
    const text = { idle: "Not saved yet", need: small ? "Not saved yet" : "Add your name and client to save", saving: "Saving…", saved: small ? "Saved" : "All changes saved", error: small ? "Not saved" : "Not saved to your account" };
    pill.title = state === "need" ? "Add your business name and your client's name, then it saves by itself." : "";
    pill.dataset.state = state;
    $("#wsSaveText").textContent = text[state] || "";
  }
  function wsShell() {
    const side = $("#side"), scrim = $("#scrim");
    const open = (on) => { side.classList.toggle("open", on); scrim.hidden = !on; };
    $("#sideToggle").addEventListener("click", () => open(true));
    scrim.addEventListener("click", () => open(false));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && side.classList.contains("open")) open(false); });
  }

  function setStatus(s) {
    wsSave(s);
    const n = $("#cloudNote"); if (!n || !user) return;
    const map = { saving: "Saving to your account…", saved: "Saved to your account just now", error: "Not saved. Check your connection." };
    n.dataset.state = s;
    n.innerHTML = '<span class="dot"></span>' + map[s] + ' <a href="/dashboard/">Dashboard</a>';
  }

  async function saveCloud(quiet) {
    if (!IG.cloud || !user) {
      if (!quiet) { IG.draft.set(inv); window.location.href = "/login/?signup=1&why=save&next=" + encodeURIComponent("/app/"); }
      return false;
    }
    if (cloudSaving) return false;
    if (!quiet) delete inv.isExample;
    cloudSaving = true;
    try {
      const t = IG.calc(inv);
      const row = {
        user_id: user.id, number: inv.number, client_name: inv.to.name || null, client_email: inv.to.email || null,
        issue_date: inv.issueDate || null, due_date: inv.dueDate || null, currency: inv.currency,
        total: t.total, balance: t.balance, status: inv.status || "draft", data: inv
      };
      const res = inv.id
        ? await IG.cloud.from("invoices").update(row).eq("id", inv.id).select("id").single()
        : await IG.cloud.from("invoices").insert(row).select("id").single();
      if (res.error) throw res.error;
      inv.id = res.data.id;
      IG.draft.set(inv);
      wsHead();
      IG.bumpNumber(inv.number);
      const url = new URL(window.location.href);
      url.searchParams.set("id", inv.id);
      window.history.replaceState(null, "", url);
      await rememberClient();
      if (!quiet) IG.toast("Saved to your account.", "ok");
      return true;
    } catch (e) {
      if (/schema cache|does not exist|PGRST205|42P01/i.test(String(e && (e.message || e.code)))) noStore = true;
      IG.toast(IG.dbError(e), "err");
      return false;
    } finally {
      cloudSaving = false;
    }
  }

  async function rememberClient() {
    const name = (inv.to.name || "").trim();
    if (!name || !user || clients.some((c) => c.name.toLowerCase() === name.toLowerCase())) return;
    const { data, error } = await IG.cloud.from("clients")
      .insert({ user_id: user.id, name, email: inv.to.email || null, address: inv.to.address || null, phone: inv.to.phone || null })
      .select().single();
    if (!error && data) { clients.push(data); fillClientSelect(); }
  }

  function fillClientSelect() {
    $("#clientSelect").innerHTML = '<option value="">Choose a saved client…</option>' +
      clients.map((c) => '<option value="' + c.id + '">' + esc(c.name) + "</option>").join("");
    $("#clientPick").hidden = clients.length === 0;
  }

  async function loadCloudData() {
    const [{ data: cl }, { data: prof }] = await Promise.all([
      IG.cloud.from("clients").select("*").order("name"),
      IG.cloud.from("profiles").select("*").eq("id", user.id).maybeSingle()
    ]);
    clients = cl || [];
    fillClientSelect();
    if (prof && prof.data) {
      IG.store.set("ig_profile", Object.assign({}, IG.store.get("ig_profile", {}), prof.data));
      if (!inv.id && !inv.from.name) {
        const fresh = IG.blankInvoice(prof.data);
        inv.from = fresh.from;
        if (!inv.logo && fresh.logo) { inv.logo = fresh.logo; inv.logoW = fresh.logoW; inv.logoH = fresh.logoH; }
        fillFields();
      }
    }
  }

  async function saveProfile() {
    const p = Object.assign({}, IG.store.get("ig_profile", {}), {
      name: inv.from.name, email: inv.from.email, address: inv.from.address, phone: inv.from.phone, taxId: inv.from.taxId, bank: inv.from.bank, payTo: inv.from.payTo,
      currency: inv.currency, region: inv.region, accent: inv.accent, accentPicked: !!inv.accentPicked, template: inv.template, tplPicked: !!inv.tplPicked, logo: inv.logo, logoW: inv.logoW, logoH: inv.logoH,
      taxLabel: inv.taxLabel, taxRate: inv.taxRate, notes: inv.notes, terms: inv.terms, service: inv.service, hourRate: inv.hourRate
    });
    IG.store.set("ig_profile", p);
    if (IG.cloud && user) {
      const { error } = await IG.cloud.from("profiles").upsert({ id: user.id, data: p, updated_at: new Date().toISOString() });
      if (error) return IG.toast(IG.dbError(error), "err");
    }
    IG.toast("Saved. New invoices will start with your details, logo and design.", "ok");
  }

  /* ---------- actions ---------- */
  let readyFile = null;
  function showReady(f, why, next) {
    readyFile = f;
    // sending: once the PDF is saved, one more button opens Gmail, WhatsApp or the email app
    const nx = $("#readyNext");
    if (nx) {
      nx.hidden = !next;
      if (next) { nx.href = next.href; $("#readyNextText").textContent = next.label; if (next.web) nx.target = "_blank"; else nx.removeAttribute("target"); }
    }
    $("#readyName").textContent = f.name;
    const save = $("#readySave"), open = $("#readyOpen");
    save.href = f.url; save.setAttribute("download", f.name);
    open.href = f.url;
    $("#readyShare").hidden = !IG.canShareFile(f.blob, f.name);
    $("#readyHint").textContent = IG.isInApp
      ? "This app's browser may block downloads. Tap Share, or open invoice-gen.net in Safari or Chrome."
      : IG.isIOS ? "On iPhone and iPad, tap Share and choose Save to Files, or open the PDF and use the share button."
      : why || "If the download didn't start, tap Save PDF.";
    const d = $("#pdfReady");
    if (typeof d.showModal === "function") d.showModal(); else d.setAttribute("open", "");
  }
  function closeReady() { const d = $("#pdfReady"); if (typeof d.close === "function") d.close(); else d.removeAttribute("open"); }

  async function pdfLibReady() {
    try {
      await IG.loadPdf();
      if (IG.pdfNeedsFont(inv)) await IG.loadPdfFont().catch(() => {});
      if (IG.pdfUnsupported(inv) && !pdfWarned) {
        pdfWarned = true;
        IG.toast("Some letters (like Bangla, Arabic or Chinese) can't be printed in the PDF yet and show as ?. Use English letters for names and items.", "err");
      }
      return true;
    }
    catch (e) { IG.toast("The PDF maker could not load. Check your connection and try again.", "err"); return false; }
  }
  let pdfWarned = false;

  /* the button itself confirms the download for a moment */
  const ICO_DONE = '<svg class="bi" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>';
  function flashDone(b) {
    if (!b || b.dataset.done) return;
    const was = b.innerHTML;
    b.dataset.done = "1"; b.innerHTML = ICO_DONE + " Downloaded";
    setTimeout(() => { b.innerHTML = was; delete b.dataset.done; }, 1700);
  }

  async function downloadPdf(e) {
    if (!checkReady() || !(await pdfLibReady())) return;
    try {
      const r = IG.savePdf(inv);
      IG.bumpNumber(inv.number);
      IG.track("pdf_download", { document_type: IG.docKind(inv.title || "Invoice"), currency: inv.currency, logged_in: !!user });
      const b = e && e.currentTarget;
      if (b && !reduce()) { b.classList.remove("done-pop"); void b.offsetWidth; b.classList.add("done-pop"); }
      if (r.direct) { IG.toast("Downloaded " + r.name, "ok"); flashDone($("#downloadBtn")); flashDone($("#mDownload")); }
      else showReady(r);
      closeOptions();
      if (user) saveCloud(true);
    } catch (err) {
      IG.toast("Could not make the PDF: " + err.message, "err");
    }
  }

  async function previewPdf() {
    if (!checkReady() || !(await pdfLibReady())) return;
    try {
      const r = IG.openPdf(inv);
      if (!r.opened) showReady(r, "Your browser blocked the new tab. Use Open PDF below.");
    } catch (err) {
      IG.toast("Could not make the PDF: " + err.message, "err");
    }
  }

  /* phone: options slide up from the bottom */
  function openOptions() {
    $("#sidePanel").classList.add("open");
    $("#spScrim").hidden = false;
    $("#mOptions").setAttribute("aria-expanded", "true");
    document.documentElement.classList.add("sheet-open");
  }
  function closeOptions() {
    const p = $("#sidePanel");
    if (!p.classList.contains("open")) return;
    p.classList.remove("open");
    $("#spScrim").hidden = true;
    $("#mOptions").setAttribute("aria-expanded", "false");
    document.documentElement.classList.remove("sheet-open");
  }

  /* ---------- the maker: six parts under each other, one open at a time, with the invoice beside them ---------- */
  const STP = () => !!document.querySelector(".sec");
  /* The three main parts are always open. The others open and close on their own, below the row that was
     tapped, so nothing the person is looking at ever moves. */
  const secOpen = (d) => d.classList.contains("is-open");
  function secSet(d, open) {
    const h = $("button.sec-h", d); if (!h) return;
    d.classList.toggle("is-open", open);
    h.setAttribute("aria-expanded", String(open));
    $(".sec-b", d).inert = !open;
    if (open) { $(".stp-msg", d).hidden = true; $$("textarea", d).forEach(autosize); }
  }
  function stpOpenFor(el) {
    const d = el && el.closest && el.closest(".sec");
    if (d && !secOpen(d)) secSet(d, true);
  }
  function stpBind() {
    if (!STP()) return;
    const sheet = $("#sheet");
    sheet.addEventListener("click", (e) => {
      const h = e.target.closest("button.sec-h[data-sec]"); if (!h) return;
      const d = h.closest(".sec"); secSet(d, !secOpen(d));
    });
    // a message goes away as soon as the person starts fixing it
    sheet.addEventListener("input", (e) => { const d = e.target.closest(".sec"), m = d && $(".stp-msg", d); if (m) m.hidden = true; });
    const see = $("#stpSee");
    $("#mPreview").addEventListener("click", () => { see.showModal(); $(".see-body", see).scrollTop = 0; see.scrollTop = 0; document.documentElement.classList.add("sheet-open"); });
    $("#seeClose").addEventListener("click", () => see.close());
    $("#mSend").addEventListener("click", () => { see.close(); openSend(); });
    $("#seeDown").addEventListener("click", () => { see.close(); downloadPdf(); });
    see.addEventListener("close", () => document.documentElement.classList.remove("sheet-open"));
  }
  function stpDraw(t) {
    if (!STP()) return;
    const D = IG.doc(inv.title), R = IG.R(inv), ts = isTs(), done = itemsDone();
    const buyer = !/vendor|supplier/i.test(D.to || "");
    const put = (k, ok, text, title) => {
      const d = $("#stp-" + k), s = $("#sum-" + k), b = $("#stp-" + k + "-t");
      d.classList.toggle("is-done", !!ok);
      if (s && s.textContent !== text) s.textContent = text;
      if (title && b.textContent !== title) b.textContent = title;
    };
    const n = inv.items.filter((it) => String(it.desc).trim() || Number(it.rate) > 0).length;
    put("from", inv.from.name.trim(), inv.from.name.trim());
    put("to", inv.to.name.trim(), inv.to.name.trim(), buyer ? "Your client" : "The supplier");
    put("items", done, ts ? (done ? IG.fmtHours(IG.totalHours(inv)) + " hours, " + M(t.lines[0] || 0) : "") : n ? (n === 1 ? "1 item, " : n + " items, ") + M(t.subtotal) : "", ts ? "Your shifts" : "Work or products");
    put("meta", 0, inv.number + (inv.dueDate && !D.receipt ? ", " + IG.docLabels(inv.title).due.toLowerCase() + " " + IG.prettyDate(inv.dueDate) : inv.issueDate ? ", " + IG.prettyDate(inv.issueDate) : ""));
    const bits = [];
    if (t.tax) bits.push((inv.taxLabel || R.tax || "Tax") + " " + inv.taxRate + "%");
    if (t.discount) bits.push("discount " + M(t.discount));
    if (t.shipping) bits.push("shipping " + M(t.shipping));
    if (t.paid) bits.push("paid " + M(t.paid));
    put("totals", 0, bits.join(", ") || "None added");
    const pay = payDraw(t);
    put("notes", 0, [inv.notes, inv.terms].map((x) => String(x || "").trim().split("\n")[0]).filter(Boolean)[0] || "Payment details, thanks");
    const look = $("#sum-look"), tp = isTs() ? "" : (inv.template || "classic"); if (look) look.textContent = (tp ? tp.charAt(0).toUpperCase() + tp.slice(1) + ", " : "") + inv.currency;
    const rec = D.receipt, big = M(rec ? t.total : t.balance);
    $("#mTotal").textContent = big; $("#mTotal").classList.toggle("is-long", big.length > 10);
    $("#mTotalL").textContent = rec ? "Total" : IG.docLabels(inv.title).bal;
    stpPaper(t, D, R, ts, pay);
  }
  /* "scan to pay": what was typed becomes a code, with a plain word on what it does */
  let payLast = "";
  function payDraw(t) {
    const part = $("#stp-pay"); if (!part) return null;
    const raw = String(inv.from.payTo || "").trim(), out = $("#payOut"), sum = $("#sum-pay");
    part.hidden = !IG.canPay(inv);
    const show = (html, s) => { if (sum.textContent !== s) sum.textContent = s; if (html !== payLast) { out.innerHTML = payLast = html; } out.hidden = !html; };
    if (part.hidden || !raw) { show("", "Let clients scan and pay"); return null; }
    if (!IG.payInfo) { IG.loadPay().then(update, () => {}); show("", ""); return null; }
    const r = IG.payInfo(inv, t);
    if (!r.text) {
      const typing = r.error && document.activeElement === $('[data-f="from.payTo"]');
      show(typing ? "" : '<p class="' + (r.error ? "is-bad" : "") + '">' + esc(r.error || r.off) + "</p>", r.error ? "Needs a fix" : "Not shown yet");
      return null;
    }
    const money = M(r.amount), what = r.brand === "UPI" ? "Opens your client's UPI app with " + money + " filled in."
      : r.brand === "Bank transfer" ? "Fills in your IBAN, " + money + " and the invoice number in your client's banking app. Banks in Germany, Austria, Belgium, Finland and the Netherlands read these codes, among others."
      : r.filled ? "Opens your PayPal page with " + money + " filled in."
      : "Opens your " + (r.brand ? r.brand + " page" : "payment page") + ". The amount is printed next to the code.";
    show('<span class="pay-qr">' + IG.qrSvg(r.text) + "</span><p><b>Your code is ready</b>" + esc(what) + " Scan it with your own phone once before you send the invoice.</p>", (r.brand || r.line.split("/")[0]) + ", " + money);
    return r;
  }
  const payHtml = (r) => {
    if (!r) return "";
    const inner = IG.qrSvg(r.text) + "<span><b>Scan to pay" + (r.deposit ? " the deposit" : "") + "</b><b>" + M(r.amount) + "</b><small>" + (r.brand === "Bank transfer" ? "IBAN " : r.brand === "UPI" ? "UPI " : "") + esc(r.line) + "</small></span>";
    return r.url ? '<a class="pa-pay" href="' + esc(r.url) + '" target="_blank" rel="noopener">' + inner + "</a>" : '<div class="pa-pay">' + inner + "</div>";
  };
  /* the invoice as it will look; the same facts and words as the PDF */
  let stpLast = "";
  function stpPaper(t, D, R, ts, pay) {
    const L = IG.docLabels(inv.title), gh = (v, g) => (String(v || "").trim() ? "<b>" + esc(v) + "</b>" : '<b class="gh">' + g + "</b>");
    const nl = (v) => esc(String(v || "").trim()).replace(/\n/g, "<br>");
    const lines = (a) => a.filter((x) => String(x || "").trim()).map((x) => "<p>" + nl(x) + "</p>").join("");
    const meta = [[L.no, inv.number], [D.issue || "Issue date", inv.issueDate && IG.prettyDate(inv.issueDate)], D.receipt ? null : [L.due, inv.dueDate && IG.prettyDate(inv.dueDate)], [D.ref || "PO / ref.", inv.poNumber],
      $("#f-supply").hidden ? null : ["Date of supply", inv.supplyDate && IG.prettyDate(inv.supplyDate)], D.receipt ? ["Paid by", inv.payMethod] : null, D.receipt ? ["Reference", inv.payRef] : null, $("#f-pos").hidden ? null : ["Place of supply", inv.placeOfSupply]]
      .concat((inv.fields || []).map((f) => [f.label, f.value])).filter((m) => m && String(m[1] || "").trim());
    const U = IG.UNITS[inv.unit] || IG.UNITS.qty, code = R.code && !ts;
    let tb;
    if (ts) {
      const sh = inv.shifts.filter((x) => IG.shiftHours(x) > 0);
      tb = "<tr><th>Date</th><th>Work</th><th>Hours</th></tr>" + (sh.length ? sh.map((x) => "<tr><td>" + esc(x.date ? IG.prettyDate(x.date) : "") + "</td><td>" + esc(x.type || "") + "</td><td>" + esc(IG.fmtHours(IG.shiftHours(x))) + "</td></tr>").join("") + '<tr class="tsum"><td colspan="2">' + esc((inv.service || "").trim() || "Hours worked") + ", " + esc(IG.fmtHours(IG.totalHours(inv))) + " h x " + IG.unitPrice(+inv.hourRate || 0, inv.currency) + "</td><td>" + M(t.lines[0] || 0) + "</td></tr>" : '<tr class="gh"><td>Your shifts</td><td></td><td>0</td></tr>');
    } else {
      const it = inv.items.map((x, i) => [x, t.lines[i]]).filter((x) => String(x[0].desc).trim() || Number(x[0].rate) > 0);
      tb = "<tr><th>Item</th>" + (code ? "<th>" + esc(R.code) + "</th>" : "") + "<th>" + U.q + "</th><th>" + U.r + "</th><th>Amount</th></tr>" +
        (it.length ? it.map((x) => "<tr><td>" + nl(x[0].desc) + "</td>" + (code ? "<td>" + esc(x[0].code || "") + "</td>" : "") + "<td>" + esc(x[0].qty) + "</td><td>" + IG.unitPrice(+x[0].rate || 0, inv.currency) + "</td><td>" + M(x[1] || 0) + "</td></tr>").join("")
          : '<tr class="gh"><td>Your items</td>' + (code ? "<td></td>" : "") + "<td>1</td><td>" + M(0) + "</td><td>" + M(0) + "</td></tr>");
    }
    const sum = [["Subtotal", M(t.subtotal)]];
    if (t.discount) sum.push(["Discount", "-" + M(t.discount)]);
    const split = R.split && t.tax ? IG.taxLines(inv, t) : [];
    if (split.length) split.forEach((x) => sum.push([x[0], M(x[1])])); else if (t.tax) sum.push([(inv.taxLabel || R.tax || "Tax") + " " + inv.taxRate + "%", M(t.tax)]);
    if (t.shipping) sum.push(["Shipping", M(t.shipping)]);
    sum.push(["Total", M(t.total)]);
    if (t.paid) sum.push([D.paid || "Amount paid", "-" + M(t.paid)]);
    const h = '<div class="pa-top"><div>' + (inv.logo ? '<img alt="Your logo" src="' + esc(inv.logo) + '">' : "") + gh(inv.from.name, "Your business") + lines([inv.from.address, inv.from.email, inv.from.phone, inv.from.taxId ? (R.taxId || "Tax ID") + ": " + inv.from.taxId : ""]) + "</div>" +
      '<div class="pa-doc"><strong>' + esc((inv.title || "").trim() || "Invoice") + "</strong><dl>" + meta.map((m) => "<dt>" + esc(m[0]) + "</dt><dd>" + esc(m[1]) + "</dd>").join("") + "</dl></div></div>" +
      '<div class="pa-to"><div><small>' + esc(D.to || "Bill to") + "</small>" + gh(inv.to.name, "Your client") + lines([inv.to.address, inv.to.email, inv.to.phone, inv.to.taxId ? (R.clientTaxId || R.taxId || "Tax ID") + ": " + inv.to.taxId : ""]) + "</div>" + (String(inv.shipTo || "").trim() ? "<div><small>Ship to</small><p>" + nl(inv.shipTo) + "</p></div>" : "") + "</div>" +
      '<table class="' + (ts ? "is-tst" : "") + '">' + tb + "</table>" +
      '<div class="pa-mid">' + payHtml(pay) + '<dl class="pa-sum">' + sum.map((x) => "<dt>" + esc(x[0]) + "</dt><dd>" + x[1] + "</dd>").join("") + '<dt class="big">' + esc(L.bal) + '</dt><dd class="big">' + M(t.balance) + "</dd>" + (D.deposit && t.deposit ? "<dt>Deposit " + esc(inv.deposit) + "%</dt><dd>" + M(t.deposit) + "</dd>" : "") + "</dl></div>" +
      (inv.status === "paid" ? '<span class="pa-paid">Paid</span>' : "") +
      '<div class="pa-end">' + ["#tWords", "#tIncl", "#tNote", "#tDocNote"].map((q) => $(q)).filter((x) => x && !x.hidden && x.textContent).map((x) => "<p>" + esc(x.textContent) + "</p>").join("") + (String(inv.notes || "").trim() ? "<small>Notes</small><p>" + nl(inv.notes) + "</p>" : "") + (String(inv.terms || "").trim() ? "<small>Terms</small><p>" + nl(inv.terms) + "</p>" : "") + (D.accept ? '<p class="pa-acc">Accepted by</p>' : "") + "</div>";
    if (h === stpLast) return;
    $$(".paper").forEach((x) => { x.innerHTML = h; });
    stpLast = h;
  }

  function newInvoice() {
    if (!window.confirm("Start a new " + docWord() + "? Your business details and logo stay; the client and items are cleared.")) return;
    IG.bumpNumber(inv.number);
    const keep = { from: inv.from, logo: inv.logo, logoW: inv.logoW, logoH: inv.logoH, accent: inv.accent, accentPicked: inv.accentPicked, currency: inv.currency, region: inv.region, unit: inv.unit, fields: (inv.fields || []).map((f) => ({ label: f.label, value: "" })), template: inv.template, tplPicked: inv.tplPicked, notes: inv.notes, terms: inv.terms, taxLabel: inv.taxLabel, taxRate: inv.taxRate, mode: inv.mode, service: inv.service, hourRate: inv.hourRate, shipTo: inv.shipTo };
    inv = Object.assign(IG.blankInvoice(), keep, { title: inv.title });
    inv.number = IG.nextNumber(inv.title);
    if (IG.doc(inv.title).dueDays !== IG.DOCS.invoice.dueDays) inv.dueDate = IG.addDays(inv.issueDate, IG.doc(inv.title).dueDays);
    const url = new URL(window.location.href);
    url.searchParams.delete("id");
    window.history.replaceState(null, "", url);
    quickReset();
    fillFields();
    changed();
    if (!STP()) $('[data-f="to.name"]').focus();
    IG.toast("New " + docWord() + " " + inv.number + " started.", "ok");
  }

  /* ---------- send ----------
     Your own mail service or chat app does the sending: we write the message and hand over the PDF.
     (Sending straight from invoice-gen.net is used instead when EMAIL_SENDING is on and you are logged in.) */
  const enc = encodeURIComponent;
  const crlf = (t) => String(t || "").replace(/\r?\n/g, "\r\n");
  const mailUrl = (base, subjectKey) => (to, su, body) => base + "to=" + enc(to) + "&" + subjectKey + "=" + enc(su) + "&body=" + enc(crlf(body));
  /* WhatsApp opens straight in the client's chat only when their phone is written with the country code (+44...) */
  const waNumber = () => { const p = String(inv.to.phone || "").trim(); return /^\+\d[\d\s().-]{6,}$/.test(p) ? p.replace(/\D/g, "") : ""; };
  const VIA = {
    gmail: { name: "Gmail", url: mailUrl("https://mail.google.com/mail/?view=cm&fs=1&", "su") },
    outlook: { name: "Outlook", url: mailUrl("https://outlook.live.com/mail/0/deeplink/compose?", "subject") },
    office: { name: "Outlook", url: mailUrl("https://outlook.office.com/mail/deeplink/compose?", "subject") },
    yahoo: { name: "Yahoo Mail", url: mailUrl("https://compose.mail.yahoo.com/?", "subject") },
    app: { name: "my email", url: (to, su, body) => "mailto:" + enc(to) + "?subject=" + enc(su) + "&body=" + enc(crlf(body)) },
    whatsapp: { name: "WhatsApp", url: (to, su, body) => "https://wa.me/" + waNumber() + "?text=" + enc(body) }
  };
  const directSend = () => (window.IG_CONFIG || {}).EMAIL_SENDING !== false;
  const coarse = () => !!(window.matchMedia && window.matchMedia("(pointer: coarse)").matches);
  const shareReady = () => {
    try { return typeof File !== "undefined" && !!navigator.canShare && navigator.canShare({ files: [new File(["x"], "invoice.pdf", { type: "application/pdf" })] }); }
    catch (e) { return false; }
  };
  /* which service to offer first: the one used last time, else the one your own email address belongs to */
  function guessVia() {
    const saved = IG.store.get("ig_send_via", "");
    if (VIA[saved]) return saved;
    const host = String(inv.from.email || (user && user.email) || "").toLowerCase().split("@")[1] || "";
    if (/^(gmail|googlemail)\.com$/.test(host)) return "gmail";
    if (/^(outlook|hotmail|live|msn)\./.test(host)) return "outlook";
    if (/^(yahoo|ymail|rocketmail)\./.test(host)) return "yahoo";
    return coarse() ? "app" : "gmail";
  }
  function syncVia() {
    const sel = $("#sendVia"); if (!sel) return;
    const via = VIA[sel.value] ? sel.value : "app", wa = via === "whatsapp";
    $("#sendToWrap").hidden = wa; $("#sendSubjectWrap").hidden = wa;
    $("#sendMailApp").textContent = "Download PDF and open " + VIA[via].name;
    $("#sendBlocked").hidden = true; $("#sendErr").hidden = true;
    if (directSend()) return;
    $("#sendHint").textContent = wa
      ? "The PDF downloads and WhatsApp opens with this message. Attach the PDF in the chat." + (waNumber() ? "" : " Tip: write your client's phone with the country code (+44...) and their chat opens directly.")
      : via === "app" ? "The PDF downloads and your email app opens with this message. Attach the PDF and press send."
      : "The PDF downloads and " + VIA[via].name + " opens in a new tab with this message. Attach the PDF there and press send.";
  }

  function openSend() {
    if (!checkReady()) return;
    closeOptions();
    const t = IG.calc(inv), w = docWord(), pay = IG.payInfo && IG.payInfo(inv, t);
    $("#sendTo").value = inv.to.email || "";
    $("#sendSubject").value = (inv.title || "Invoice") + " " + inv.number + " from " + inv.from.name;
    $("#sendMsg").value = "Hi " + (inv.to.name || "there") + ",\n\nPlease find attached " + w + " " + inv.number +
      " for " + IG.money(t.balance, inv.currency) + (inv.dueDate ? ", due on " + IG.prettyDate(inv.dueDate) : "") + "." + (pay && pay.url ? "\n\nPay online: " + pay.url : "") + "\n\nThank you,\n" + inv.from.name;
    $("#sendTitle").textContent = "Send this " + w;
    $("#sendNow").lastChild.textContent = " Send " + w;
    // sending from our servers needs the email service; without it your own mail or chat app does the job
    const direct = directSend();
    $("#sendLoginNote").hidden = !!user || !direct;
    $("#sendNow").disabled = !user;
    $("#sendNow").hidden = !direct;
    const copy = $("#sendCopy").closest("label"); if (copy) copy.hidden = !direct;
    const ma = $("#sendMailApp"), sel = $("#sendVia"), share = $("#sendShare");
    if (sel) sel.value = guessVia();
    // phones and tablets can hand the PDF itself to Gmail, WhatsApp or any other app: offer that first
    const shareFirst = !!share && coarse() && shareReady();
    if (share) { share.hidden = !shareFirst; share.classList.toggle("btn-primary", shareFirst && !direct); share.classList.toggle("btn-white", !shareFirst || direct); }
    ma.classList.toggle("btn-primary", !direct && !shareFirst); ma.classList.toggle("btn-white", direct || shareFirst);
    if (sel) syncVia(); else ma.textContent = direct ? "Use my email app" : "Download PDF and open my email";
    const hint = $("#sendHint") || (copy && copy.nextElementSibling);
    if (hint && (direct || !sel)) hint.textContent = direct ? "The " + w + " is attached as a PDF. When your client replies, it goes to your email."
      : "The PDF downloads and your email app opens with this message. Attach the PDF and press send.";
    $("#sendErr").hidden = true;
    const dlg = $("#sendModal");
    if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
    if (!coarse()) $("#sendTo").focus();
  }
  function closeSend() { const d = $("#sendModal"); if (typeof d.close === "function") d.close(); else d.removeAttribute("open"); }
  function sendError(msg) { const b = $("#sendErr"); b.textContent = msg; b.hidden = false; }

  async function sendNow() {
    const to = $("#sendTo").value.trim();
    if (!IG.validEmail(to)) return sendError("Enter your client's email address, like name@company.com.");
    const btn = $("#sendNow"), label = btn.innerHTML;
    btn.disabled = true; btn.textContent = "Sending…";
    try {
      inv.to.email = to;
      $('[data-f="to.email"]').value = to;
      await saveCloud(true);
      const { data, error } = await IG.cloud.functions.invoke("send-invoice", {
        body: {
          to, subject: $("#sendSubject").value.trim() || "Invoice " + inv.number, message: $("#sendMsg").value,
          copyMe: $("#sendCopy").checked, fromName: inv.from.name, replyTo: inv.from.email || user.email,
          invoiceId: inv.id, fileName: IG.pdfFileName(inv), pdfBase64: IG.pdfBase64(inv)
        }
      });
      if (error) {
        let msg = error.message;
        try { const b = await error.context.json(); if (b && b.error) msg = b.error; } catch (e) { /* keep */ }
        throw new Error(msg);
      }
      if (data && data.error) throw new Error(data.error);
      if (inv.status === "draft") { inv.status = "sent"; $("#status").value = "sent"; saveCloud(true); update(); }
      closeSend();
      IG.toast((inv.title || "Invoice") + " sent to " + to + ".", "ok");
    } catch (e) {
      sendError("Not sent: " + (e.message || "check your connection and try again."));
    } finally {
      btn.disabled = false; btn.innerHTML = label;
    }
  }

  /* download the PDF, then open Gmail, Outlook, Yahoo Mail, the email app or WhatsApp with the message written */
  async function sendOut() {
    const sel = $("#sendVia"), via = sel && VIA[sel.value] ? sel.value : "app", V = VIA[via];
    const to = $("#sendTo").value.trim(), web = via !== "app", blocked = $("#sendBlocked");
    if (blocked) blocked.hidden = true;
    if (via !== "whatsapp" && to && !IG.validEmail(to)) return sendError("Check your client's email address. It should look like name@company.com.");
    // a new tab can only be opened while the click is fresh: when the PDF maker still has to load, the tab is opened first
    const loaded = !!(window.jspdf && window.jspdf.jsPDF) && !IG.pdfNeedsFont(inv);
    let tab = web && !loaded && !IG.isIOS && !IG.isInApp ? window.open("", "_blank") : null;
    const shut = () => { if (tab) { try { tab.close(); } catch (e) { /* already closed */ } tab = null; } };
    if (!(await pdfLibReady())) return shut();
    let r;
    try { r = IG.savePdf(inv); } catch (e) { shut(); return sendError(e.message); }
    IG.bumpNumber(inv.number);
    IG.store.set("ig_send_via", via);
    IG.track("invoice_email", { method: via === "app" ? "email_app" : via });
    if (to && via !== "whatsapp" && to !== inv.to.email) { inv.to.email = to; const f = $('[data-f="to.email"]'); if (f) f.value = to; changed(); }
    const href = V.url(to, $("#sendSubject").value, $("#sendMsg").value), label = "Open " + V.name;
    // iPhone and in-app browsers: the person saves the PDF from the sheet, then taps the next button
    if (!r.direct) { shut(); closeSend(); showReady(r, "Save the PDF first. Then open " + V.name + " and attach it.", { href, label, web }); return; }
    if (!web) { closeSend(); IG.toast("PDF downloaded. Attach it to the email that opens.", "ok"); window.location.href = href; return; }
    if (tab) { try { tab.opener = null; tab.location.replace(href); } catch (e) { shut(); } }
    if (!tab) { tab = window.open(href, "_blank"); if (tab) { try { tab.opener = null; } catch (e) { /* other site already */ } } }
    if (!tab) {
      // pop-up blocker: the same link, for the person to press
      if (!blocked) { closeSend(); IG.toast("PDF downloaded. Open " + V.name + " and attach it.", "ok"); return; }
      const a = $("#sendBlockedLink"); a.href = href; a.textContent = label; blocked.hidden = false;
      return;
    }
    closeSend();
    IG.toast("PDF downloaded. Attach it in the " + V.name + (via === "whatsapp" ? " chat" : " tab") + " that opened.", "ok");
  }

  /* phones and tablets: the share sheet takes the PDF itself, with the message, into any app */
  async function shareOut() {
    if (!(await pdfLibReady())) return;
    let f;
    try { f = IG.pdfBlob(inv); } catch (e) { return sendError(e.message); }
    IG.bumpNumber(inv.number);
    try {
      await navigator.share({ files: [new File([f.blob], f.name, { type: "application/pdf" })], title: $("#sendSubject").value, text: $("#sendMsg").value });
      IG.track("invoice_email", { method: "share" });
      closeSend();
    } catch (e) {
      if (e && e.name === "AbortError") return; // the share sheet was closed
      closeSend();
      showReady(Object.assign({ direct: false }, f), "Sharing didn't start. Tap Share below, or save the PDF.");
    }
  }

  /* ---------- wiring ---------- */
  function bind() {
    $$("[data-example]").forEach((b) => b.addEventListener("click", fillExample));
    quickBind();
    const pt = $('[data-f="from.payTo"]'); if (pt) { pt.addEventListener("focus", () => { IG.loadPay().catch(() => {}); }, { once: true }); pt.addEventListener("blur", () => update()); }
    const sheet = $("#sheet");

    sheet.addEventListener("input", (e) => {
      const el = e.target;
      el.classList.remove("invalid");
      if (el.tagName === "TEXTAREA") autosize(el);
      if (el.dataset.f) {
        let v = el.value;
        if (["discount", "taxRate", "shipping", "paid", "hourRate"].includes(el.dataset.f)) v = v.replace(",", ".").replace(/[^\d.]/g, "");
        setPath(inv, el.dataset.f, v);
        if (el.dataset.f === "paid") inv.paidManual = true;
        if (el.dataset.f === "title" && IG.docKind(v) !== lastKind) { docDefaults(); docApply(); }
        if (el.dataset.f === "from.name") brandName();
        if (el.dataset.f === "taxRate") {
          if (inv.taxNote && Number(v) > 0) { inv.taxNote = ""; $("#taxNote").value = ""; }
          rateHint();
        }
        if (el.dataset.f === "issueDate" || el.dataset.f === "dueDate") {
          if (el.dataset.f === "issueDate" && $("#dueIn").value !== "") { inv.dueDate = IG.addDays(inv.issueDate, +$("#dueIn").value); $('[data-f="dueDate"]').value = inv.dueDate; }
          syncDueIn();
        }
      } else if (el.dataset.k) {
        const it = inv.items[+el.dataset.i];
        if (!it) return;
        delete it.quick;
        it[el.dataset.k] = el.dataset.k === "desc" || el.dataset.k === "code" ? el.value : el.value.replace(",", ".").replace(/[^\d.]/g, "");
      } else return;
      update();
      changed();
    });

    sheet.addEventListener("click", (e) => {
      const c = e.target.closest("[data-insert], [data-disc]");
      if (!c) return;
      if (c.dataset.insert) {
        const add = INSERTS[c.dataset.insert];
        inv.notes = inv.notes.trim() ? inv.notes.trim() + "\n\n" + add : add;
        const t = $('[data-f="notes"]'); t.value = inv.notes; autosize(t); t.focus(); t.setSelectionRange(t.value.length, t.value.length);
      } else {
        inv.discountType = c.dataset.disc === "%" ? "%" : "flat";
        $$("[data-disc]").forEach((b) => b.setAttribute("aria-pressed", String(b === c)));
      }
      update(); changed();
    });

    // items
    $("#itemRows").addEventListener("click", (e) => {
      const b = e.target.closest("[data-remove]");
      if (!b) return;
      const row = b.closest(".item-row");
      const finish = () => {
        inv.items.splice(+b.dataset.remove, 1);
        if (!inv.items.length) inv.items.push({ id: IG.uid(), desc: "", qty: 1, rate: 0 });
        renderItems(); changed();
      };
      if (!reduce()) { row.classList.add("row-out"); setTimeout(finish, 200); } else finish();
    });
    $("#itemRows").addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.dataset.k === "rate" && +e.target.dataset.i === inv.items.length - 1) { e.preventDefault(); $("#addLine").click(); }
      if (e.key === "Enter" && e.target.dataset.k === "desc" && !e.shiftKey) { e.preventDefault(); const q = $('[data-i="' + e.target.dataset.i + '"][data-k="qty"]'); if (q) q.focus(); }
    });
    $("#addLine").addEventListener("click", () => {
      inv.items.push({ id: IG.uid(), desc: "", qty: 1, rate: 0 });
      renderItems();
      const rows = $$("#itemRows .item-row"), last = rows[rows.length - 1];
      last.classList.add("row-in");
      $('[data-k="desc"]', last).focus();
      changed();
    });

    // timesheet
    $("#payMethods").innerHTML = IG.PAY_METHODS.map((w) => '<option value="' + esc(w) + '">').join("");
    $("#workTypes").innerHTML = IG.WORK_TYPES.map((w) => '<option value="' + esc(w) + '">').join("");
    // pages saved before Timesheet moved into the row of document types still have the old two-button switch
    const oldSwitch = $("#modeSwitch");
    if (oldSwitch) oldSwitch.addEventListener("click", (e) => {
      const b = e.target.closest("button[data-mode]"); if (!b) return;
      setMode(b.dataset.mode, true); docApply();
    });
    const tsInput = (e) => {
      const el = e.target.closest("[data-sk]"); if (!el) return;
      const sh = inv.shifts[+el.dataset.s]; if (!sh) return;
      el.classList.remove("invalid");
      const k = el.dataset.sk;
      if (k === "hours") {
        const v = el.value.replace(",", ".").replace(/[^\d.]/g, "");
        sh.hours = v; sh.manual = v !== "";
        el.classList.toggle("is-manual", sh.manual);
      } else {
        sh[k] = k === "brk" ? +el.value : el.value;
        if (el.type === "time" || el.type === "date") el.classList.toggle("has-v", !!el.value);
        if (k === "start" || k === "end" || k === "brk") {
          const h = IG.autoHours(sh);
          if (h != null) { sh.manual = false; sh.hours = h; const hi = $('[data-s="' + el.dataset.s + '"][data-sk="hours"]'); if (hi && document.activeElement !== hi) { hi.value = String(h); hi.classList.remove("is-manual"); } }
        }
      }
      update(); changed();
    };
    $("#tsRows").addEventListener("input", tsInput);
    $("#tsRows").addEventListener("change", (e) => { if (e.target.tagName === "SELECT") tsInput(e); });
    $("#tsRows").addEventListener("click", (e) => {
      const d = e.target.closest("[data-sdup]"), x = e.target.closest("[data-sx]");
      if (d) {
        const i = +d.dataset.sdup;
        inv.shifts.splice(i + 1, 0, nextShift(inv.shifts[i]));
        renderShifts(); changed();
        const row = $('#tsRows [data-row="' + (i + 1) + '"]'); if (row && !reduce()) row.classList.add("row-in");
        return;
      }
      if (!x) return;
      const row = x.closest(".ts-row");
      const finish = () => {
        inv.shifts.splice(+x.dataset.sx, 1);
        if (!inv.shifts.length) inv.shifts.push(IG.blankShift(inv.issueDate));
        renderShifts(); changed();
      };
      if (!reduce()) { row.classList.add("row-out"); setTimeout(finish, 200); } else finish();
    });
    $("#tsRows").addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.dataset.sk === "hours" && +e.target.dataset.s === inv.shifts.length - 1) { e.preventDefault(); $("#addShift").click(); }
    });
    $("#addShift").addEventListener("click", () => {
      if (inv.shifts.length >= 200) return IG.toast("A timesheet can have up to 200 shifts.");
      const last = inv.shifts[inv.shifts.length - 1];
      const fresh = last && (last.start || last.end || last.type) ? nextShift(last) : IG.blankShift(last && last.date ? IG.addDays(last.date, 1) : inv.issueDate);
      inv.shifts.push(fresh);
      renderShifts();
      const rows = $$("#tsRows .ts-row"), lastRow = rows[rows.length - 1];
      if (!reduce()) lastRow.classList.add("row-in");
      const f = $('[data-sk="' + (fresh.start ? "end" : "start") + '"]', lastRow);
      if (f) f.focus({ preventScroll: true });
      lastRow.scrollIntoView({ behavior: reduce() ? "auto" : "smooth", block: "nearest" });
      changed();
    });

    // logo
    const drop = $("#logoDrop");
    drop.addEventListener("click", () => $("#logoFile").click());
    $("#addLogo").addEventListener("click", () => $("#logoFile").click());
    const brand = $("#shBrand");
    brand.addEventListener("dragover", (e) => { e.preventDefault(); brand.classList.add("drag"); });
    brand.addEventListener("dragleave", () => brand.classList.remove("drag"));
    brand.addEventListener("drop", (e) => { e.preventDefault(); brand.classList.remove("drag"); readLogo(e.dataTransfer.files[0]); });
    drop.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); $("#logoFile").click(); } });
    $("#logoFile").addEventListener("change", (e) => { readLogo(e.target.files[0]); e.target.value = ""; });
    $("#logoRemove").addEventListener("click", () => { inv.logo = null; inv.logoW = 0; inv.logoH = 0; showLogo(); update(); changed(); });

    // side panel
    const cur = $("#currency");
    cur.innerHTML = (function () { const o = ([c, n]) => '<option value="' + c + '">' + c + " — " + n + "</option>"; const k = IG.POPULAR_COUNT || IG.CURRENCIES.length; return k < IG.CURRENCIES.length ? '<optgroup label="Popular">' + IG.CURRENCIES.slice(0, k).map(o).join("") + '</optgroup><optgroup label="All currencies">' + IG.CURRENCIES.slice(k).map(o).join("") + "</optgroup>" : IG.CURRENCIES.map(o).join(""); })();
    cur.addEventListener("change", () => { inv.currency = cur.value; regionHint(); update(); changed(); });
    $("#dueIn").addEventListener("change", (e) => {
      if (e.target.value === "") { reveal($('[data-f="dueDate"]')); return $('[data-f="dueDate"]').focus(); }
      inv.dueDate = IG.addDays(inv.issueDate, +e.target.value);
      $('[data-f="dueDate"]').value = inv.dueDate;
      changed();
    });
    $("#status").addEventListener("change", (e) => { inv.status = e.target.value; update(); changed(); });
    $("#clientSelect").addEventListener("change", (e) => {
      const c = clients.find((x) => x.id === e.target.value);
      if (!c) return;
      inv.to = { name: c.name || "", email: c.email || "", address: c.address || "", phone: c.phone || "" };
      fillFields(); changed(); e.target.value = "";
    });
    $("#tplPicker").addEventListener("click", (e) => { const b = e.target.closest(".tpl-btn"); if (b) setTemplate(b.dataset.template, true); });
    const sw = $("#swatches");
    sw.innerHTML = IG.ACCENTS.map(([c, n]) => '<button type="button" class="swatch" data-color="' + c + '" style="--c:' + c + '" aria-label="' + n + '" title="' + n + '" aria-pressed="false"></button>').join("") +
      '<label class="swatch swatch-pick" title="Your own colour"><input type="color" id="accentPick" value="#0f766e" aria-label="Your own colour"></label>';
    sw.addEventListener("click", (e) => { const b = e.target.closest("button.swatch"); if (b) setAccent(b.dataset.color, true); });
    // your own colour: light colours are darkened until white text on them can be read
    const pick = $("#accentPick");
    pick.addEventListener("input", () => setAccent(IG.safeAccent(pick.value), true));
    pick.addEventListener("change", () => {
      const safe = IG.safeAccent(pick.value);
      if (safe !== pick.value.toLowerCase()) { pick.value = safe; IG.toast("That colour was too light to read on paper, so it was made a little darker.", "ok"); }
    });
    document.addEventListener("click", (e) => {
      const b = e.target.closest("[data-use-template]");
      if (!b) return;
      setTemplate(b.dataset.useTemplate, true);
      $("#create").scrollIntoView({ behavior: reduce() ? "auto" : "smooth", block: "start" });
      IG.toast(b.dataset.useTemplate.charAt(0).toUpperCase() + b.dataset.useTemplate.slice(1) + " design selected.", "ok");
    });

    $("#downloadBtn").addEventListener("click", downloadPdf);
    const reg = $("#region");
    reg.innerHTML = Object.keys(IG.REGIONS).map((k) => '<option value="' + k + '">' + IG.REGIONS[k].name + "</option>").join("");
    reg.addEventListener("change", () => {
      const old = IG.REGIONS[inv.region] || IG.REGIONS.us, nw = IG.REGIONS[reg.value];
      inv.region = reg.value; IG.setRegion(inv.region);
      if (!inv.taxLabel || IG.TAX_NAMES.indexOf(inv.taxLabel) >= 0) { inv.taxLabel = nw.tax; const tl = $('[data-f="taxLabel"]'); if (tl) tl.value = nw.tax; }
      if (inv.currency === old.cur && nw.cur) { inv.currency = nw.cur; $("#currency").value = nw.cur; }
      if (IG.REGION_TITLES.indexOf(inv.title) >= 0 && nw.title && inv.title !== nw.title) { inv.title = nw.title; const ti = $('[data-f="title"]'); if (ti) ti.value = nw.title; }
      regionApply(); renderItems();
      regionHint(); update(); changed();
      IG.toast(nw.name + " style: " + (nw.paper === "letter" ? "US Letter" : "A4") + " paper, local number and date format.", "ok");
    });
    $("#gstSeg").addEventListener("click", (e) => {
      const b = e.target.closest("[data-gst]"); if (!b) return;
      inv.gstSplit = b.dataset.gst; regionApply(); update(); changed();
    });
    $("#taxNote").addEventListener("change", (e) => {
      inv.taxNote = e.target.value;
      if (inv.taxNote && Number(inv.taxRate) > 0) {
        inv.taxRate = "0"; $('[data-f="taxRate"]').value = "0"; rateHint();
        IG.toast((inv.taxLabel || "VAT") + " set to 0%: with this note no " + (inv.taxLabel || "VAT") + " is charged on the invoice.", "ok");
      }
      update(); changed();
    });
    $("#regRate").addEventListener("click", (e) => {
      if (!e.target.closest("#useRate")) return;
      const R = IG.R(inv);
      inv.taxNote = ""; $("#taxNote").value = "";
      inv.taxRate = String(R.rate); if (!inv.taxLabel || IG.TAX_NAMES.indexOf(inv.taxLabel) >= 0) inv.taxLabel = R.tax;
      $('[data-f="taxRate"]').value = inv.taxRate; $('[data-f="taxLabel"]').value = inv.taxLabel;
      rateHint(); update(); changed();
      IG.toast(R.rate + "% " + R.tax + " added.", "ok");
    });
    $("#unitSeg").addEventListener("click", (e) => {
      const b = e.target.closest("[data-unit]"); if (!b) return;
      inv.unit = b.dataset.unit; unitLabels(); changed();
    });
    $("#addField").addEventListener("click", () => {
      inv.fields = Array.isArray(inv.fields) ? inv.fields : [];
      if (inv.fields.length >= 6) return IG.toast("You can add up to 6 extra fields.");
      inv.fields.push({ label: "", value: "" }); renderFields(); changed();
      const el = $('#metaExtra [data-fi="' + (inv.fields.length - 1) + '"][data-fk="label"]'); if (el) el.focus();
    });
    $("#metaExtra").addEventListener("input", (e) => {
      const el = e.target.closest("[data-fi]"); if (!el) return;
      const f = inv.fields[+el.dataset.fi]; if (f) { f[el.dataset.fk] = el.value; changed(); }
    });
    $("#metaExtra").addEventListener("click", (e) => {
      const x = e.target.closest("[data-fx]"); if (!x) return;
      inv.fields.splice(+x.dataset.fx, 1); renderFields(); changed();
    });
    document.addEventListener("click", (e) => {
      const li = e.target.closest(".spp-list li");
      if (li) focusStep(li.dataset.step);
    });
    const nsb = $("#nextStep"); if (nsb) nsb.addEventListener("click", (e) => focusStep(e.currentTarget.dataset.step));
    stpBind();
    // typing on a phone: hide the next-step hint, and Enter moves to the next box
    const root = document.documentElement;
    // phones: while the keyboard is up, the bar at the bottom steps aside. The size of the visible page tells
    // whether it is up; the cursor does not, because Android can close the keyboard and leave the cursor in the box.
    const vv = window.visualViewport;
    if (vv) {
      let full = 0, wide = 0;
      const typing = () => {
        const h = vv.height * vv.scale, w = Math.round(vv.width * vv.scale);
        if (w !== wide) { wide = w; full = 0; }
        full = Math.max(full, h);
        const a = document.activeElement;
        root.classList.toggle("is-typing", full - h > 140 && !!a && a.matches("input, textarea"));
      };
      typing(); vv.addEventListener("resize", typing); document.addEventListener("focusout", () => setTimeout(typing, 250));
    }
    $$('#sheet input.fi[data-f]').forEach((el) => el.setAttribute("enterkeyhint", "next"));
    sheet.addEventListener("keydown", (e) => {
      const el = e.target;
      if (e.key !== "Enter" || el.tagName !== "INPUT" || !el.dataset.f || e.isComposing) return;
      const all = $$("#sheet .fi").filter((x) => x.offsetParent !== null && !x.disabled && !x.closest("[inert]") && !x.closest(".client-pick"));
      const nx = all[all.indexOf(el) + 1];
      if (nx) { e.preventDefault(); nx.focus(); }
      else { e.preventDefault(); el.blur(); }
    });
    $("#mDownload").addEventListener("click", downloadPdf);
    $("#sendBtn").addEventListener("click", openSend);
    $("#saveBtn").addEventListener("click", () => saveCloud(false));
    $("#printBtn").addEventListener("click", () => { if (checkReady()) { closeOptions(); window.print(); } });
    $("#previewBtn").addEventListener("click", previewPdf);
    $("#mOptions").addEventListener("click", () => ($("#sidePanel").classList.contains("open") ? closeOptions() : openOptions()));
    $("#spClose").addEventListener("click", closeOptions);
    $("#spScrim").addEventListener("click", closeOptions);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeOptions(); });
    $("#readyClose").addEventListener("click", closeReady);
    $("#readySave").addEventListener("click", () => setTimeout(closeReady, 400));
    $("#readyShare").addEventListener("click", async () => {
      if (!readyFile) return;
      try { await IG.sharePdf(readyFile.blob, readyFile.name, (inv.title || "Invoice") + " " + inv.number); closeReady(); }
      catch (e) { if (e && e.name !== "AbortError") IG.toast("Sharing didn't work here. Use Open PDF instead.", "err"); }
    });
    $("#newBtn").addEventListener("click", newInvoice);
    $("#profileBtn").addEventListener("click", saveProfile);
    $("#sendCancel").addEventListener("click", closeSend);
    $("#sendNow").addEventListener("click", sendNow);
    $("#sendMailApp").addEventListener("click", sendOut);
    const on = (sel, ev, fn) => { const el = $(sel); if (el) el.addEventListener(ev, fn); };
    on("#sendVia", "change", syncVia);
    on("#metaSum", "click", () => { metaTouched = true; metaFold($("#shTop").classList.contains("is-folded")); });
    $$(".more-btn").forEach((b) => b.addEventListener("click", () => {
      const p = b.closest(".party"); p.classList.add("is-more"); b.setAttribute("aria-expanded", "true");
      const f = $(".pf-more .fi", p); if (f) f.focus();
    }));
    on("#sendShare", "click", shareOut);
    on("#sendBlockedLink", "click", () => setTimeout(closeSend, 300));
    on("#readyNext", "click", () => setTimeout(closeReady, 400));
    on("#docType", "change", (e) => setDoc(e.target.value));
    $("#sendLoginLink").addEventListener("click", () => IG.draft.set(inv));

    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
        e.preventDefault();
        saveCloud(false);
      }
    });
  }

  async function start() {
    if (WS()) { wsShell(); document.body.classList.add("app-ready"); }
    bind();
    // warm up the PDF maker: on the first tap in the invoice, or once the page is idle
    const warm = () => IG.loadPdf().catch(() => {});
    $("#create").addEventListener("focusin", warm, { once: true });
    (window.requestIdleCallback || ((f) => setTimeout(f, 2500)))(warm, { timeout: 4000 });
    const params = new URLSearchParams(window.location.search);
    const draft = IG.draft.get();
    if (params.get("new") === "1" || !draft || !draft.items) {
      inv = IG.blankInvoice();
      if (draft && draft.from) { inv.from = draft.from; inv.logo = draft.logo; inv.logoW = draft.logoW; inv.logoH = draft.logoH; }
      if (params.get("new") === "1") { const u = new URL(window.location.href); u.searchParams.delete("new"); window.history.replaceState(null, "", u); }
    } else {
      inv = Object.assign(IG.blankInvoice(), draft);
      if (!inv.tplPicked) inv.template = "classic";
      if (!inv.accentPicked) inv.accent = IG.DEFAULT_ACCENT;
    }
    // ?currency=EUR (from the currency converter) sets the currency of a new invoice
    const pc = (params.get("currency") || "").toUpperCase();
    if (pc && !inv.id && IG.CURRENCIES.some((c) => c[0] === pc)) inv.currency = pc;
    // country pages (UK VAT, GST, ...) open in that country's style
    const pageRegion = ($("#create") && $("#create").dataset.region) || "";
    if (pageRegion && IG.REGIONS[pageRegion] && !inv.id && inv.region !== pageRegion) {
      const old = IG.REGIONS[inv.region] || IG.REGIONS.us, nw = IG.REGIONS[pageRegion];
      inv.region = pageRegion;
      if (!inv.taxLabel || IG.TAX_NAMES.indexOf(inv.taxLabel) >= 0) inv.taxLabel = nw.tax;
      if (inv.currency === old.cur && nw.cur) inv.currency = nw.cur;
      if (IG.REGION_TITLES.indexOf(inv.title) >= 0 && nw.title) inv.title = nw.title;
      if (nw.rate && !(Number(inv.taxRate) > 0) && !inv.taxNote) inv.taxRate = String(nw.rate);
    }
    // keyword pages (quote, receipt, estimate...) open with their own document title
    const pageDoc = ($("#create") && $("#create").dataset.doc) || "";
    if (pageDoc && (!inv.title || IG.DOC_TITLES.indexOf(inv.title) >= 0)) {
      inv.title = pageDoc === "Invoice" ? (IG.R(inv).title || "Invoice") : pageDoc;
      if (!inv.id && IG.isAutoNumber(inv.number) && inv.number.indexOf(IG.docPrefix(inv.title) + "-") !== 0) inv.number = IG.nextNumber(inv.title);
    }
    const pageMode = ($("#create") && $("#create").dataset.mode) || "";
    const pageUnit = ($("#create") && $("#create").dataset.unit) || "";
    if (pageUnit && IG.UNITS[pageUnit]) inv.unit = pageUnit;
    if (pageMode) inv.mode = pageMode;
    if (!Array.isArray(inv.shifts) || !inv.shifts.length) inv.shifts = [IG.blankShift(inv.issueDate)];
    lastKind = IG.docKind((IG.draft.get() || {}).title || "Invoice");
    if (!IG.draft.get()) lastKind = null;
    const pre = IG.store.get("ig_prefill_client", null);
    if (pre) { inv.to = Object.assign({ name: "", email: "", address: "", phone: "" }, pre); IG.store.remove("ig_prefill_client"); }
    fillFields();

    user = await (IG.headerReady || IG.getUser());
    wsHead();
    if (WS()) {
      if (!user) { window.location.replace("/login/?next=" + encodeURIComponent(location.pathname + location.search)); return; }
      $("#who").textContent = user.email;
      $("#avatar").textContent = (user.email || "?").charAt(0).toUpperCase();
      wsSave(inv.id ? "saved" : (inv.from.name.trim() && inv.to.name.trim()) ? "idle" : "need");
    }
    const note = $("#cloudNote");
    if (!IG.cfgReady) { $("#saveBtn").hidden = true; return; }
    if (!user) {
      note.innerHTML = 'Nothing is stored until you download it. <a href="/login/?signup=1">Create a free account</a> to keep your invoices and clients.';
      return;
    }
    note.innerHTML = '<span class="dot"></span>Logged in as <strong>' + esc(user.email) + '</strong>. Changes save to your account automatically. <a href="/dashboard/">Dashboard</a>';
    note.dataset.state = "saved";

    const id = params.get("id"), dup = params.get("dup");
    if (id) {
      const { data, error } = await IG.cloud.from("invoices").select("id,data,status").eq("id", id).maybeSingle();
      if (error || !data) IG.toast("That invoice could not be opened. It may have been deleted.", "err");
      else { inv = Object.assign(IG.blankInvoice(), data.data, { id: data.id, status: data.status }); fillFields(); IG.draft.set(inv); wsHead(); wsSave("saved"); }
    } else if (dup) {
      const { data } = await IG.cloud.from("invoices").select("data").eq("id", dup).maybeSingle();
      if (data) {
        inv = Object.assign(IG.blankInvoice(), data.data, { id: null, status: "draft", number: IG.nextNumber(data.data.title), issueDate: IG.isoDate(new Date()) });
        inv.dueDate = IG.addDays(inv.issueDate, 14);
        fillFields();
      }
    }
    await loadCloudData();
  }

  document.addEventListener("DOMContentLoaded", start);
})();
