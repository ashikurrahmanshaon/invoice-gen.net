# Home page markup for invoice-gen.net (imported by build_pages.py)
# Layout: the generator comes first. A short H1 header, then the invoice
# itself as the form (type straight onto the page) with a sticky side panel
# for download, email, design, colour and currency. Marketing sections below.

def I(path, cls="ico"):
    return ('<svg class="' + cls + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + path + '</svg>')

ICONS = {
    "sparkle": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "download": '<path d="M12 4v11m0 0-4-4m4 4 4-4M5 19h14"/>',
    "send": '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4 18-7z"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "save": '<path d="M5 4h11l3 3v13H5z"/><path d="M8 4v5h7V4M8 20v-6h8v6"/>',
    "print": '<path d="M7 8V4h10v4M7 17H5a1 1 0 0 1-1-1v-6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1h-2"/><path d="M7 14h10v6H7z"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14m-5-5 5 5-5 5"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13 7 4 4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "palette": '<path d="M12 3a9 9 0 0 0 0 18c1.1 0 1.6-.8 1.6-1.6 0-.9-.6-1.3-.6-2.1 0-.9.7-1.5 1.6-1.5H17a4 4 0 0 0 4-4c0-4.9-4-8.8-9-8.8z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10.5" cy="7.5" r="1"/><circle cx="15" cy="7.8" r="1"/>',
    "percent": '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
    "file": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
}

ICONS["eye"] = '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
ICONS["sliders"] = '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>'
ICONS["share"] = '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/>'
ICONS["ext"] = '<path d="M14 4h6v6M20 4l-9 9"/><path d="M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/>'
ICONS["clock"] = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
ICONS["user"] = '<circle cx="12" cy="8" r="3.6"/><path d="M5 20a7 7 0 0 1 14 0"/>'

def fi(path, ph, aria, typ="text", cls="", extra=""):
    t = '' if typ == "text" else f' type="{typ}"'
    return f'<input class="fi {cls}"{t} data-f="{path}" placeholder="{ph}" aria-label="{aria}"{extra}>'

def pf(lab, inner, req=False):
    tag = ' <em>Required</em>' if req else ''
    return f'<label class="pf"><span class="pf-l">{lab}{tag}</span>{inner}</label>'

def ta(path, ph, aria, rows=2, cls=""):
    return f'<textarea class="fi {cls}" rows="{rows}" data-f="{path}" placeholder="{ph}" aria-label="{aria}"></textarea>'

TPLS = [("classic", "Classic"), ("modern", "Modern"), ("minimal", "Minimal")]

# the row of document types above the page; the names match IG.DOC_NAME in assets/js/invoice.js
DOC_TYPES = [("invoice", "Invoice"), ("timesheet", "Timesheet invoice"), ("quote", "Quote"), ("estimate", "Estimate"), ("receipt", "Receipt"),
             ("proforma", "Proforma invoice"), ("credit", "Credit note"), ("po", "Purchase order"), ("commercial", "Commercial invoice")]

def doc_kind(title):
    """Which document type a title means: the same rules as IG.docKind in assets/js/invoice.js."""
    t = (title or "").lower()
    if "proforma" in t or "pro forma" in t: return "proforma"
    if "credit" in t: return "credit"
    if "purchase order" in t or t == "po": return "po"
    if "commercial" in t: return "commercial"
    if "quot" in t: return "quote"
    if "estimate" in t: return "estimate"
    if "receipt" in t: return "receipt"
    return "invoice"

BILL_ICONS = [
    '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z" fill="#a7f3d0"/><path d="M14 3v5h5M12 11v6m0 0-2.5-2.5M12 17l2.5-2.5"/>',
    '<rect x="3" y="4" width="8" height="16" rx="2" fill="#a7f3d0"/><rect x="13" y="4" width="8" height="7" rx="2"/><rect x="13" y="13" width="8" height="7" rx="2" fill="#a7f3d0"/>',
    '<circle cx="12" cy="12" r="9" fill="#a7f3d0"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .9-3 2.1 0 2.9 6 1.4 6 4.3 0 1.2-1.3 2.1-3 2.1-1.4 0-2.6-.6-3.1-1.6M12 6.5v11"/>',
    '<path d="M3 12V5a2 2 0 0 1 2-2h7l9 9-9 9z" fill="#a7f3d0"/><circle cx="8" cy="8" r="1.5"/><path d="m10 15 5-5"/>',
    '<path d="M6 3h12v18l-2-1.5-2 1.5-2-1.5-2 1.5-2-1.5L6 21z" fill="#a7f3d0"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    '<circle cx="12" cy="12" r="9" fill="#a7f3d0"/><path d="M12 7v5l3 2"/>',
    '<rect x="3" y="5" width="18" height="14" rx="2" fill="#a7f3d0"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    '<circle cx="9" cy="8" r="3.5" fill="#a7f3d0"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2A6.5 6.5 0 0 1 21.5 20"/>',
    '<rect x="3" y="11" width="4" height="9" rx="1" fill="#a7f3d0"/><rect x="10" y="7" width="4" height="13" rx="1"/><rect x="17" y="3" width="4" height="17" rx="1" fill="#a7f3d0"/>',
]

