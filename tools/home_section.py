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
DOC_CHIPS = [("invoice", "Invoice", ""), ("timesheet", "Timesheet", "Timesheet invoice: bill by shifts and hours"), ("quote", "Quote", ""), ("estimate", "Estimate", ""), ("receipt", "Receipt", "")]
# the less common types sit in one more choice at the end of the row
DOC_MORE = [("proforma", "Proforma invoice"), ("credit", "Credit note"), ("po", "Purchase order"), ("commercial", "Commercial invoice")]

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

def build(FAQ, ICON_DL, ICON_SEND, h1="Free Invoice Generator", lead="Create a professional invoice in seconds. Add your logo, then download a polished PDF or send it with Gmail, Outlook or WhatsApp.", doc="Invoice", extra="", mode="", unit="", region=""):
    kind = "timesheet" if mode == "timesheet" else doc_kind(doc)
    # phones: the number and dates start as one line, except where the page is about those boxes
    meta_open = kind in ("receipt", "commercial") or region == "sa"
    # the boxes those pages always show are in the page from the start, so nothing jumps when the script runs
    pay_h = "" if kind == "receipt" else " hidden"
    pos_h = "" if region == "sa" else " hidden"
    doc_chips = "".join(
        f'<button type="button" class="chip" data-doc="{k}" style="--n:{i}" aria-pressed="{"true" if k == kind else "false"}"{(' aria-label="' + full + '" title="' + full + '"') if full else ""}>{n}</button>'
        for i, (k, n, full) in enumerate(DOC_CHIPS))
    more_on = kind in dict(DOC_MORE)
    doc_chips += (f'<select class="chip doc-more{" is-on" if more_on else ""}" id="docMore" style="--n:{len(DOC_CHIPS)}" aria-label="More document types">'
                  + f'<option value=""{"" if more_on else " selected"}>More</option>'
                  + "".join(f'<option value="{k}"{" selected" if k == kind else ""}>{n}</option>' for k, n in DOC_MORE) + '</select>')
    bill_rows = "\n".join(
        f'        <tr{"" if c == "Free" else ' class="is-acct"'}><td><div class="bill-item"><b><span class="bill-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ico}</svg></span>{a}</b><span>{b}</span></div></td><td>{c}</td></tr>'
        for (a, b, c), ico in zip(BILL, BILL_ICONS))
    tpl_buttons = "".join(
        f'<button type="button" class="tpl-btn" data-template="{k}" aria-pressed="false"><span class="tpl-thumb t-{k}" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span>{n}</span></button>'
        for k, n in TPLS)
    faq_html = "\n".join(f'          <details class="qa"><summary>{q}</summary><div class="qa-body"><p>{a}</p></div></details>' for q, a in FAQ)

    return f"""<section class="gen" id="create" aria-labelledby="gen-title"{(' data-doc="' + doc + '"') if doc else ""}{(' data-mode="' + mode + '"') if mode else ""}{(' data-unit="' + unit + '"') if unit else ""}{(' data-region="' + region + '"') if region else ""}>
  <div class="wrap gen-grid">
    <div class="sheet-col">
      <div class="gen-head">
        <h1 id="gen-title">{h1}</h1>
        <p class="gen-lead">{lead}</p>
        <p class="gen-lead-m">Free, no sign-up, no watermark. Fill it in below and download a PDF.</p>
      </div><!--/head-->
      <div class="doc-switch" id="docSwitch" role="group" aria-label="Document type">{doc_chips}</div>
      <div class="stp-list" id="stpList">
        <button type="button" class="stp-row is-next" data-stp="from"><i class="stp-ico" aria-hidden="true"></i><span><b>Add your business</b><small>Your name or company</small></span><em>Edit</em></button>
        <button type="button" class="stp-row" data-stp="to"><i class="stp-ico" aria-hidden="true"></i><span><b>Add your client</b><small>Who is paying you</small></span><em>Edit</em></button>
        <div id="stpItems"><button type="button" class="stp-row" data-stp="items" data-add><i class="stp-ico" aria-hidden="true"></i><span><b>{"Add your shifts" if kind == "timesheet" else "Add work or products"}</b><small>{"Hours and rate per hour" if kind == "timesheet" else "Description and price"}</small></span><em>Edit</em></button></div>
      </div>
      <div class="stp-more">
        <button type="button" class="link-btn" data-stp="meta">Number and dates</button>
        <button type="button" class="link-btn" data-stp="totals">Tax and discount</button>
        <button type="button" class="link-btn" data-stp="notes">Notes and terms</button>
        <button type="button" class="link-btn" id="mOptions" aria-controls="sidePanel" aria-expanded="false">Design and currency</button>
      </div>
      <div class="stp-bar">
        <div class="stp-total"><small id="stpTotalL">Balance due</small><b id="stpTotal">$0.00</b></div>
        <button class="btn btn-white btn-lg" id="sendBtn" type="button">{ICON_SEND} Send</button>
        <button class="btn btn-primary btn-lg" id="downloadBtn" type="button">{ICON_DL} Download PDF</button>
      </div>
      <div class="stp-acts">
        <button class="link-btn" id="saveBtn" type="button">{I(ICONS["save"])}<span>Save</span></button>
        <button class="link-btn" id="previewBtn" type="button">{I(ICONS["eye"])}<span>Open PDF</span></button>
        <button class="link-btn" id="printBtn" type="button">{I(ICONS["print"])}<span>Print</span></button>
        <button class="link-btn" id="newBtn" type="button">{I(ICONS["plus"])}<span>New</span></button>
        <button class="link-btn" data-example type="button">{I(ICONS["sparkle"]) if "sparkle" in ICONS else ""}<span>See an example</span></button>
      </div>
      <p class="sp-note" id="cloudNote">Nothing is stored until you download it.</p>
      <div class="sheet t-classic" id="sheet">
        <dialog class="stp-dlg" id="stp-from" aria-labelledby="stp-from-h">
          <div class="stp-top"><h2 id="stp-from-h">Your business</h2></div>
          <p class="stp-msg" role="alert" hidden></p>
          <div class="stp-body">
          <div class="party" data-section="from">
            <span class="sh-label"><span class="sh-step"><i>1</i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg></span>From <small>your business</small></span>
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
            <button type="button" class="brand-word" id="brandWord" aria-label="Edit your business name"><b id="brandName">Your business</b></button>
            <button type="button" class="add-logo" id="addLogo">{I(ICONS["image"])}<span>Add logo</span><small>optional</small></button>
            <input type="file" id="logoFile" accept="image/png,image/jpeg,image/webp" hidden>
          </div>
          </div>
          <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Done</button></div>
        </dialog>
        <dialog class="stp-dlg" id="stp-to" aria-labelledby="stp-to-h">
          <div class="stp-top"><h2 id="stp-to-h">Your client</h2></div>
          <p class="stp-msg" role="alert" hidden></p>
          <div class="stp-body">
          <div class="party" data-section="to">
            <span class="sh-label"><span class="sh-step"><i>2</i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg></span><span id="toWord">Bill to</span> <small>your client</small></span>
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
          </div>
          <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Done</button></div>
        </dialog>
        <dialog class="stp-dlg" id="stp-items" aria-labelledby="stp-items-h">
          <div class="stp-top"><h2 id="stp-items-h">{"Your shifts" if kind == "timesheet" else "Work or products"}</h2></div>
          <p class="stp-msg" role="alert" hidden></p>
          <div class="stp-body">
        <div class="sh-items std-only" data-section="items">
          <span class="sh-label"><span class="sh-step"><i>3</i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg></span>Items <small>what you are charging for</small></span>
          <div class="items-head" aria-hidden="true"><span>Item</span><span class="h-code" id="hCode">HSN/SAC</span><span id="hQty">Qty</span><span id="hRate">Rate</span><span>Amount</span><span></span></div>
          <div class="item-rows" id="itemRows"></div>
          <p class="items-hint" id="itemsHint"><span>Describe the work, then enter how many and the price. The amount and totals work themselves out. <button type="button" class="link-btn ex-btn" data-example>Show me an example</button></span></p>
          <button type="button" class="add-line" id="addLine">{I(ICONS["plus"])} Add line item</button>
        </div>

        <div class="sh-time ts-only" data-section="items">
          <span class="sh-label"><span class="sh-step"><i>3</i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg></span>Timesheet <small>each shift you worked</small></span>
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

          </div>
          <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Done</button></div>
        </dialog>
        <dialog class="stp-dlg" id="stp-meta" aria-labelledby="stp-meta-h">
          <div class="stp-top"><h2 id="stp-meta-h">Number and dates</h2></div>
          <p class="stp-msg" role="alert" hidden></p>
          <div class="stp-body">
          <div class="sh-title" id="shTitle">
            {fi("title", "Invoice", "Document title", cls="fi-doc")}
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
          </div>
          <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Done</button></div>
        </dialog>
        <dialog class="stp-dlg" id="stp-totals" aria-labelledby="stp-totals-h">
          <div class="stp-top"><h2 id="stp-totals-h">Tax, discount and payments</h2></div>
          <p class="stp-msg" role="alert" hidden></p>
          <div class="stp-body">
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
          </div>
          <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Done</button></div>
        </dialog>
        <dialog class="stp-dlg" id="stp-notes" aria-labelledby="stp-notes-h">
          <div class="stp-top"><h2 id="stp-notes-h">Notes and terms</h2></div>
          <p class="stp-msg" role="alert" hidden></p>
          <div class="stp-body">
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
          </div>
          <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Done</button></div>
        </dialog>
      </div>
    </div>
    <div class="paper-col"><div class="paper-wrap"><div class="paper" id="paper" role="region" aria-label="Your invoice, as it will look"></div></div></div>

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
  <div class="stp-total"><small id="mTotalL">Balance due</small><b id="mTotal">$0.00</b></div>
  <button class="mb-btn" id="mPreview" type="button">{I(ICONS["eye"])}<span>Preview</span></button>
  <button class="mb-btn" id="mSend" type="button">{ICON_SEND}<span>Send</span></button>
  <button class="btn btn-primary mb-main" id="mDownload" type="button">{ICON_DL} <span>Download<span class="mb-x"> PDF</span></span></button>
</nav>

<dialog class="stp-dlg stp-see" id="stpSee" aria-labelledby="stpSeeH">
  <div class="stp-top"><h2 id="stpSeeH">Preview</h2></div>
  <div class="stp-body"><div class="paper" id="paper2"></div></div>
  <div class="stp-foot"><button type="button" class="btn btn-primary btn-lg btn-block" data-stp-close>Back to editing</button></div>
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
      <li><span class="how-art" aria-hidden="true"><svg viewBox="0 0 132 104" fill="none" stroke-linecap="round" stroke-linejoin="round"><rect x="34" y="15" width="58" height="76" rx="6" fill="#a7f3d0"/><rect x="28" y="9" width="58" height="76" rx="6" fill="#fff" stroke="#0f172a" stroke-width="2"/><rect x="37" y="19" width="18" height="6" rx="2" fill="#059669"/><path class="a-ln" style="--d:.1s" d="M37 36h40" stroke="#cbd5e1" stroke-width="3"/><path class="a-ln" style="--d:.25s" d="M37 45h40" stroke="#cbd5e1" stroke-width="3"/><path class="a-ln" style="--d:.4s" d="M37 54h22" stroke="#cbd5e1" stroke-width="3"/><rect class="a-ln" style="--d:.6s" x="37" y="66" width="40" height="10" rx="3" fill="#0f172a"/><g class="a-fly" style="--d:.15s"><path d="M80 59 103 36l9 9-23 23-12 3z" fill="#fff"/><path d="M83 62 106 39l9 9-23 23-12 3z" fill="#fbbf24"/><path d="M80 59 103 36l9 9-23 23-12 3zM97 42l9 9M80 59l9 9" stroke="#0f172a" stroke-width="2"/></g></svg></span><b>Fill it in</b><span>Type your business, your client and each item. Totals work themselves out.</span></li>
      <li><span class="how-art" aria-hidden="true"><svg viewBox="0 0 132 104" fill="none" stroke-linecap="round" stroke-linejoin="round"><g transform="rotate(-9 46 52)"><rect x="22" y="17" width="50" height="66" rx="6" fill="#a7f3d0" stroke="#0f172a" stroke-width="2"/><path d="M30 30h16M30 41h30M30 50h30" stroke="#34d399" stroke-width="3"/></g><rect x="50" y="14" width="52" height="70" rx="6" fill="#fff" stroke="#0f172a" stroke-width="2"/><path d="M51 21a6 6 0 0 1 6-6h38a6 6 0 0 1 6 6v11H51z" fill="#0f172a"/><path d="M58 23h14" stroke="#fff" stroke-width="3"/><path d="M58 44h36M58 53h36M58 62h20" stroke="#cbd5e1" stroke-width="3"/><circle class="a-pop" style="--d:.35s" cx="92" cy="82" r="10" fill="#059669" stroke="#0f172a" stroke-width="2"/><circle class="a-pop" style="--d:.5s" cx="107" cy="72" r="10" fill="#fbbf24" stroke="#0f172a" stroke-width="2"/><circle class="a-pop" style="--d:.65s" cx="113" cy="89" r="10" fill="#fff" stroke="#0f172a" stroke-width="2"/></svg></span><b>Choose a look</b><span>Pick Classic, Modern or Minimal and a colour. Add your logo if you have one.</span></li>
      <li><span class="how-art" aria-hidden="true"><svg viewBox="0 0 132 104" fill="none" stroke-linecap="round" stroke-linejoin="round"><rect x="26" y="21" width="52" height="68" rx="6" fill="#a7f3d0"/><rect x="20" y="15" width="52" height="68" rx="6" fill="#fff" stroke="#0f172a" stroke-width="2"/><path d="M29 28h20M29 37h34" stroke="#cbd5e1" stroke-width="3"/><g class="a-pop" style="--d:.2s"><circle cx="46" cy="61" r="13" fill="#059669" stroke="#0f172a" stroke-width="2"/><path d="M46 54v13m0 0-5-5m5 5 5-5" stroke="#fff" stroke-width="2.4"/></g><path d="M78 67c5 7 11 10 18 10" stroke="#0f172a" stroke-width="2" stroke-dasharray="1 6"/><g class="a-fly" style="--d:.45s"><path d="M82 45 120 26 107 68l-9-13z" fill="#fff"/><path d="M85 48 123 29 110 71l-9-13z" fill="#fbbf24"/><path d="M82 45 120 26 107 68l-9-13zM98 55l22-29" stroke="#0f172a" stroke-width="2"/></g></svg></span><b>Download or send</b><span>Save the PDF, print it, or send it with Gmail, Outlook, WhatsApp or your own email app.</span></li>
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
