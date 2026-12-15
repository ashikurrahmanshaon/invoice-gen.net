/* invoice-gen.net — calculators: VAT, GST, sales tax, late fee, due date, hourly rate, margin, invoice emails, invoice numbers */
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const box = document.querySelector("[data-calc]");
  if (!box) return;
  const kind = box.dataset.calc;
  const n = (id) => { const e = $(id); return e ? Math.max(0, parseFloat(String(e.value).replace(/,/g, "")) || 0) : 0; };
  const f2 = (x) => (isFinite(x) ? x : 0).toLocaleString("en", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const pct = (x) => (isFinite(x) ? Math.round(x * 100) / 100 : 0).toLocaleString("en", { maximumFractionDigits: 2 }) + "%";
  const r2 = (x) => Math.round((x + Number.EPSILON) * 100) / 100;
  const set = (id, v) => { const e = $(id); if (e) e.textContent = v; };
  const show = (id, on) => { const e = $(id); if (e) e.closest(".cf").hidden = !on; };
  const segVal = (id) => { const b = document.querySelector("#" + id + ' [aria-pressed="true"]'); return b ? b.dataset.v : ""; };
  const iso = (d) => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  const day = (s) => { const d = new Date((s || iso(new Date())) + "T00:00:00"); return isNaN(d) ? new Date() : d; };
  const pretty = (d) => d.toLocaleDateString("en", { day: "numeric", month: "long", year: "numeric" });

  // the custom-rate box shows only when "Other rate" is picked
  const rateOf = (selId, customId) => {
    const v = $(selId).value; show(customId, v === "custom");
    return v === "custom" ? n(customId) : parseFloat(v) || 0;
  };

  const RUN = {
    vat() {
      const mode = segVal("vMode"), a = n("vAmount"), rate = rateOf("vRate", "vCustom") / 100;
      const net = mode === "add" ? a : a / (1 + rate), vat = r2(net * rate), gross = r2(net + vat);
      set("vNet", f2(r2(net))); set("vVat", f2(vat)); set("vGross", f2(mode === "add" ? gross : a));
      set("vMainL", mode === "add" ? "Total with VAT" : "Price without VAT");
      set("vMain", f2(mode === "add" ? gross : r2(net)));
    },
    gst() {
      const mode = segVal("gMode"), a = n("gAmount"), rate = rateOf("gRate", "gCustom") / 100;
      const net = mode === "add" ? a : a / (1 + rate), tax = r2(net * rate);
      set("gNet", f2(r2(net))); set("gTax", f2(tax)); set("gHalf", f2(r2(tax / 2)) + " + " + f2(r2(tax - r2(tax / 2))));
      set("gGross", f2(mode === "add" ? r2(net + tax) : a));
      set("gMainL", mode === "add" ? "Total with GST" : "GST included");
      set("gMain", f2(mode === "add" ? r2(net + tax) : tax));
    },
    stax() {
      const mode = segVal("sMode"), a = n("sAmount"), rate = n("sRate") / 100;
      const net = mode === "add" ? a : a / (1 + rate), tax = r2(net * rate);
      set("sNet", f2(r2(net))); set("sTax", f2(tax)); set("sGross", f2(mode === "add" ? r2(net + tax) : a));
      set("sMainL", mode === "add" ? "Total with tax" : "Price before tax");
      set("sMain", f2(mode === "add" ? r2(net + tax) : r2(net)));
    },
    late() {
      const type = segVal("lType"), a = n("lAmount"), rate = n("lRate"), fixed = n("lFixed");
      const days = Math.max(0, Math.round((day($("lPaid").value) - day($("lDue").value)) / 864e5));
      const rl = $("lRate").closest(".cf").querySelector(".cf-l"), suf = $("lRate").parentElement.querySelector(".cf-suf");
      rl.textContent = type === "year" ? "Interest per year" : type === "month" ? "Interest per month" : "Late fee";
      if (suf) suf.hidden = type === "flat";
      const charge = days === 0 ? 0 : type === "year" ? r2(a * rate / 100 * days / 365) : type === "month" ? r2(a * rate / 100 * days / 30) : rate;
      const fee = days > 0 ? fixed : 0;
      set("lDays", days + (days === 1 ? " day" : " days")); set("lInt", f2(charge)); set("lFee", f2(fee));
      set("lTotal", f2(r2(a + charge + fee))); set("lMain", f2(r2(charge + fee)));
    },
    due() {
      const start = day($("dDate").value), t = $("dTerms").value, biz = $("dBiz").checked;
      show("dCustom", t === "custom");
      let d = new Date(start);
      if (t === "eom" || t === "eom30") { d = new Date(start.getFullYear(), start.getMonth() + 1, 0); if (t === "eom30") d.setDate(d.getDate() + 30); }
      else if (t === "10th") d = new Date(start.getFullYear(), start.getMonth() + 1, 10);
      else {
        let k = t === "custom" ? Math.round(n("dCustom")) : parseInt(t, 10) || 0;
        if (biz) { while (k > 0) { d.setDate(d.getDate() + 1); if (d.getDay() !== 0 && d.getDay() !== 6) k--; } }
        else d.setDate(d.getDate() + k);
      }
      const left = Math.round((d - day()) / 864e5);
      set("dMain", pretty(d)); set("dWeek", d.toLocaleDateString("en", { weekday: "long" }));
      set("dLeft", left === 0 ? "Due today" : left > 0 ? left + " days to go" : -left + " days overdue");
    },
    email() {
      const t = segVal("eType") || "new", v = (id) => ($(id) && $(id).value.trim()) || "";
      const you = v("eYou") || "[Your name]", client = v("eClient") || "there", no = v("eNum") || "[invoice number]";
      // until the visitor picks a date, the due date suits the email: upcoming for new invoices, past for overdue ones
      if (!$("eDue").dataset.touched) { const d = new Date(); d.setDate(d.getDate() + ({ new: 14, remind: 3, overdue: -7, final: -30, thanks: -2 })[t]); $("eDue").value = iso(d); }
      const amt = v("eAmount") || "[amount]", pay = v("ePay"), dueV = $("eDue").value;
      const due = dueV ? pretty(day(dueV)) : "[due date]";
      const how = pay ? "You can pay by " + pay + "." : "Payment details are on the invoice.";
      const T = {
        new: ["Invoice " + no + " from " + you, "Please find attached invoice " + no + " for " + amt + ", due on " + due + ".\n\n" + how + "\n\nLet me know if you have any questions."],
        remind: ["Reminder: invoice " + no + " is due on " + due, "Just a friendly reminder that invoice " + no + " for " + amt + " is due on " + due + ". I've attached it again for convenience.\n\n" + how + " If you've already paid, please ignore this note."],
        overdue: ["Overdue: invoice " + no + " (" + amt + ")", "Invoice " + no + " for " + amt + " was due on " + due + " and I haven't received payment yet. Could you let me know when it will be paid?\n\n" + how + " I've attached the invoice again."],
        final: ["Final notice: invoice " + no + " is overdue", "This is a final reminder that invoice " + no + " for " + amt + ", due on " + due + ", is still unpaid after earlier reminders.\n\nPlease pay within 7 days. If payment isn't received, late fees may be added as set out in my payment terms. " + how + "\n\nIf there is a problem with the invoice, please reply so we can sort it out."],
        thanks: ["Payment received for invoice " + no + ", thank you", "Thank you for your payment of " + amt + " for invoice " + no + ". It has been received in full.\n\nIt's a pleasure working with you, and I look forward to the next project."]
      }[t];
      const body = "Hi " + client + ",\n\n" + T[1] + "\n\n" + (t === "thanks" ? "Best regards" : "Thank you") + ",\n" + you;
      $("eSubj").value = T[0]; $("eBody").value = body;
      $("eMail").href = "mailto:?subject=" + encodeURIComponent(T[0]) + "&body=" + encodeURIComponent(body);
    },
    num() {
      const v = (id) => ($(id) && $(id).value.trim()) || "";
      const fmt = $("nFmt").value; show("nClient", fmt === "client");
      const pre = v("nPrefix").replace(/\s+/g, "-"), pad = parseInt($("nPad").value, 10) || 4;
      const start = Math.max(0, Math.round(n("nStart"))), count = Math.min(100, Math.max(1, Math.round(n("nCount")) || 1));
      const d = new Date(), yy = String(d.getFullYear()), ym = yy.slice(2) + String(d.getMonth() + 1).padStart(2, "0");
      const mid = fmt === "year" ? yy : fmt === "ym" ? ym : fmt === "client" ? (v("nClient") || "CLIENT").toUpperCase().replace(/\s+/g, "") : "";
      const one = (k) => [pre, mid, String(k).padStart(pad, "0")].filter(Boolean).join("-");
      const list = []; for (let i = 0; i < count; i++) list.push(one(start + i));
      set("nMain", list[0]);
      $("nList").innerHTML = list.map((x) => "<li>" + x.replace(/[<>&"]/g, "") + "</li>").join("");
      $("nList").dataset.all = list.join("\n");
    },
    rate() {
      const weeks = Math.max(1, 52 - n("rWeeks")), hours = n("rHours") * weeks;
      const need = (n("rIncome") + n("rCosts")) * (1 + n("rBuffer") / 100);
      const h = hours ? need / hours : 0;
      set("rMain", f2(r2(h))); set("rDay", f2(r2(h * 8))); set("rBill", Math.round(hours).toLocaleString("en"));
      set("rMonth", f2(r2(h * hours / 12)));
    },
    margin() {
      const mode = segVal("mMode"), cost = n("mCost");
      show("mPrice", mode === "price"); show("mPct", mode !== "price");
      const pl = $("mPct").closest(".cf").querySelector(".cf-l"); pl.textContent = mode === "markup" ? "Target markup" : "Target margin";
      let price = n("mPrice");
      if (mode === "margin") { const m = Math.min(99.99, n("mPct")) / 100; price = cost / (1 - m); }
      if (mode === "markup") price = cost * (1 + n("mPct") / 100);
      const profit = price - cost;
      set("mMain", f2(r2(price))); set("mProfit", f2(r2(profit)));
      set("mMargin", price ? pct(profit / price * 100) : "–"); set("mMarkup", cost ? pct(profit / cost * 100) : "–");
    }
  };

  // sensible starting dates
  const today = iso(new Date());
  if ($("dDate") && !$("dDate").value) $("dDate").value = today;
  if ($("lPaid") && !$("lPaid").value) $("lPaid").value = today;
  if ($("lDue") && !$("lDue").value) { const d = new Date(); d.setDate(d.getDate() - 30); $("lDue").value = iso(d); }

  if ($("eDue")) $("eDue").addEventListener("input", () => { $("eDue").dataset.touched = "1"; });
  // copy buttons for the email and number tools
  const copyText = async (text, btn) => {
    try { await navigator.clipboard.writeText(text); } catch (e) { const t = document.createElement("textarea"); t.value = text; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); } catch (x) { /* ignore */ } t.remove(); }
    const old = btn.textContent; btn.textContent = "Copied"; setTimeout(() => { btn.textContent = old; }, 1500);
  };
  if ($("eCopy")) $("eCopy").addEventListener("click", (e) => copyText("Subject: " + $("eSubj").value + "\n\n" + $("eBody").value, e.currentTarget));
  if ($("nCopy")) $("nCopy").addEventListener("click", (e) => copyText($("nList").dataset.all || "", e.currentTarget));
  const run = () => { try { RUN[kind](); } catch (e) { /* keep the page usable */ } };
  box.addEventListener("input", run);
  box.addEventListener("change", run);
  box.addEventListener("click", (e) => {
    const b = e.target.closest(".seg [data-v]"); if (!b) return;
    b.parentElement.querySelectorAll("[data-v]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    run();
  });
  run();
})();