# what is included, written as the lines of an invoice: (item, what you get, price)
BILL = [
    ("PDF download", "A clean A4 or US Letter PDF with your logo. No watermark.", "Free"),
    ("Three designs, any colour", "Classic, Modern and Minimal, in six colours or your own brand colour.", "Free"),
    ("150+ currencies, 9 regions", "Pick your region and the invoice follows local rules: VAT, GST, ABN, GSTIN or TRN, the right title and date format.", "Free"),
    ("Tax, discount, shipping", "Name your own tax, give a percent or fixed discount, record part payments.", "Free"),
    ("Quotes, receipts, credit notes, POs", "Pick the document type above the page and the numbering, wording and PDF follow.", "Free"),
    ("Timesheet invoices", 'Add shifts with start, end and break. Hours work themselves out, night shifts too. <a href="/timesheet-invoice/">Try it</a>', "Free"),
    ("Send with Gmail, Outlook or WhatsApp", "The message is written for you. Attach the PDF and send it from your own address.", "Free"),
    ("Saved invoices and clients", "Every invoice kept, clients ready to pick next time.", "Free account"),
    ("Paid and overdue tracking", "See what's been invoiced, paid and still owed.", "Free account"),
]

def build(FAQ, ICON_DL, ICON_SEND, h1="Free Invoice Generator", lead="Create a professional invoice in seconds. Add your logo, then download a polished PDF or send it with Gmail, Outlook or WhatsApp.", doc="Invoice", extra="", mode="", unit="", region="", first=""):
    kind = "timesheet" if mode == "timesheet" else doc_kind(doc)
    # phones: the number and dates start as one line, except where the page is about those boxes
    meta_open = kind in ("receipt", "commercial") or region == "sa"
    # the boxes those pages always show are in the page from the start, so nothing jumps when the script runs
    pay_h = "" if kind == "receipt" else " hidden"
    pos_h = "" if region == "sa" else " hidden"
    doc_opts = "".join(f'<option value="{k}"{" selected" if k == kind else ""}>{n}</option>' for k, n in DOC_TYPES)
    bill_rows = "\n".join(
        f'        <tr{"" if c == "Free" else ' class="is-acct"'}><td><div class="bill-item"><b><span class="bill-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ico}</svg></span>{a}</b><span>{b}</span></div></td><td>{c}</td></tr>'
        for (a, b, c), ico in zip(BILL, BILL_ICONS))
    tpl_buttons = "".join(
        f'<button type="button" class="tpl-btn" data-template="{k}" aria-pressed="false"><span class="tpl-thumb t-{k}" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span>{n}</span></button>'
        for k, n in TPLS)
    faq_html = "\n".join(f'          <details class="qa"><summary>{q}</summary><div class="qa-body"><p>{a}</p></div></details>' for q, a in FAQ)

    out = f"""<section class="gen" id="create" aria-labelledby="gen-title"{(' data-doc="' + doc + '"') if doc else ""}{(' data-mode="' + mode + '"') if mode else ""}{(' data-unit="' + unit + '"') if unit else ""}{(' data-region="' + region + '"') if region else ""}>
  <div class="wrap">
      <div class="gen-head">
        <h1 id="gen-title">{h1}</h1>
        <p class="gen-lead">{lead}</p>
        <p class="gen-lead-m">Free, no sign-up, no watermark. Fill it in below and download a PDF.</p>
      </div><!--/head-->
    <div class="ed">
      <div class="ed-bar">
        <div class="doc-switch"><label for="docType">Document</label><select class="in" id="docType">{doc_opts}</select></div>
        <div class="ed-tools">
          <button class="btn btn-white" id="sendBtn" type="button">{ICON_SEND} Send</button>
          <button class="btn btn-primary" id="downloadBtn" type="button">{ICON_DL} Download PDF</button>
        </div>
      </div>
      <form class="quick" id="quick" autocomplete="off">
        <label for="quickIn">Write it in one line and the invoice fills itself in</label>
        <div class="quick-row"><input class="in" id="quickIn" type="text" maxlength="400" enterkeyhint="done" autocapitalize="sentences" placeholder="Logo design 300 for Acme Ltd" aria-describedby="quickMsg"><button class="btn btn-primary" type="submit">Fill in</button></div>
        <p class="quick-msg" id="quickMsg" role="status"><button type="button" class="link-btn" id="quickTry">Try: website 1200, hosting 5 x 20 for Acme Ltd, tax 10%, due in 14 days</button></p>
      </form>
      <div class="ed-form" id="sheet">
        <div class="sec sec-main is-open" id="stp-from" role="group" aria-labelledby="stp-from-t">
          <div class="sec-h"><i class="sec-n" aria-hidden="true">1</i><b id="stp-from-t">Your business</b></div>
          <div class="sec-b" id="stp-from-b"><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
          <div class="party" data-section="from">
            {pf("Business or your name", fi("from.name", "e.g. Northline Studio", "Your business name", cls="fi-strong", extra=' autocomplete="organization" data-req'), True)}
            {pf("Your email", fi("from.email", "you@example.com", "Your email", "email", extra=' autocomplete="email" inputmode="email"'))}
            <button type="button" class="more-btn" data-more aria-expanded="false">{I(ICONS["plus"])}<span>Add address, phone or tax ID</span></button>
            <div class="pf-more">
            {pf("Your address", ta("from.address", "Street, city, postcode", "Your address"))}
            {pf("Your phone", fi("from.phone", "Optional", "Your phone", "tel", extra=' autocomplete="tel"'))}
            {pf("Tax / VAT ID", fi("from.taxId", "Optional", "Your tax number"))}
            </div>
            <div class="reg-bank" hidden>{pf("Bank details", ta("from.bank", "IBAN, BIC and bank name", "Bank details"))}</div>
          </div>
          <div class="sh-brand" id="shBrand">
            <div class="logo-drop" id="logoDrop" role="button" tabindex="0" aria-label="Change your logo" hidden>
              <img id="logoImg" alt="Your logo" hidden>
              <span class="logo-empty" id="logoHint" hidden></span>
            </div>
            <button type="button" class="logo-remove" id="logoRemove" hidden>Remove logo</button>
            <button type="button" class="add-logo" id="addLogo">{I(ICONS["image"])}<span>Add logo</span><small>optional</small></button>
            <input type="file" id="logoFile" accept="image/png,image/jpeg,image/webp" hidden>
          </div>
          </div></div>
        </div>
        <div class="sec sec-main is-open" id="stp-to" role="group" aria-labelledby="stp-to-t">
          <div class="sec-h"><i class="sec-n" aria-hidden="true">2</i><b id="stp-to-t">Your client</b></div>
          <div class="sec-b" id="stp-to-b"><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
          <div class="party" data-section="to">
            <div class="client-pick" id="clientPick" hidden><select class="fi" id="clientSelect" aria-label="Choose a saved client"></select></div>
            {pf("Client or company name", fi("to.name", "e.g. Acme Ltd", "Client name", cls="fi-strong", extra=' data-req autocomplete="off"'), True)}
            {pf("Client email", fi("to.email", "client@company.com", "Client email", "email", extra=' autocomplete="off" inputmode="email"'))}
            <button type="button" class="more-btn" data-more aria-expanded="false">{I(ICONS["plus"])}<span>Add address or phone</span></button>
            <div class="pf-more">
            {pf("Client address", ta("to.address", "Street, city, postcode", "Client address"))}
            {pf("Client phone", fi("to.phone", "Optional", "Client phone", "tel", extra=' autocomplete="off"'))}
            </div>
            <div class="reg-ctax" hidden>{pf("Client VAT ID", fi("to.taxId", "Needed for business clients", "Client tax number", extra=' autocomplete="off"'))}</div>
            <label class="ship-to"><span id="shipLabel">Work address <small>shown as Ship to</small></span>{ta("shipTo", "Where the work was done (optional)", "Work address")}</label>
          </div>
          </div></div>
        </div>
        <div class="sec sec-main is-open" id="stp-items" role="group" aria-labelledby="stp-items-t">
          <div class="sec-h"><i class="sec-n" aria-hidden="true">3</i><b id="stp-items-t">{"Your shifts" if kind == "timesheet" else "Work or products"}</b></div>
          <div class="sec-b" id="stp-items-b"><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
        <div class="sh-items std-only" data-section="items">
          <div class="items-head" aria-hidden="true"><span>Item</span><span class="h-code" id="hCode">HSN/SAC</span><span id="hQty">Qty</span><span id="hRate">Rate</span><span>Amount</span><span></span></div>
          <div class="item-rows" id="itemRows"></div>
          <p class="items-hint" id="itemsHint"><span>Describe the work, then enter how many and the price. The amount and totals work themselves out. <button type="button" class="link-btn ex-btn" data-example>Show me an example</button></span></p>
          <button type="button" class="add-line" id="addLine">{I(ICONS["plus"])} Add line item</button>
        </div>

        <div class="sh-time ts-only" data-section="items">
          <div class="ts-service">
            <label class="ts-svc"><span>Service</span>{fi("service", "e.g. Kitchen &amp; House Assistance", "Service description", extra=' id="f-service"')}</label>
            <label class="ts-rate"><span>Rate per hour</span>{fi("hourRate", "0.00", "Rate per hour", extra=' id="f-hourRate" inputmode="decimal"')}</label>
          </div>
          <div class="ts-head" aria-hidden="true"><span>Date</span><span>Work type</span><span>Start</span><span>End</span><span>Break</span><span>Hours</span><span></span></div>
          <div class="ts-rows" id="tsRows"></div>
          <datalist id="workTypes"></datalist>
          <p class="items-hint" id="tsHint">Enter the start and end time of each shift. Hours are worked out for you, past midnight too, minus the break. Type over the hours to change them.</p>
          <div class="ts-foot">
            <button type="button" class="add-line" id="addShift">{I(ICONS["plus"])} Add shift</button>
            <div class="ts-sum" aria-live="polite"><span>Total hours <b id="tsHours">0</b></span><span class="ts-x">&times;</span><span id="tsRate">0.00</span><span class="ts-x">=</span><b id="tsAmount">0.00</b></div>
          </div>
        </div>
          </div></div>
        </div>
        <div class="sec sec-opt" id="stp-meta" role="group" aria-labelledby="stp-meta-t">
          <button type="button" class="sec-h" data-sec="meta" aria-expanded="false" aria-controls="stp-meta-b"><b id="stp-meta-t">Number and dates</b><span class="sec-sum" id="sum-meta"></span><svg class="sec-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
          <div class="sec-b" id="stp-meta-b" inert><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
          <div class="sh-title" id="shTitle">
            {pf("Title on the page", fi("title", "Invoice", "Document title", cls="fi-doc"))}
            <div class="sh-meta">
              <label for="f-number">Invoice no.</label>{fi("number", "INV-0001", "Invoice number", extra=' id="f-number" autocomplete="off"')}
              <label for="f-issue">Date</label>{fi("issueDate", "", "Issue date", "date", extra=' id="f-issue"')}
              <label for="f-due">Due date</label>{fi("dueDate", "", "Due date", "date", extra=' id="f-due"')}
              <label for="f-po">PO / ref.</label>{fi("poNumber", "Optional", "PO or reference", extra=' id="f-po"')}
              <div class="meta-region" id="metaRegion">
                <span class="mr-pair"><label for="f-supply" class="reg-supply" hidden>Date of supply</label>{fi("supplyDate", "", "Date of supply", "date", cls="reg-supply", extra=' id="f-supply" hidden')}</span>
                <span class="mr-pair"><label for="f-pay" class="doc-pay"{pay_h}>Paid by</label>{fi("payMethod", "Card, cash, bank transfer…", "Payment method", cls="doc-pay", extra=' id="f-pay" list="payMethods" autocomplete="off"' + pay_h)}</span>
                <span class="mr-pair"><label for="f-payref" class="doc-pay"{pay_h}>Reference</label>{fi("payRef", "Transaction or cheque no.", "Payment reference", cls="doc-pay", extra=' id="f-payref" autocomplete="off"' + pay_h)}</span>
                <span class="mr-pair"><label for="f-pos" class="reg-pos"{pos_h}>Place of supply</label>{fi("placeOfSupply", "State, e.g. Maharashtra (27)", "Place of supply", cls="reg-pos", extra=' id="f-pos"' + pos_h)}</span>
              </div>
              <div class="meta-extra" id="metaExtra"{' data-rows="4"' if kind == "commercial" else ""}></div>
              <datalist id="payMethods"></datalist>
            </div>
            <button type="button" class="add-field" id="addField">+ Add field</button>
          </div>
          </div></div>
        </div>
        <div class="sec sec-opt" id="stp-totals" role="group" aria-labelledby="stp-totals-t">
          <button type="button" class="sec-h" data-sec="totals" aria-expanded="false" aria-controls="stp-totals-b"><b id="stp-totals-t">Tax, discount and payments</b><span class="sec-sum" id="sum-totals"></span><svg class="sec-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
          <div class="sec-b" id="stp-totals-b" inert><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
          <div class="sh-totals" aria-live="polite">
            <div class="t-row"><span>Subtotal</span><b id="tSub"></b></div>
            <div class="t-row t-adj"><span>Discount</span><span class="t-in">{fi("discount", "0", "Discount", extra=' inputmode="decimal"')}<span class="seg seg-xs" role="group" aria-label="Discount type"><button type="button" data-disc="%">%</button><button type="button" data-disc="flat">Fixed</button></span></span><b id="tDisc"></b></div>
            <div class="t-row t-adj"><span class="t-tax">{fi("taxLabel", "Tax", "Tax name", cls="fi-label")}</span><span class="t-in">{fi("taxRate", "0", "Tax rate in percent", extra=' inputmode="decimal"')}<em>%</em></span><b id="tTax"></b></div>
            <div class="t-split" id="tSplit" hidden></div>
            <div class="t-row t-adj"><span>Shipping</span><span class="t-in">{fi("shipping", "0", "Shipping", extra=' inputmode="decimal"')}</span><b id="tShip"></b></div>
            <div class="t-row t-total"><span>Total</span><b id="tTotal"></b></div>
            <div class="t-row t-adj t-paid"><span id="paidLabel">Amount paid</span><span class="t-in">{fi("paid", "0", "Amount already paid", extra=' inputmode="decimal"')}</span><b id="tPaid"></b></div>
            <div class="t-row t-due"><span>Balance due</span><b id="tBal"></b></div>
            <div class="t-row t-adj t-dep" id="depRow" hidden><span>Deposit</span><span class="t-in">{fi("deposit", "0", "Deposit in percent", extra=' inputmode="decimal"')}<em>%</em></span><b id="tDep"></b></div>
            <p class="t-incl" id="tIncl" hidden></p>
            <p class="t-words" id="tWords" hidden></p>
            <p class="t-note" id="tNote" hidden></p>
            <p class="t-docnote" id="tDocNote" hidden></p>
          </div>
          </div></div>
        </div>
        <div class="sec sec-opt" id="stp-pay" role="group" aria-labelledby="stp-pay-t">
          <button type="button" class="sec-h" data-sec="pay" aria-expanded="false" aria-controls="stp-pay-b"><b id="stp-pay-t">Payment QR code</b><span class="sec-sum" id="sum-pay"></span><svg class="sec-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
          <div class="sec-b" id="stp-pay-b" inert><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
          {pf("Your payment link, IBAN or UPI ID", fi("from.payTo", "paypal.me/yourname", "Your payment link, IBAN or UPI ID", extra=' autocapitalize="off" autocorrect="off" spellcheck="false" autocomplete="off" aria-describedby="payHelp"'))}
          <p class="pay-help" id="payHelp">Paste a link from PayPal, Stripe, Wise or any payment page. Your client scans the code with a phone and pays you directly.</p>
          <div class="pay-out" id="payOut" aria-live="polite" hidden></div>
          </div></div>
        </div>
        <div class="sec sec-opt" id="stp-notes" role="group" aria-labelledby="stp-notes-t">
          <button type="button" class="sec-h" data-sec="notes" aria-expanded="false" aria-controls="stp-notes-b"><b id="stp-notes-t">Notes and terms</b><span class="sec-sum" id="sum-notes"></span><svg class="sec-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
          <div class="sec-b" id="stp-notes-b" inert><div class="sec-in">
          <p class="stp-msg" role="alert" hidden></p>
          <div class="sh-notes">
            <span class="sh-label">Notes</span>
            {ta("notes", "Payment details, bank account or a thank-you note", "Notes", 3)}
            <div class="note-chips" role="group" aria-label="Insert payment details">
              <button type="button" class="chip" data-insert="bank">+ Bank transfer</button>
              <button type="button" class="chip" data-insert="online">+ PayPal / Wise</button>
              <button type="button" class="chip" data-insert="link">+ Payment link</button>
            </div>
            <span class="sh-label">Terms</span>
            {ta("terms", "Payment terms", "Terms", 2)}
            <div class="accept-box" id="acceptBox" hidden><span>Accepted by</span><i></i><small>Name, signature and date. This box also prints on the PDF so your client can sign and send it back.</small></div>
          </div>
          </div></div>
        </div>
        <button type="button" class="sec-h sec-look" id="mOptions" aria-controls="sidePanel" aria-expanded="false"><b>Design and currency</b><span class="sec-sum" id="sum-look"></span><svg class="sec-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button>
        <div class="ed-acts">
          <button class="link-btn" data-example type="button">See an example</button>
          <button class="link-btn" id="saveBtn" type="button">Save</button>
          <button class="link-btn" id="previewBtn" type="button">Open PDF</button>
          <button class="link-btn" id="printBtn" type="button">Print</button>
          <button class="link-btn" id="newBtn" type="button">Start a new one</button>
        </div>
        <p class="sp-note" id="cloudNote">Nothing is stored until you download it.</p>
      </div>
      <div class="ed-view"><div class="paper" id="paper" role="region" aria-label="Your invoice, as it will look"></div></div>
    </div>

    <aside class="side-panel" id="sidePanel" aria-label="Invoice options">
      <div class="sp-sheet-head"><span class="sp-grab" aria-hidden="true"></span><b>Design and currency</b><button type="button" class="btn btn-ink btn-sm" id="spClose">Done</button></div>
      <div class="sp-card">
        <h2 class="sp-h std-only" id="tplLabel">Design</h2>
        <p class="sp-sub ts-only ts-design">Timesheet invoices use one clear layout: a summary line, the shift table and the totals side by side.</p>
        <div class="tpl-picker std-only" id="tplPicker" role="group" aria-labelledby="tplLabel">{tpl_buttons}</div>
        <h2 class="sp-h" id="accentLabel">Colour</h2>
        <div class="swatches" id="swatches" role="group" aria-labelledby="accentLabel"></div>
      </div>

      <div class="sp-card">
        <label class="sp-field"><span class="sp-h">Region style</span><select class="in" id="region"></select><small class="sp-sub" id="regionHint"></small></label>
        <div class="reg-rate" id="regRate"></div>
        <div class="sp-field" id="gstWrap" hidden><span class="sp-h" id="gstLabel">GST type</span>
          <div class="seg seg-full" id="gstSeg" role="group" aria-labelledby="gstLabel">
            <button type="button" data-gst="intra" aria-pressed="true">Same state</button>
            <button type="button" data-gst="inter" aria-pressed="false">Other state</button>
          </div>
        </div>
        <label class="sp-field" id="taxNoteWrap" hidden><span class="sp-h">Tax note</span>
          <select class="in" id="taxNote"><option value="">None</option><option value="rc">Reverse charge</option><option value="exempt">VAT exempt (small business)</option></select>
        </label>
        <label class="sp-field"><span class="sp-h">Currency</span><select class="in" id="currency"></select></label>
        <div class="sp-field std-only"><span class="sp-h" id="unitLabel">Bill items by</span>
          <div class="seg seg-full" id="unitSeg" role="group" aria-labelledby="unitLabel">
            <button type="button" data-unit="qty" aria-pressed="true">Quantity</button>
            <button type="button" data-unit="hours" aria-pressed="false">Hours</button>
            <button type="button" data-unit="days" aria-pressed="false">Days</button>
          </div>
        </div>
        <label class="sp-field" id="dueInWrap"><span class="sp-h" id="dueInLabel">Payment due</span>
          <select class="in" id="dueIn">
            <option value="">Custom date</option>
            <option value="0">On receipt</option>
            <option value="7">In 7 days</option>
            <option value="14">In 14 days</option>
            <option value="15">In 15 days</option>
            <option value="30">In 30 days</option>
          </select>
        </label>
        <label class="sp-field" id="statusWrap"><span class="sp-h">Status</span>
          <select class="in" id="status">
            <option value="draft">Draft</option>
            <option value="sent">Sent</option>
            <option value="paid">Paid (adds a PAID stamp)</option>
          </select>
        </label>
        <details class="reg-check" id="regCheck"><summary><span id="regCheckTitle">What this invoice needs</span><b id="regCheckCount"></b></summary><ul id="regCheckList"></ul></details>
        <button type="button" class="link-btn sp-profile" id="profileBtn">{I(ICONS["user"])} Use my details on every new invoice</button>
      </div>
    </aside>
  </div>
</section>

<div class="sp-scrim" id="spScrim" hidden></div>
<nav class="mobile-bar" aria-label="Invoice actions">
  <div class="bar-total"><small id="mTotalL">Balance due</small><b id="mTotal">$0.00</b></div>
  <button class="btn btn-white" id="mPreview" type="button">Preview</button>
  <button class="btn btn-primary mb-main" id="mDownload" type="button">{ICON_DL} <span>Download<span class="mb-x"> PDF</span></span></button>
</nav>

<dialog class="see" id="stpSee" aria-labelledby="stpSeeH">
  <div class="see-top"><h2 id="stpSeeH">Preview</h2><button type="button" class="btn btn-white" id="seeClose">Back to editing</button></div>
  <div class="see-body"><div class="paper" id="paper2"></div></div>
  <div class="see-foot"><button type="button" class="btn btn-white" id="mSend">{ICON_SEND} Send</button><button type="button" class="btn btn-primary" id="seeDown">{ICON_DL} Download</button></div>
</dialog>

<dialog class="modal ready" id="pdfReady" aria-labelledby="readyTitle">
  <div class="modal-body">
    <span class="ready-ico" aria-hidden="true">{I(ICONS["check"])}</span>
    <h2 id="readyTitle">Your PDF is ready</h2>
    <p class="ready-name" id="readyName">invoice.pdf</p>
    <div class="ready-actions">
      <a class="btn btn-primary btn-lg btn-block" id="readySave" href="#" download>{ICON_DL} Save PDF</a>
      <a class="btn btn-white btn-block" id="readyOpen" href="#" target="_blank" rel="noopener">{I(ICONS["ext"])} Open PDF</a>
      <button class="btn btn-white btn-block" id="readyShare" type="button" hidden>{I(ICONS["share"])} Share or save to Files</button>
      <a class="btn btn-white btn-block" id="readyNext" href="#" rel="noopener" hidden>{I(ICONS["ext"])} <span id="readyNextText">Open my email</span></a>
    </div>
    <p class="hint ready-hint" id="readyHint">On iPhone, tap Share, then Save to Files.</p>
  </div>
  <div class="modal-foot"><button class="btn btn-white" id="readyClose" type="button">Close</button></div>
</dialog>

<dialog class="modal" id="sendModal" aria-labelledby="sendTitle">
  <div class="modal-body">
    <h2 id="sendTitle">Send this invoice</h2>
    <p class="form-msg err" id="sendErr" hidden></p>
    <p class="form-msg info" id="sendBlocked" hidden>The PDF is downloaded, but your browser stopped the new tab. <a id="sendBlockedLink" href="#" target="_blank" rel="noopener">Open Gmail</a></p>
    <p class="form-msg ok" id="sendLoginNote" hidden><a id="sendLoginLink" href="/login/?signup=1&amp;next=%2F">Create a free account</a> to send from invoice-gen.net. Your invoice stays here while you sign up. Or use your own email app below.</p>
    <label class="f" id="sendViaWrap"><span class="f-label">Send with</span>
      <select class="in" id="sendVia">
        <option value="gmail">Gmail</option>
        <option value="outlook">Outlook.com or Hotmail</option>
        <option value="office">Outlook for work or school</option>
        <option value="yahoo">Yahoo Mail</option>
        <option value="app">My email app</option>
        <option value="whatsapp">WhatsApp</option>
      </select>
    </label>
    <label class="f" id="sendToWrap"><span class="f-label">Client's email</span><input class="in" id="sendTo" type="email" autocomplete="off" placeholder="client@company.com"></label>
    <label class="f" id="sendSubjectWrap"><span class="f-label">Subject</span><input class="in" id="sendSubject"></label>
    <label class="f"><span class="f-label">Message</span><textarea class="in" id="sendMsg" rows="6"></textarea></label>
    <label class="check-line"><input type="checkbox" id="sendCopy" checked> Send me a copy</label>
    <p class="hint" id="sendHint">The PDF downloads and a new message opens with this text. Attach the PDF and press send.</p>
  </div>
  <div class="modal-foot">
    <button class="btn btn-white" id="sendCancel" type="button">Cancel</button>
    <button class="btn btn-white" id="sendShare" type="button" hidden>{I(ICONS["share"])} Share PDF</button>
    <button class="btn btn-white" id="sendMailApp" type="button">Download PDF and open my email</button>
    <button class="btn btn-primary" id="sendNow" type="button">{ICON_SEND} Send invoice</button>
  </div>
</dialog>

""" + f'''
{extra}<section class="band" id="how" aria-labelledby="how-title">
  <div class="wrap">
    <h2 id="how-title">How it works</h2>
    <ol class="how">
      <li><b>Fill it in</b><span>Type your business, your client and each item. Totals work themselves out.</span></li>
      <li><b>Choose a look</b><span>Pick Classic, Modern or Minimal and a colour. Add your logo if you have one.</span></li>
      <li><b>Download or send</b><span>Save the PDF, print it, or send it with Gmail, Outlook, WhatsApp or your own email app.</span></li>
    </ol>
  </div>
</section>

<section class="band band-line" id="features" aria-labelledby="features-title">
  <div class="wrap feat-wrap">
    <div>
      <h2 id="features-title">What's included</h2>
      <p class="lede">Here is the bill for everything on this page. Two lines need a free account, because we keep your work for you.</p>
    </div>
    <table class="bill">
      <caption class="sr-only">What is included and what each part costs</caption>
      <thead><tr><th scope="col"><div class="bill-item"><b>Item</b><span>What you get</span></div></th><th scope="col">Price</th></tr></thead>
      <tbody>
{bill_rows}
      </tbody>
      <tfoot><tr><th scope="row">Total due</th><td>$0.00</td></tr></tfoot>
    </table>
  </div>
</section>

<section class="band band-line" aria-labelledby="acct-title">
  <div class="wrap split-2 acct">
    <div>
      <h2 id="acct-title">Keep every invoice in one place</h2>
      <p class="lede">With a free account, invoices are saved as you work. Your dashboard shows what's paid, what's outstanding and what's overdue, and keeps a list of your clients.</p>
      <div class="row-btns">
        <a class="btn btn-primary" href="/login/?signup=1">Create free account</a>
        <a class="btn btn-line" href="/login/">Log in</a>
      </div>
    </div>
    <div class="ledger" aria-hidden="true">
      <div class="lg-head"><span>Invoice</span><span>Client</span><span>Amount</span><span>Status</span></div>
      <div><span>INV-0044</span><span>Orbit Labs</span><span>$980.00</span><span class="st st-draft">Draft</span></div>
      <div><span>INV-0043</span><span>Northwind</span><span>$1,900.00</span><span class="st st-sent">Sent</span></div>
      <div><span>INV-0041</span><span>Green Leaf Cafe</span><span>$360.00</span><span class="st st-over">Overdue</span></div>
      <div><span>INV-0040</span><span>Acme Ltd</span><span>$1,250.00</span><span class="st st-paid">Paid</span></div>
    </div>
  </div>
</section>

<section class="band band-line" aria-labelledby="faq">
  <div class="wrap split-2">
    <div>
      <h2 id="faq">Questions</h2>
      <p class="lede">Something else? Email <a href="mailto:support@invoice-gen.net">support@invoice-gen.net</a>.</p>
    </div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

<section class="band band-line" aria-labelledby="guides">
  <div class="wrap">
    <h2 id="guides">Guides</h2>
    <ul class="guides">
      <li><a href="/how-to-make-an-invoice/"><b>How to make an invoice</b><span>What to include, with a checklist.</span></a></li>
      <li><a href="/invoice-template/"><b>Invoice templates</b><span>Free templates you can fill in online.</span></a></li>
      <li><a href="/freelance-invoice/"><b>Freelance invoices</b><span>Hourly or project billing, and getting paid on time.</span></a></li>
      <li><a href="/invoice-vs-receipt/"><b>Invoice vs receipt</b><span>What each one is for, and when to send it.</span></a></li>
      <li><a href="/payment-terms/"><b>Payment terms explained</b><span>Net 30, due on receipt, deposits, with wording to copy.</span></a></li>
      <li><a href="/payment-reminder/"><b>Payment reminder emails</b><span>Three polite to firm emails for unpaid invoices.</span></a></li>
    </ul>
    <h3 class="by-biz-h">Invoice templates by business</h3>
    <ul class="chips-links">
      <li><a href="/contractor-invoice/"><b>Contractors</b></a></li>
      <li><a href="/cleaning-invoice/"><b>Cleaning</b></a></li>
      <li><a href="/consulting-invoice/"><b>Consultants</b></a></li>
      <li><a href="/photography-invoice/"><b>Photographers</b></a></li>
      <li><a href="/self-employed-invoice/"><b>Self-employed</b></a></li>
      <li><a href="/timesheet-invoice/"><b>Restaurant and hourly staff</b></a></li>
    </ul>
  </div>
</section>
'''
    # the guide list uses the same cards as every other list
    import re as _re, card_icons as CARD
    _svg = lambda i: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + i + "</svg>"
    a = out.index('<ul class="guides">'); b = out.index("</ul>", a)
    out = out[:a] + _re.sub(r'<a href="([^"]+)"><b>(.*?)</b><span>(.*?)</span></a>', lambda m: f'<a class="tc" href="{m[1]}">{CARD.icon(m[1], _svg)}<span class="tc-t"><b>{m[2]}</b><small>{m[3]}</small></span></a>', out[a:b].replace('class="guides"', 'class="tool-grid"')) + out[b:]
    if first == "pay":  # the page about payment codes: that part comes first, already open
        a = out.index('        <div class="sec sec-opt" id="stp-pay"'); b = out.index('        <div class="sec sec-opt" id="stp-notes"')
        part = out[a:b]; out = out[:a] + out[b:]
        part = part.replace('class="sec sec-opt"', 'class="sec sec-opt is-open"').replace('aria-expanded="false"', 'aria-expanded="true"', 1).replace(' id="stp-pay-b" inert', ' id="stp-pay-b"')
        out = out.replace('        <div class="sec sec-main is-open" id="stp-from"', part + '        <div class="sec sec-main is-open" id="stp-from"', 1)
    return out
