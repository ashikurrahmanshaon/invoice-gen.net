# Blog articles at the addresses Google already ranks from the old site (imported by build_pages.py).
# Each post: slug, title, description, h1, date published, body html, faq [(q, a)], related [(url, text)]
# "date" is the day the article first went live on this site and never moves afterwards.
# The "Updated ..." date is worked out by the build from what actually changed (tools/page_dates.py).

GEN = '<p><a class="btn btn-primary" href="/">Open the free invoice generator</a></p>'

POSTS = [
dict(slug="how-to-invoice-for-mileage-reimbursement", date="2026-11-27",
 title="How to Invoice for Mileage Reimbursement (with Example) | invoice-gen.net",
 desc="How to bill a client for mileage: what to record, how to work out the amount per mile or km, how to show it on the invoice, and an example line you can copy.",
 h1="How to invoice for mileage reimbursement",
 body="""<p class="lede">If your contract lets you charge for travel, mileage goes on your invoice as its own line: the trips, the distance and the rate. Here is how to do it so your client can check it and approve it quickly.</p>
<h2>1. Agree the rate before you travel</h2>
<p>Mileage is only billable if your contract or quote says so. Agree the rate per mile or per kilometre in writing. Many businesses use their tax office's standard rate, because it is easy to justify:</p>
<ul>
<li><b>United States:</b> the IRS standard mileage rate for business, which changes every year (70 cents a mile for 2025). Check irs.gov for the current year.</li>
<li><b>United Kingdom:</b> HMRC approved mileage rates for cars and vans: 45p a mile for the first 10,000 business miles in the tax year, then 25p.</li>
<li><b>Other countries:</b> use your tax office's published rate per kilometre, or a rate you agree with the client.</li>
</ul>
<h2>2. Keep a simple mileage log</h2>
<p>For each trip, write down the date, where you went and why, the start and end point, and the distance. A phone note or a spreadsheet is enough. Your client may ask for it, and your tax office may too.</p>
<h2>3. Work out the amount</h2>
<p>Total business miles × rate = mileage to bill. For example, 4 site visits of 38 miles each = 152 miles. At 0.70 a mile that is 106.40.</p>
<h2>4. Put it on the invoice</h2>
<p>Add mileage as its own line, separate from your fee, so the client sees exactly what it is:</p>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>Site visits, 3–24 March (4 trips, see mileage log)</td><td>152</td><td>0.70</td><td>106.40</td></tr></tbody></table>
<p>In the <a href="/">invoice generator</a>, type the miles in Qty and the rate per mile in Rate; the amount works itself out. Add parking or tolls as separate lines with the receipts.</p>
<h2>5. Attach the log</h2>
<p>Send the mileage log with the invoice, or add "Mileage log available on request" in the notes. Clear records stop questions and get you paid faster.</p>
<h2>Tax on mileage</h2>
<p>Whether you charge VAT, GST or sales tax on mileage depends on your country and whether you are registered. In the UK, a VAT-registered business normally charges VAT on mileage it re-charges to a client, because it is part of the service. Ask your accountant if you are unsure.</p>""" + GEN,
 faq=[("Can I charge mileage on an invoice?", "Yes, if your contract or quote allows it. Show it as a separate line with the miles and the rate."),
      ("What rate should I charge per mile?", "The rate you agreed with the client. Many use the tax office's standard rate, such as the IRS rate in the US or HMRC's 45p a mile in the UK."),
      ("Do I need receipts for mileage?", "Keep a mileage log with dates, places, purpose and distance. Keep receipts for parking and tolls.")],
 related=[("/freelance-invoice/", "Freelance invoice"), ("/contractor-invoice/", "Contractor invoice"), ("/hourly-rate-calculator/", "Hourly rate calculator")]),

dict(slug="invoice-due-date", date="2026-11-27",
 title="Invoice Due Date: What It Means and How to Set It | invoice-gen.net",
 desc="What an invoice due date is, how to choose one, how Net 7, 14, 30 and end-of-month work, and what to do when an invoice passes its due date.",
 h1="Invoice due date: what it means and how to set it",
 body="""<p class="lede">The due date is the last day your client can pay without being late. Putting a clear due date on every invoice is the easiest way to get paid on time.</p>
<h2>How the due date is worked out</h2>
<p>The due date comes from the invoice date plus your payment terms:</p>
<ul>
<li><b>Due on receipt:</b> pay as soon as the invoice arrives.</li>
<li><b>Net 7, Net 14, Net 30:</b> pay within 7, 14 or 30 calendar days of the invoice date.</li>
<li><b>EOM (end of month):</b> pay by the last day of the month the invoice is dated.</li>
<li><b>30 days after EOM:</b> 30 days after the end of that month, common with big companies.</li>
</ul>
<p>Use the free <a href="/due-date-calculator/">due date calculator</a> to get the exact date, including business days only.</p>
<h2>Which due date should I choose?</h2>
<p>Shorter is better for your cash flow. Freelancers and small businesses often use 7 or 14 days; larger companies may insist on 30 to 60 days. Whatever you pick, agree it before the work starts and print it on the invoice as a real date, such as "Due 30 November 2026", not only "Net 30".</p>
<h2>Due date vs invoice date</h2>
<p>The invoice date is when you issue the invoice. The due date is when payment is expected. Both should be on every invoice, next to the invoice number.</p>
<h2>When the due date passes</h2>
<ol>
<li>Send a friendly reminder the day after. See our <a href="/payment-reminder/">payment reminder emails</a>.</li>
<li>Follow up after 7 and 14 days, more firmly each time.</li>
<li>If your terms allow it, add late fees or interest. The <a href="/late-fee-calculator/">late fee calculator</a> works out the amount.</li>
</ol>
<p>In the invoice generator, choose the terms under Payment due and the due date is filled in for you.</p>""" + GEN,
 faq=[("What does due date mean on an invoice?", "It is the date by which the client should pay the invoice in full."),
      ("Is the due date the same as the invoice date?", "Only for invoices due on receipt. Otherwise the due date is later, based on your payment terms."),
      ("Can I change the due date after sending the invoice?", "You can agree a new date with the client and send an updated invoice with the same number, noting the change.")],
 related=[("/payment-terms/", "Payment terms explained"), ("/due-date-calculator/", "Due date calculator"), ("/payment-reminder/", "Payment reminder emails")]),

dict(slug="when-to-send-invoice", date="2026-11-27",
 title="When to Send an Invoice: Best Timing for Faster Payment | invoice-gen.net",
 desc="When should you send an invoice? Right after the work, at milestones, in advance or monthly. How timing affects how fast you get paid, with examples.",
 h1="When to send an invoice",
 body="""<p class="lede">The short answer: as soon as you have earned the money. Every day you wait to invoice is a day added to when you get paid.</p>
<h2>The common options</h2>
<ul>
<li><b>Right after the job:</b> best for one-off work. Send the invoice the same day you finish or deliver.</li>
<li><b>Before the work (in advance):</b> for products, events, bookings and new clients. A <a href="/proforma-invoice/">proforma invoice</a> or a deposit invoice asks for payment up front.</li>
<li><b>At milestones:</b> for long projects. Invoice each stage when it is done, for example 30% at start, 40% at mid-point, 30% at delivery. See <a href="/blog/how-to-request-milestone-payments/">milestone payments</a>.</li>
<li><b>Monthly or weekly:</b> for ongoing work and retainers. Pick a fixed day, such as the 1st of each month, and stick to it.</li>
</ul>
<h2>Best day and time</h2>
<p>Many clients pay invoices in batches. Sending early in the week, during working hours, puts your invoice in front of the person who approves payments before their weekly run. Avoid sending late on a Friday or just before a holiday.</p>
<h2>Agree it before you start</h2>
<p>Put the billing schedule in your quote or contract: when you will invoice, the payment terms and how to pay. Then the invoice is no surprise.</p>
<h2>Make it easy to pay</h2>
<p>Send the PDF by email, with the amount and due date in the message, and include your bank details or a payment link. The <a href="/">invoice generator</a> writes the email for you and opens it in Gmail, Outlook or your own email app.</p>""" + GEN,
 faq=[("Should I send the invoice before or after the work?", "After for most one-off jobs; before (or with a deposit) for new clients, products and bookings."),
      ("How soon after finishing should I invoice?", "The same day or the next working day. The sooner it arrives, the sooner it is paid."),
      ("Can I invoice before the work is finished?", "Yes, for agreed deposits or milestones. Say clearly what the invoice covers.")],
 related=[("/blog/invoice-due-date/", "Invoice due date"), ("/deposit-invoice/", "Deposit invoices"), ("/blog/getting-paid-faster/", "How to get paid faster")]),

dict(slug="how-to-invoice-for-subcontractors", date="2026-11-27",
 title="How to Invoice as a Subcontractor (and Invoice Subcontractors) | invoice-gen.net",
 desc="How subcontractors should invoice the main contractor: what to include, job references, retentions, CIS deductions in the UK, and a free subcontractor invoice template.",
 h1="How to invoice as a subcontractor",
 body="""<p class="lede">A subcontractor invoices the main contractor, not the end customer. The invoice has to match the contractor's purchase order and paperwork, or it sits in a queue.</p>
<h2>What to include</h2>
<ul>
<li>Your business name, address and tax number, and the contractor's details.</li>
<li>The contractor's <b>PO or job number</b> and the <b>site address</b>. Use the PO / ref. box and an extra field for the site.</li>
<li>What you did and when: one line per stage or trade, with quantities and rates.</li>
<li>Materials you supplied, as separate lines.</li>
<li>Any approved variations, each with its variation number.</li>
<li>Payment terms and your bank details.</li>
</ul>
<h2>Retentions</h2>
<p>Some contracts hold back a retention, often 3% to 5%, until the defects period ends. Show it as a line with a negative amount, such as "Retention 5%  −250.00", so the balance matches what you will actually be paid.</p>
<h2>UK: Construction Industry Scheme (CIS)</h2>
<p>In the UK, contractors in the CIS deduct tax from a subcontractor's labour: 20% for registered subcontractors, 30% if not registered, and nothing if you have gross payment status. The deduction is on labour only, not materials. Show labour and materials separately so the contractor can work it out, and keep the payment statements they send you.</p>
<h2>Example</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>First-fix electrics, Plot 4 (PO 7781)</td><td>1</td><td>1,800.00</td><td>1,800.00</td></tr>
<tr><td>Cable and back boxes</td><td>1</td><td>420.00</td><td>420.00</td></tr>
<tr><td>Retention 5% of labour</td><td>1</td><td>−90.00</td><td>−90.00</td></tr></tbody></table>
<p>Use the <a href="/contractor-invoice/">contractor invoice</a> or <a href="/construction-invoice/">construction invoice</a> to make it in minutes.</p>""" + GEN,
 faq=[("Who does a subcontractor invoice?", "The main contractor who hired them, not the end customer."),
      ("Should materials be on a separate line?", "Yes. It is clearer, and in the UK CIS the tax deduction applies to labour only."),
      ("How do I show a retention?", "As a separate line with a negative amount, so the balance due is correct.")],
 related=[("/contractor-invoice/", "Contractor invoice"), ("/construction-invoice/", "Construction invoice"), ("/handyman-invoice/", "Handyman invoice")]),

dict(slug="credit-note-vs-invoice", date="2026-11-27",
 title="Credit Note vs Invoice: Differences and How to Issue One | invoice-gen.net",
 desc="What a credit note is, how it differs from an invoice, when to issue one (refunds, returns, mistakes) and what it must show. With an example.",
 h1="Credit note vs invoice",
 body="""<p class="lede">An invoice asks for money. A credit note reduces or cancels money owed on an invoice you already sent. You never delete a sent invoice; you issue a credit note against it.</p>
<h2>The difference at a glance</h2>
<table><thead><tr><th></th><th>Invoice</th><th>Credit note</th></tr></thead><tbody>
<tr><td>Purpose</td><td>Asks the client to pay</td><td>Reduces what the client owes</td></tr>
<tr><td>Amounts</td><td>Positive</td><td>Shown as a credit (negative)</td></tr>
<tr><td>Number</td><td>INV-0042</td><td>Own sequence, e.g. CN-0005</td></tr>
<tr><td>Refers to</td><td>The work or goods</td><td>The original invoice number</td></tr></tbody></table>
<h2>When to issue a credit note</h2>
<ul><li>The client returned goods or cancelled part of the work.</li>
<li>You agreed a discount after invoicing.</li>
<li>The invoice had a wrong price, quantity or tax.</li>
<li>The invoice must be cancelled completely.</li></ul>
<h2>What a credit note shows</h2>
<ul><li>The words "Credit note" and its own number.</li><li>The date, your details and the client's.</li>
<li>The <b>original invoice number</b> it relates to.</li><li>What is being credited and why, with amounts and any tax.</li>
<li>The total credit, and whether it will be refunded or taken off the next invoice.</li></ul>
<h2>How to issue one</h2>
<p>Make a new document titled "Credit note", reference the original invoice in the PO / ref. field, and enter the credited lines with negative amounts. Send it to the client and keep it with the original invoice in your records. If you charged VAT or GST, the credit note reduces the tax as well.</p>
<h2>Credit note or refund?</h2>
<p>A credit note is the document. The money can then be refunded or used against a future invoice. Agree which with the client.</p>""" + GEN,
 faq=[("Can I just delete an invoice instead?", "No. Once sent, keep it and issue a credit note so your records and tax returns stay correct."),
      ("Does a credit note need its own number?", "Yes, from its own sequence, and it should quote the original invoice number."),
      ("Is a credit note the same as a refund?", "No. The credit note records the reduction; a refund is the money paid back.")],
 related=[("/invoice-number/", "How to number invoices"), ("/invoice-vs-receipt/", "Invoice vs receipt"), ("/blog/invoice-vs-bill/", "Invoice vs bill")]),

dict(slug="catering-and-event-invoice-guide", date="2026-11-27",
 title="Catering Invoice Guide: Deposits, Per-Head Pricing, Template | invoice-gen.net",
 desc="How to invoice catering and events: per-head pricing, deposits, staff hours, equipment hire, service charges and final balance. Free event invoice template.",
 h1="Catering and event invoice guide",
 body="""<p class="lede">Events have one shot. Get the money side right from the start: a deposit to book the date, a clear final invoice, and no surprises on the day.</p>
<h2>1. Quote and take a deposit</h2>
<p>Send a <a href="/quote-generator/">quote</a> with the guest count, menu and date, and ask for a deposit to secure the booking: 25% to 50% is common. Show the deposit on the quote; the generator adds a "Deposit due on acceptance" line for you.</p>
<h2>2. Price per head, then extras</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead><tbody>
<tr><td>Wedding menu, 3 courses (per guest)</td><td>120</td><td>38.00</td><td>4,560.00</td></tr>
<tr><td>Serving staff, 6 staff × 7 hours</td><td>42</td><td>18.00</td><td>756.00</td></tr>
<tr><td>Crockery and linen hire</td><td>1</td><td>320.00</td><td>320.00</td></tr>
<tr><td>Delivery and setup</td><td>1</td><td>150.00</td><td>150.00</td></tr></tbody></table>
<h2>3. Final guest numbers</h2>
<p>Set a date for final numbers, often 7 to 14 days before the event, and invoice on those numbers. Say in your terms that late reductions are charged at the confirmed count.</p>
<h2>4. Service charges and tax</h2>
<p>If you add a service charge or gratuity, show it as its own line. Apply sales tax, VAT or GST as your country requires; food and alcohol can be taxed differently, so check.</p>
<h2>5. The final invoice</h2>
<p>Invoice the full amount, enter the deposit in Amount paid, and the balance due is worked out. Ask for the balance before the event, or within a few days after, as agreed.</p>
<h2>Cancellations</h2>
<p>Put your cancellation policy in the terms: for example, deposit non-refundable within 30 days of the event.</p>""" + GEN,
 faq=[("How much deposit should a caterer take?", "25% to 50% to book the date is common, with the balance due before or just after the event."),
      ("Should I charge per head or per item?", "Per head is simplest for menus; add staff, hire and delivery as separate lines."),
      ("When do I invoice the final balance?", "Once guest numbers are final, usually 7 to 14 days before the event, unless you agreed payment after.")],
 related=[("/quote-generator/", "Quote generator"), ("/deposit-invoice/", "Deposit invoices"), ("/proforma-invoice/", "Proforma invoice")]),

dict(slug="essential-fields-to-include-on-invoice", date="2026-11-27",
 title="What to Include on an Invoice: 12 Essential Fields | invoice-gen.net",
 desc="The essential fields every invoice needs: number, dates, both parties, line items, net amount, tax, gross total, payment terms and how to pay. Net vs gross explained.",
 h1="What to include on an invoice: the essential fields",
 body="""<p class="lede">A complete invoice gets paid faster and stands up to a tax check. These are the fields every invoice should have.</p>
<h2>The 12 essential fields</h2>
<ol>
<li><b>The word "Invoice"</b> (or "Tax invoice" where required).</li>
<li><b>Invoice number</b>, unique and in sequence. See <a href="/invoice-number/">how to number invoices</a>.</li>
<li><b>Invoice date</b> and, where it differs, the date of supply.</li>
<li><b>Due date</b> or payment terms.</li>
<li><b>Your details:</b> business name, address, contact.</li>
<li><b>Your tax number</b> if registered (VAT, GST, ABN, GSTIN, TRN).</li>
<li><b>Client details:</b> name and address; their tax number for business-to-business sales where required.</li>
<li><b>Line items:</b> description, quantity, unit price and line amount.</li>
<li><b>Net amount</b> (subtotal before tax).</li>
<li><b>Tax:</b> rate and amount.</li>
<li><b>Gross total</b> (amount payable).</li>
<li><b>How to pay:</b> bank details or a payment link, and any reference to quote.</li>
</ol>
<h2>Net, tax and gross: what they mean</h2>
<p><b>Net</b> is the amount before tax. <b>Gross</b> is the total including tax. On an invoice of 1,000 net with 20% VAT, the tax is 200 and the gross total is 1,200. A "net invoice amount" means the total before tax and after discounts. Be careful: "Net 30" is different; it means payment within 30 days.</p>
<h2>Nice to have</h2>
<ul><li>Your logo, for a professional look.</li><li>A PO or reference number from the client.</li><li>A short thank-you note.</li><li>Late payment terms.</li></ul>
<p>The <a href="/">invoice generator</a> has a place for every one of these, and the PDF lays them out in the right order.</p>""" + GEN,
 faq=[("What is the net amount on an invoice?", "The total before tax (after any discounts). Tax is added to the net amount to give the gross total."),
      ("Is an invoice valid without a tax number?", "Yes if you are not registered for tax. If you are registered, most countries require your tax number on the invoice."),
      ("Do I need the client's address?", "It is expected on most invoices, and required on full VAT and GST tax invoices.")],
 related=[("/how-to-make-an-invoice/", "How to make an invoice"), ("/vat-calculator/", "VAT calculator"), ("/blog/tax-invoice/", "What is a tax invoice")]),

dict(slug="recurring-billing-best-practices", date="2026-11-27",
 title="Recurring Invoices & Billing: Best Practices for Monthly Clients | invoice-gen.net",
 desc="How to set up recurring billing for monthly clients and subscriptions: billing dates, numbering, terms, automatic payments, price changes and reminders.",
 h1="Recurring billing: best practices",
 body="""<p class="lede">Recurring billing means charging the same client on a fixed schedule: monthly retainers, maintenance plans, cleaning contracts, subscriptions. Done well, it is the steadiest cash flow a small business can have.</p>
<h2>1. Fix the billing day</h2>
<p>Bill on the same day every period, such as the 1st of the month. Say in the contract whether you bill in advance (for the coming month) or in arrears (for the month just finished).</p>
<h2>2. One invoice per period</h2>
<p>Each period gets its own invoice with its own number, and the period in the description: "Website care plan, November 2026". Never re-send last month's invoice with a new date.</p>
<h2>3. Keep it the same, change it on purpose</h2>
<p>Use the same layout and wording each month so the client's accounts team recognises it. Give at least 30 days' notice of any price change, in writing.</p>
<h2>4. Make payment automatic</h2>
<p>Ask for a standing order, direct debit or card on file. Put the payment reference on every invoice.</p>
<h2>5. Extras on the same invoice</h2>
<p>Add one-off work as extra lines under the plan, so the client has one invoice to approve.</p>
<h2>6. Follow up fast</h2>
<p>A missed recurring payment is easy to forget. Remind the day after the due date, and pause the service if your terms allow.</p>
<h2>Doing it with invoice-gen.net</h2>
<p>With a free account your clients and invoices are saved. Open last month's invoice, choose Duplicate, change the period and send. The number moves up by one automatically.</p>""" + GEN,
 faq=[("Should recurring invoices be billed in advance or arrears?", "Retainers and subscriptions are usually billed in advance; usage-based work in arrears. State it in the contract."),
      ("Does each monthly invoice need a new number?", "Yes, every invoice needs its own unique number."),
      ("How do I raise the price for a recurring client?", "Give written notice, ideally 30 days or more, and state the new price and start date.")],
 related=[("/blog/writing-an-invoice-under-a-retainer/", "Invoicing under a retainer"), ("/payment-terms/", "Payment terms"), ("/cleaning-invoice/", "Cleaning invoice")]),

dict(slug="writing-an-invoice-under-a-retainer", date="2026-11-27",
 title="How to Write an Invoice Under a Retainer Agreement | invoice-gen.net",
 desc="How to invoice a retainer: monthly retainer invoices, hours included vs used, overage, rollover and prepaid retainers drawn down. Examples you can copy.",
 h1="How to write an invoice under a retainer",
 body="""<p class="lede">A retainer is an agreement where the client pays a set amount for ongoing work or availability. The invoice has to make clear what the retainer covers and anything charged on top.</p>
<h2>Two common kinds</h2>
<ul><li><b>Monthly retainer:</b> a fixed fee every month for a set amount of work, for example 20 hours of design support.</li>
<li><b>Prepaid retainer:</b> the client pays a lump sum up front and you draw it down as you work.</li></ul>
<h2>Monthly retainer invoice</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead><tbody>
<tr><td>Marketing retainer, December 2026 (20 hours included)</td><td>1</td><td>2,000.00</td><td>2,000.00</td></tr>
<tr><td>Additional hours, November (over the 20 included)</td><td>3</td><td>95.00</td><td>285.00</td></tr></tbody></table>
<p>Bill the retainer in advance and the overage for the month just finished. Note in the description whether unused hours roll over or expire, as your agreement says.</p>
<h2>Prepaid retainer</h2>
<p>Invoice the lump sum first. Then, each month, send a statement or a zero-balance invoice listing the work done and the amount drawn down, plus the remaining balance. When it runs low, invoice the next top-up.</p>
<h2>Tips</h2>
<ul><li>Put what the retainer includes in the contract and repeat it in the line description.</li>
<li>Send a short report of hours used with each invoice.</li>
<li>Use the same billing day each month.</li></ul>""" + GEN,
 faq=[("Is a retainer billed in advance?", "Usually yes: the retainer for the coming month, with any extra hours for the past month."),
      ("What happens to unused retainer hours?", "Whatever your agreement says: they roll over, expire, or are partly carried over. Write it in the contract."),
      ("How do I show extra hours over the retainer?", "As a separate line with the number of extra hours and your hourly rate.")],
 related=[("/blog/recurring-billing-best-practices/", "Recurring billing"), ("/consulting-invoice/", "Consulting invoice"), ("/hourly-rate-calculator/", "Hourly rate calculator")]),

dict(slug="how-to-request-milestone-payments", date="2026-11-27",
 title="How to Request Milestone Payments (Schedule + Invoice Examples) | invoice-gen.net",
 desc="How to set up and invoice milestone payments on long projects: common splits, what counts as done, milestone invoice wording and what to do if a client delays.",
 h1="How to request milestone payments",
 body="""<p class="lede">On long projects, waiting until the end to invoice is risky. Milestone payments split the price into stages, so you are paid as the work progresses.</p>
<h2>Agree the schedule up front</h2>
<p>Put the milestones in your quote or contract, each with a clear, checkable result and an amount. Common splits:</p>
<ul><li><b>30 / 40 / 30:</b> deposit, mid-point, delivery.</li><li><b>50 / 50:</b> start and finish, for shorter jobs.</li>
<li><b>By stage:</b> design, build, launch; or for building work, foundations, frame, roof, finish.</li></ul>
<h2>Define "done"</h2>
<p>Each milestone needs a result both sides can see: "Homepage and 4 inner page designs approved", not "design phase". Clear definitions stop arguments about when you can invoice.</p>
<h2>The milestone invoice</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead><tbody>
<tr><td>Milestone 2 of 3: development complete (40% of 9,000 project)</td><td>1</td><td>3,600.00</td><td>3,600.00</td></tr></tbody></table>
<p>Name the milestone, its number and the share of the total. Send it the day the milestone is approved.</p>
<h2>Asking for the payment</h2>
<p>A short email works: "Milestone 2 is complete and approved, thank you. Attached is invoice INV-0057 for 3,600, due 14 December." Pause the next stage if a milestone invoice is overdue, if your contract allows.</p>
<h2>Final invoice</h2>
<p>The last invoice can list all milestones, with earlier payments in Amount paid, so the client sees the full picture and the final balance.</p>""" + GEN,
 faq=[("What is a milestone payment?", "A payment due when an agreed stage of a project is finished."),
      ("How much should the first milestone be?", "Often 25% to 50% as a deposit before work starts."),
      ("Can I stop work if a milestone isn't paid?", "If your contract says so. Agree this before you start.")],
 related=[("/deposit-invoice/", "Deposit invoices"), ("/quote-generator/", "Quote generator"), ("/web-design-invoice/", "Web design invoice")]),

dict(slug="medical-service-invoice-guide", date="2026-11-27",
 title="Medical Invoice Guide: How Clinics and Therapists Bill Patients | invoice-gen.net",
 desc="How to write a medical or therapy invoice for patients: provider details, dates of service, treatment descriptions, codes when needed, payments and receipts.",
 h1="Medical service invoice guide",
 body="""<p class="lede">Clinics, therapists and private practitioners often bill patients directly. A clear invoice helps the patient pay and, where possible, claim back from their insurer.</p>
<h2>What a medical invoice should show</h2>
<ul><li>Practice or practitioner name, address and contact; your registration or provider number where relevant.</li>
<li>Patient name (and the person paying, if different).</li>
<li>Invoice number, invoice date and <b>date of each service</b>.</li>
<li>Each service: what it was and how long, for example "Physiotherapy session, 45 minutes".</li>
<li>Codes if the patient's insurer asks for them (in the US, often procedure and diagnosis codes; elsewhere, item numbers).</li>
<li>Fees, any discount, payments received and the balance due.</li>
<li>How to pay.</li></ul>
<h2>Privacy</h2>
<p>Medical details are sensitive. Include only what the patient needs to pay and claim, send the invoice only to the patient or the person they authorise, and keep records securely.</p>
<h2>Paid at the appointment?</h2>
<p>Give a receipt instead of an invoice. The <a href="/receipt-generator/">receipt generator</a> marks it PAID and records the payment method.</p>
<h2>Tax</h2>
<p>Many medical services are exempt from VAT or GST in many countries, but not all treatments are. Check your local rules before adding tax.</p>""" + GEN,
 faq=[("What should a medical invoice include?", "Provider details, patient name, dates of service, each treatment with its fee, any codes the insurer needs, payments and the balance."),
      ("Do medical invoices include VAT or GST?", "Many medical services are tax-exempt, but rules differ by country and treatment."),
      ("Should I give a receipt or an invoice?", "An invoice if the patient pays later; a receipt if they have already paid.")],
 related=[("/receipt-generator/", "Receipt generator"), ("/self-employed-invoice/", "Self-employed invoice"), ("/invoice-vs-receipt/", "Invoice vs receipt")]),

dict(slug="vat-invoice-guide", date="2026-11-27",
 title="VAT Invoice Guide: What a VAT Invoice Must Show (UK & EU) | invoice-gen.net",
 desc="What makes an invoice a valid VAT invoice in the UK and EU: required fields, VAT number, tax point, rates, simplified invoices, reverse charge and credit notes.",
 h1="VAT invoice guide",
 body="""<p class="lede">If you are VAT registered, your business customers need a valid VAT invoice to reclaim the VAT you charged. Missing details can mean they can't reclaim it, and they will ask you to re-issue it.</p>
<h2>What a full VAT invoice must show</h2>
<ul><li>A unique, sequential invoice number.</li><li>Your name, address and VAT registration number.</li>
<li>The invoice date and the tax point (date of supply) if different.</li><li>The customer's name and address.</li>
<li>A description of each item, the quantity and the price before VAT.</li><li>The VAT rate for each item and the total VAT.</li>
<li>The total before VAT and the total payable.</li></ul>
<h2>UK specifics</h2>
<p>UK rates: 20% standard, 5% reduced, 0% zero rate. For retail sales of £250 or less including VAT, a simplified VAT invoice is allowed. Make one with the <a href="/uk-invoice-template/">UK invoice template</a>.</p>
<h2>EU specifics</h2>
<p>The EU VAT Directive requires the customer's VAT ID when the reverse charge applies and for intra-EU supplies, plus the wording "Reverse charge". See the <a href="/eu-vat-invoice/">EU VAT invoice</a>.</p>
<h2>Not VAT registered?</h2>
<p>Don't show VAT or a VAT number. Send a normal invoice.</p>
<h2>Mistakes</h2>
<p>Don't edit a sent VAT invoice. Issue a <a href="/blog/credit-note-vs-invoice/">credit note</a> and a new invoice.</p>
<p>Work out the numbers with the <a href="/vat-calculator/">VAT calculator</a>.</p>""" + GEN,
 faq=[("What makes an invoice a VAT invoice?", "Your VAT number, the VAT rate and amount for each item, totals before and after VAT, and the other required details listed above."),
      ("Can I issue a VAT invoice if I'm not registered?", "No. Only VAT-registered businesses can charge VAT and issue VAT invoices."),
      ("What is a simplified VAT invoice?", "In the UK, a shorter VAT invoice allowed for retail sales of £250 or less including VAT.")],
 related=[("/uk-invoice-template/", "UK invoice template"), ("/eu-vat-invoice/", "EU VAT invoice"), ("/vat-calculator/", "VAT calculator")]),

dict(slug="tax-invoice", date="2026-11-27",
 title="What Is a Tax Invoice? Requirements in Australia, NZ, UAE & India | invoice-gen.net",
 desc="What a tax invoice is, how it differs from an ordinary invoice, and what it must show in Australia (ABN, GST), New Zealand, the UAE (TRN, VAT) and India (GSTIN).",
 h1="What is a tax invoice?",
 body="""<p class="lede">A tax invoice is an invoice that lets a registered business customer claim back the GST or VAT they paid. It needs the words "Tax invoice" and certain details set by the tax office.</p>
<h2>Tax invoice vs ordinary invoice</h2>
<p>Only businesses registered for GST or VAT issue tax invoices. If you are not registered, send a normal invoice titled "Invoice" with no tax.</p>
<h2>Australia</h2>
<p>For sales of $82.50 or more including GST, the ATO requires: the words "Tax invoice", your identity and ABN, the date, what was sold with quantity and price, and the GST amount or a statement that the total includes GST. For $1,000 or more, also the buyer's identity or ABN. Make one with the <a href="/gst-invoice/">GST tax invoice generator</a>.</p>
<h2>New Zealand</h2>
<p>GST is 15%. Since April 2023 the rules talk about "taxable supply information" rather than tax invoices, but the details are similar: your name and GST number, date, description and the GST.</p>
<h2>United Arab Emirates</h2>
<p>A UAE tax invoice shows "Tax Invoice", your TRN, the customer's TRN if registered, a sequential number, dates, each item with VAT, and totals in AED. See the <a href="/uae-vat-invoice/">UAE VAT invoice</a>.</p>
<h2>India</h2>
<p>A GST tax invoice shows GSTINs, HSN/SAC codes, place of supply, and CGST + SGST or IGST. See the <a href="/gst-invoice-india/">India GST invoice</a>.</p>""" + GEN,
 faq=[("Who can issue a tax invoice?", "Only businesses registered for GST or VAT."),
      ("Is a tax invoice the same as a receipt?", "No. A tax invoice asks for payment and shows the tax; a receipt confirms payment."),
      ("Do I need 'Tax invoice' written on it?", "Yes in Australia and the UAE, and on GST tax invoices in India.")],
 related=[("/gst-invoice/", "GST tax invoice (Australia)"), ("/gst-calculator/", "GST calculator"), ("/blog/vat-invoice-guide/", "VAT invoice guide")]),

dict(slug="invoice-vs-bill", date="2026-11-27",
 title="Invoice vs Bill: What's the Difference? | invoice-gen.net",
 desc="Invoice vs bill explained: the same document seen from two sides. When each word is used, plus how they differ from receipts, quotes and statements.",
 h1="Invoice vs bill: what's the difference?",
 body="""<p class="lede">An invoice and a bill are usually the same document. The seller calls it an invoice; the buyer calls it a bill. What changes is the point of view.</p>
<h2>The seller's side: invoice</h2>
<p>You send an invoice when you have sold something and want to be paid. In your books it is money owed to you (accounts receivable).</p>
<h2>The buyer's side: bill</h2>
<p>When the same invoice arrives at your client, it becomes a bill to pay. In their books it is money they owe (accounts payable).</p>
<h2>Everyday use</h2>
<p>"Bill" is also used for quick, on-the-spot requests for payment, like a restaurant bill or a utility bill. "Invoice" is more common between businesses and for work done on credit.</p>
<h2>Related documents</h2>
<ul><li><a href="/quote-generator/">Quote</a>: the price before the work.</li>
<li><b>Invoice / bill</b>: asks for payment after (or before) the work.</li>
<li><a href="/receipt-generator/">Receipt</a>: confirms payment was made.</li>
<li><b>Statement</b>: a summary of several invoices and payments.</li>
<li><a href="/blog/credit-note-vs-invoice/">Credit note</a>: reduces an invoice.</li></ul>""" + GEN,
 faq=[("Is an invoice the same as a bill?", "Yes, usually. It is called an invoice by the seller and a bill by the buyer."),
      ("Is a bill legally different from an invoice?", "Not in everyday business; both are requests for payment. Tax rules apply to what the document shows, not to its name."),
      ("What comes after a bill is paid?", "A receipt, confirming the payment.")],
 related=[("/invoice-vs-receipt/", "Invoice vs receipt"), ("/blog/credit-note-vs-invoice/", "Credit note vs invoice"), ("/how-to-make-an-invoice/", "How to make an invoice")]),

dict(slug="commercial-invoice", date="2026-11-27",
 title="Commercial Invoice for Export: What It Is and What to Include | invoice-gen.net",
 desc="What a commercial invoice is, how it differs from a proforma invoice, and what customs need: HS codes, country of origin, Incoterms, weights and values.",
 h1="Commercial invoice for export",
 body="""<p class="lede">A commercial invoice is the invoice that travels with goods across a border. Customs use it to check what is being shipped, its value and where it was made, and to work out duties.</p>
<h2>Commercial vs proforma invoice</h2>
<p>A <a href="/proforma-invoice/">proforma invoice</a> comes first: a quote-like invoice that confirms the order and asks for payment in advance. The commercial invoice is the final one, issued when the goods ship.</p>
<h2>What customs expect to see</h2>
<ul><li>Seller (exporter) and buyer (importer), with addresses and tax or EORI numbers where needed.</li>
<li>Ship-to address if different from the buyer.</li><li>Invoice number and date.</li>
<li>A precise description of each item, its <b>HS code</b>, quantity, unit price and total.</li>
<li><b>Country of origin</b> of the goods.</li><li><b>Incoterms</b>, such as FOB or DAP, and the named place.</li>
<li>Currency and total value; shipping and insurance if included.</li>
<li>Weights and number of packages, and the reason for export (sale, sample, repair).</li></ul>
<h2>Making one</h2>
<p>Start from the proforma generator, which already has Ship to, Incoterms, Country of origin and Shipping date. Change the title to "Commercial invoice", add HS codes to the descriptions, and download the PDF. Your carrier or customs broker may ask for extra details for some countries.</p>""" + GEN,
 faq=[("What is a commercial invoice?", "The invoice that goes with exported goods, used by customs to check and value the shipment."),
      ("Is a proforma invoice the same as a commercial invoice?", "No. The proforma is issued before shipping, often for advance payment; the commercial invoice is issued when the goods ship."),
      ("What is an HS code?", "An international product code that customs use to classify goods and set duty rates.")],
 related=[("/proforma-invoice/", "Proforma invoice"), ("/currency-converter/", "Currency converter"), ("/blog/tax-invoice/", "What is a tax invoice")]),

dict(slug="getting-paid-faster", date="2026-11-27",
 title="How to Get Paid Faster: 12 Invoicing Tips That Work | invoice-gen.net",
 desc="Practical ways to get invoices paid faster: invoice immediately, short terms, deposits, easy payment options, clear invoices, reminders and late fees.",
 h1="How to get paid faster: 12 invoicing tips",
 body="""<p class="lede">Most late payments are not bad intent. The invoice was unclear, arrived late, went to the wrong person or was hard to pay. Fix those and most clients pay on time.</p>
<ol>
<li><b>Invoice the same day</b> you finish the work.</li>
<li><b>Agree terms before you start</b>, in the quote or contract.</li>
<li><b>Use short terms:</b> 7 or 14 days instead of 30.</li>
<li><b>Take a deposit</b> on new clients and big jobs. See <a href="/deposit-invoice/">deposit invoices</a>.</li>
<li><b>Bill in milestones</b> on long projects.</li>
<li><b>Send it to the right person</b>: ask who approves invoices and add their email.</li>
<li><b>Make it clear:</b> plain descriptions, the PO number, a due date written as a date.</li>
<li><b>Make paying easy:</b> bank details and a payment link (PayPal, Stripe, Wise) right on the invoice.</li>
<li><b>Accept cards</b> if your clients prefer them; the fee is often worth the speed.</li>
<li><b>Remind politely</b> a few days before and the day after the due date. Copy our <a href="/payment-reminder/">reminder emails</a>.</li>
<li><b>Add late fees</b> to your terms, and use them when needed. The <a href="/late-fee-calculator/">late fee calculator</a> does the maths.</li>
<li><b>Track everything:</b> know what is overdue at a glance. A free account shows paid, unpaid and overdue in one dashboard.</li>
</ol>""" + GEN,
 faq=[("What is the fastest way to get an invoice paid?", "Send it immediately, make it clear, add a payment link and remind the client on the due date."),
      ("Do shorter payment terms really help?", "Yes. Clients tend to pay close to the due date, so a shorter term usually means earlier payment."),
      ("Should I charge late fees?", "Only if your terms say so. They encourage on-time payment, but a reminder often works first.")],
 related=[("/payment-reminder/", "Payment reminder emails"), ("/payment-terms/", "Payment terms"), ("/blog/when-to-send-invoice/", "When to send an invoice")]),
]

# newer posts first
from blog_more import POSTS as _MORE, EXTRA as _EXTRA
for _b in POSTS:
    _x = _EXTRA.get(_b["slug"])
    if _x:
        _i = _b["body"].rfind('<p><a class="btn btn-primary"')
        _b["body"] = (_b["body"][:_i] + _x + "\n" + _b["body"][_i:]) if _i >= 0 else _b["body"] + "\n" + _x
POSTS = _MORE + POSTS

# small questions people search for: new posts, and fresh text for two older ones
from blog_questions import POSTS as _Q, UPDATES as _UP
for _b in POSTS:
    _b.update(_UP.get(_b["slug"], {}))
POSTS = _Q + POSTS
