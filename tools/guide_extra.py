# Extra sections and FAQs for the thin guide pages (added 2026-12-17).
# EXTRA[path] = (html appended to the body, [(question, answer), ...])
import html as _h

EXTRA = {
"/how-to-make-an-invoice/": ("""
  <h2>How to create an invoice in Word, Excel or Google Docs</h2>
  <p>You can build an invoice in any word processor or spreadsheet. Make a header with your details, a table for the lines, and formulas for the totals. It works, but you must change the number and dates by hand each time, check the sums yourself and export a PDF. Most mistakes on invoices, like a repeated number or a wrong total, come from copying an old file.</p>
  <p>An online <a href="/">invoice generator</a> does the same job with fewer steps: it counts the numbers up, does the maths, and gives you a clean PDF. On invoice-gen.net it is free, with no sign-up and no watermark.</p>

  <h2>Invoice rules that change by country</h2>
  <ul>
    <li><b>UK:</b> a VAT invoice needs your VAT number, the VAT rate and amount per item, and the total without VAT. See the <a href="/uk-invoice-template/">UK invoice template</a>.</li>
    <li><b>EU:</b> both VAT numbers are needed for business-to-business sales, and "reverse charge" when the buyer accounts for the VAT. See the <a href="/eu-vat-invoice/">EU VAT invoice</a>.</li>
    <li><b>Australia:</b> a tax invoice needs your ABN and, for sales of A$1,000 or more, the buyer's identity. See the <a href="/blog/tax-invoice/">tax invoice guide</a>.</li>
    <li><b>India:</b> a GST invoice needs GSTINs, HSN or SAC codes and the place of supply. See the <a href="/gst-invoice-india/">GST invoice</a>.</li>
    <li><b>US:</b> there is no federal invoice format, but add sales tax where your state requires it. See the <a href="/sales-tax-calculator/">sales tax calculator</a>.</li>
  </ul>

  <h2>Common invoice mistakes</h2>
  <ul>
    <li>Reusing or skipping an <a href="/invoice-number/">invoice number</a>.</li>
    <li>No due date, so the client pays "when they get to it".</li>
    <li>Vague lines like "Work done". Write what the client will recognise.</li>
    <li>Missing payment details, so the client has to email you to ask.</li>
    <li>Charging VAT or GST when you are not registered for it.</li>
    <li>Sending it to a person who cannot approve payment. Ask who handles invoices.</li>
  </ul>

  <h2>After you send it</h2>
  <p>Send the PDF with a short email: what it is for, the amount and the due date. The <a href="/invoice-email-template/">invoice email generator</a> writes one for you. If the date passes, send a polite <a href="/payment-reminder/">payment reminder</a>, then add a late fee only if your terms said so; the <a href="/late-fee-calculator/">late fee calculator</a> works out the amount.</p>
""", [
  ("How do I make an invoice for free?", "Open the free invoice generator on invoice-gen.net, fill in your details, your client and the work, then download the PDF. There is no sign-up and no watermark."),
  ("What is the easiest way to create an invoice?", "Use an online invoice generator. It numbers the invoice, does the maths and makes a PDF, so you only type your details and the work once."),
  ("Can I make an invoice without a business?", "Yes. Self-employed people and freelancers can invoice under their own name. Add your name, address and how to pay. See the self-employed invoice template."),
  ("What should an invoice number look like?", "Any unique number that goes up in order, such as INV-0001, INV-0002. Never reuse one."),
  ("Do I need to add tax to my invoice?", "Only if you are registered for VAT, GST or sales tax where you work. If you are not, leave tax at 0%."),
]),

"/how-to-write-a-quote/": ("""
<h2>A sample quote for a job</h2>
<p>This is a quote from a painter for one room. Copy the layout for your own trade.</p>
<table>
<thead><tr><th>Line</th><th>Qty</th><th>Price</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Prepare walls: fill cracks, sand, mask</td><td>1</td><td>180.00</td><td>180.00</td></tr>
<tr><td>Paint walls, 2 coats, colour chosen by client</td><td>42 m²</td><td>9.50</td><td>399.00</td></tr>
<tr><td>Paint ceiling, 2 coats, white</td><td>16 m²</td><td>8.00</td><td>128.00</td></tr>
<tr><td>Paint and materials</td><td>1</td><td>145.00</td><td>145.00</td></tr>
<tr><td colspan="3"><b>Total</b></td><td><b>852.00</b></td></tr>
</tbody>
</table>
<p>Valid until: 30 days from the date of the quote. Not included: moving heavy furniture, repairs to plaster. Deposit: 30% to book the date.</p>

<h2>How to price a job</h2>
<p>Most quotes are built the same way: <b>time × your rate + materials + a margin</b>.</p>
<ol>
<li><b>Estimate the hours</b> honestly, then add 10–20% for things that always take longer.</li>
<li><b>Use your hourly rate.</b> Not sure what to charge? The <a href="/hourly-rate-calculator/">hourly rate calculator</a> works it out from what you need to earn.</li>
<li><b>Add materials</b> at cost, plus a mark-up if that is normal in your trade.</li>
<li><b>Check your margin</b> with the <a href="/profit-margin-calculator/">profit margin calculator</a> so the job is worth doing.</li>
</ol>

<h2>Quote, estimate or proforma: which do you need?</h2>
<table>
<thead><tr><th>Document</th><th>What it means</th></tr></thead>
<tbody>
<tr><td>Quote</td><td>A fixed price for a set piece of work. If the client accepts, you are expected to keep to it.</td></tr>
<tr><td>Estimate</td><td>Your best guess. The final bill can change. Use the <a href="/estimate-maker/">estimate maker</a>.</td></tr>
<tr><td>Proforma invoice</td><td>A preview of the invoice, often for customs or for payment before delivery. See <a href="/proforma-invoice/">proforma invoice</a>.</td></tr>
</tbody>
</table>

<h2>Mistakes that lose jobs</h2>
<ul>
<li>One lump sum with no breakdown. Clients compare quotes line by line.</li>
<li>No valid-until date, so an old price gets held against you months later.</li>
<li>Slow replies. A quote sent the same day often wins over a cheaper one sent a week later.</li>
<li>Hidden extras that appear on the invoice. Put them in the quote or in the "not included" note.</li>
</ul>
""", [
  ("How do I write a quote for a job?", "Add your details and the client's, a quote number and date, a valid-until date, one line per part of the work with quantity and price, tax, the total, what is not included, and how to accept."),
  ("How long should a quote be valid?", "30 days is common. Use 7 to 14 days when material prices change quickly."),
  ("Is a quote legally binding?", "In many countries an accepted quote is treated as a fixed price agreement. An estimate is not. Check the rules where you work."),
  ("What is the difference between a quote and an estimate?", "A quote is a fixed price; an estimate is an approximate one that can change."),
  ("Can I turn a quote into an invoice?", "Yes. When the client accepts, open the generator, switch the document type to Invoice and keep the same lines."),
]),

"/invoice-number/": ("""
<h2>Examples you can copy</h2>
<table>
<thead><tr><th>Format</th><th>First invoices</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>Simple sequence</td><td>INV-0001, INV-0002, INV-0003</td><td>Most freelancers and small businesses</td></tr>
<tr><td>Year + sequence</td><td>INV-2026-001, INV-2026-002</td><td>Seeing the year at a glance; restarting each year</td></tr>
<tr><td>Year and month</td><td>2026-03-001, 2026-03-002</td><td>Businesses that send many invoices a month</td></tr>
<tr><td>Client code</td><td>ACME-001, ACME-002</td><td>A few large clients billed often</td></tr>
<tr><td>Project code</td><td>WEB12-01, WEB12-02</td><td>Milestone billing on long projects</td></tr>
</tbody>
</table>
<p>Want a list ready to use? The <a href="/invoice-number-generator/">invoice number generator</a> makes the next numbers in any of these formats.</p>

<h2>What is an invoice number?</h2>
<p>An invoice number is a unique reference given to each invoice you send. It lets you find the invoice later, lets the client match their payment to it, and gives the tax office an unbroken record of your sales. Put it near the top of the invoice, and ask clients to use it as the payment reference.</p>

<h2>Where do I find the invoice number?</h2>
<p>On an invoice you received, it is usually at the top right, next to the date, labelled "Invoice no.", "Invoice #" or "Reference". On your own invoices, put it in the same place so it is easy to spot.</p>

<h2>Can I start at a number other than 1?</h2>
<p>Yes. Many new businesses start at 100 or 1001 so they don't look brand new. What matters is that each number after that goes up by one and is never used twice.</p>

<h2>Invoice number vs PO number vs receipt number</h2>
<ul>
<li><b>Invoice number:</b> yours, on the invoice you send.</li>
<li><b>PO (purchase order) number:</b> the client's, from their system. Add it to your invoice when they give you one, or it may not get paid.</li>
<li><b>Receipt number:</b> on a receipt, to show a payment was received. Keep a separate count, such as REC-0001.</li>
</ul>
""", [
  ("What is an invoice number?", "A unique reference on each invoice you send, usually a sequence like INV-0001, so you, your client and the tax office can find it."),
  ("How do I create an invoice number?", "Pick a format, such as INV-0001, and add one for every new invoice. Never reuse a number. The invoice number generator can list the next ones for you."),
  ("Can two invoices have the same number?", "No. Every invoice needs its own number. If you made a mistake, cancel the invoice or issue a credit note, and use the next number for the new one."),
  ("Should invoice numbers restart every year?", "You can, if the year is part of the number (INV-2026-001). Otherwise keep counting up."),
  ("Where does the invoice number go?", "Near the top of the invoice, usually at the top right next to the date."),
]),
}

EXTRA["/invoice-template-word/"] = ("", [
  ("Is there an invoice template in Word?", "Yes. Download the free .docx invoice template on this page. It opens in Microsoft Word, Google Docs and LibreOffice."),
  ("How do I make an invoice in Word?", "Open the template, replace the text in brackets with your details and your client's, list the work with prices, add the total and payment details, then save it as a PDF."),
  ("Can I add my logo?", "Yes. Click at the top left of the template and choose Insert, Pictures."),
  ("Is the Word template free?", "Yes. Free to download and use as often as you like, with no sign-up."),
])
EXTRA["/invoice-template-excel/"] = ("", [
  ("Does the Excel invoice template calculate totals?", "Yes. Line amounts, subtotal, tax and total due are worked out by formulas when you type the quantity and rate."),
  ("Does it work in Google Sheets?", "Yes. Upload the .xlsx to Google Drive and open it with Google Sheets. The formulas keep working."),
  ("How do I change the tax rate?", "Type your rate as a number in the Tax rate % cell, for example 20 for 20% VAT or 10 for 10% GST."),
  ("Is the Excel template free?", "Yes, free with no sign-up."),
])
EXTRA["/blank-invoice-template/"] = ("", [
  ("Where can I get a blank invoice to print?", "Download the free blank invoice PDF on this page and print it on A4 or US Letter paper."),
  ("Is a handwritten invoice valid?", "In most countries, yes, as long as it shows the required details: who you are, who you bill, a unique number, the date, what you sold and the amount."),
  ("Can I fill in the PDF on my computer?", "The PDF is made for printing. To type it, use the Word template or fill in the online invoice template, which gives you a finished PDF."),
  ("Is it free?", "Yes. Free to download and print."),
])


def faq_html(faqs):
    items = "".join(f'<details class="qa"><summary>{_h.escape(q)}</summary><div class="qa-body"><p>{_h.escape(a)}</p></div></details>' for q, a in faqs)
    return f'<h2>Questions</h2>\n<div class="faq">{items}</div>'


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def extra_for(path):
    if path not in EXTRA:
        return "", []
    body, faqs = EXTRA[path]
    return body + "\n" + faq_html(faqs), [faq_ld(faqs)]


TOP = {"/how-to-make-an-invoice/": """  <h2>A finished invoice, line by line</h2>
  <p>Here is what a simple invoice from a freelance web designer looks like. Use it as a model for your own.</p>
  <figure class="inv-mock" aria-label="Example invoice">
    <div class="im-top"><div><p class="im-biz">Sara Khan Design</p><p class="im-sm">12 Park Road, London<br>sara@example.com</p></div><div class="im-right"><p class="im-title">INVOICE</p><p class="im-sm">No. <b>INV-0042</b><br>Issued 1 Mar 2026<br>Due 15 Mar 2026</p></div></div>
    <div class="im-to"><p class="im-lab">Bill to</p><p><b>Northwind Ltd</b><br>accounts@northwind.example</p></div>
    <table class="im-lines"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
    <tbody><tr><td>Homepage design</td><td>1</td><td>900.00</td><td>900.00</td></tr><tr><td>Extra page templates</td><td>3</td><td>150.00</td><td>450.00</td></tr></tbody></table>
    <div class="im-tot"><p><span>Subtotal</span><span>1,350.00</span></p><p><span>VAT 20%</span><span>270.00</span></p><p class="im-due"><span>Total due</span><span>£1,620.00</span></p></div>
    <p class="im-pay"><b>How to pay:</b> bank transfer, use INV-0042 as the reference. VAT applies only if you are VAT registered.</p>
  </figure>

"""}

def top_for(path):
    return TOP.get(path, "")
