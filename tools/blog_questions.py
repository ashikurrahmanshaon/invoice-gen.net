# Small, specific questions people search for (added 2026-12-25). Same shape as blog_pages.POSTS.
# UPDATES replaces parts of an older post; its address, title and heading stay the same.
CTA = '<p><a class="btn btn-primary" href="/">Open the free invoice generator</a></p>'

UPDATES = {
# Rates checked 25 Dec 2026: irs.gov/tax-professionals/standard-mileage-rates, gov.uk travel rates and simplified expenses,
# canada.ca Department of Finance news release (Dec 2026), ATO 2026-27 determination. Recheck: January (IRS), April (UK), July (AU).
"how-to-invoice-for-mileage-reimbursement": {
"desc": "How to bill a client for mileage: the current IRS, HMRC, CRA and ATO rates, how to work out the amount, and an example line to copy onto your invoice.",
"body": """<p class="lede">If your contract lets you charge for travel, mileage goes on your invoice as its own line: the miles in the quantity column and the rate per mile in the rate column. Here are the current rates, a worked example and wording you can copy.</p>
<h2>How to write mileage on an invoice</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>Mileage, 4 site visits, 6–27 October 2026 (152 miles, log attached)</td><td>152</td><td>0.76</td><td>115.52</td></tr></tbody></table>
<p>One line per project or per month is enough if you attach the log. Say what the trips were for, the dates and the total distance. In the <a href="/">invoice generator</a>, type the miles in Qty and the rate in Rate, and the amount works itself out.</p>
<h2>Current mileage rates</h2>
<p>You can agree any rate with your client. Many businesses use their tax office's rate, because it is easy to justify:</p>
<table><thead><tr><th>Country</th><th>Rate for a car</th><th>When it applies</th></tr></thead><tbody>
<tr><td>United States (IRS)</td><td>76 cents a mile</td><td>1 July to 31 December 2026</td></tr>
<tr><td></td><td>72.5 cents a mile</td><td>1 January to 30 June 2026</td></tr>
<tr><td>United Kingdom (HMRC)</td><td>55p a mile for the first 10,000 business miles in the tax year, then 25p</td><td>From 6 April 2026 (45p, then 25p, before that)</td></tr>
<tr><td>Canada (CRA)</td><td>77 cents a km for the first 5,000 km, then 71 cents</td><td>From 1 January 2027 (73 and 67 cents in 2026)</td></tr>
<tr><td>Australia (ATO)</td><td>91 cents a km, up to 5,000 km per car</td><td>1 July 2026 to 30 June 2027</td></tr>
</tbody></table>
<p>Canada's rates are 4 cents higher in the territories. The IRS had not published its 2027 rate when we last checked, on 24 December 2026, so look at <a href="https://www.irs.gov/tax-professionals/standard-mileage-rates" rel="noopener" target="_blank">irs.gov</a> before you bill trips made in January.</p>
<h2>Use the rate for the day you drove</h2>
<p>The rate goes with the date of the trip, not the date of the invoice. If your trips fall on both sides of a change, use two lines:</p>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>Mileage, June 2026</td><td>120</td><td>0.725</td><td>87.00</td></tr>
<tr><td>Mileage, July 2026</td><td>152</td><td>0.76</td><td>115.52</td></tr>
<tr><td><b>Total mileage</b></td><td></td><td></td><td><b>202.52</b></td></tr></tbody></table>
<h2>Agree it before you travel</h2>
<p>Mileage is only billable if your contract or quote says so. A sentence like this is enough:</p>
<blockquote><p>Travel by car is charged at 76 cents a mile, measured from [your base] to the client's site and back. Parking and tolls are charged at cost.</p></blockquote>
<p>Settle three things in writing: the rate, where the trip starts, and whether the return journey counts. Most people charge both ways.</p>
<h2>Keep a mileage log</h2>
<p>For each trip, write down the date, the start and end point, why you went, and the distance. A phone note or a spreadsheet is enough. Your client may ask for it, and your tax office may too.</p>
<table><thead><tr><th>Date</th><th>From and to</th><th>Reason</th><th>Miles</th></tr></thead><tbody>
<tr><td>6 Oct</td><td>Office to Unit 4 and back</td><td>Site survey</td><td>38</td></tr>
<tr><td>13 Oct</td><td>Office to Unit 4 and back</td><td>First fit</td><td>38</td></tr>
<tr><td>20 Oct</td><td>Office to Unit 4 and back</td><td>Second fit</td><td>38</td></tr>
<tr><td>27 Oct</td><td>Office to Unit 4 and back</td><td>Sign-off</td><td>38</td></tr>
</tbody></table>
<h2>Do not charge for fuel as well</h2>
<p>A rate per mile already covers fuel, insurance, repairs and wear on the car. Charge parking, tolls and ferries as separate lines, because the rate does not include them.</p>
<h2>Tax on mileage</h2>
<p>Whether you add VAT, GST or sales tax to mileage depends on your country and whether you are registered. In the UK, HMRC treats travel you recharge to a client as part of your service, so a VAT-registered business adds VAT to it. Ask your accountant if you are unsure.</p>""" + CTA,
"faq": [("Can I charge mileage on an invoice?", "Yes, if your contract or quote allows it. Show it as a separate line with the miles and the rate."),
        ("What is the IRS mileage rate for 2026?", "72.5 cents a mile for trips from 1 January to 30 June 2026, and 76 cents a mile from 1 July to 31 December 2026."),
        ("What is the HMRC mileage rate now?", "55p a mile for the first 10,000 business miles in the tax year and 25p after that, for cars and vans, from 6 April 2026. It was 45p before."),
        ("Do I charge mileage for the return trip?", "Usually yes, both ways, if you agreed it. Write in your quote where the trip starts and that the return journey counts."),
        ("Can I charge for travel time as well?", "Yes, if the client agreed. Mileage pays for the car and travel time pays for you, so put them on separate lines."),
        ("Do I need receipts for mileage?", "Keep a mileage log with dates, places, purpose and distance. Keep receipts for parking and tolls.")],
"related": [("/blog/how-to-invoice-for-travel-expenses/", "How to invoice for travel expenses"), ("/contractor-invoice/", "Contractor invoice"), ("/timesheet-invoice/", "Timesheet invoice")]},

"how-to-invoice-for-subcontractors": {
"desc": "How to invoice a contractor as a subcontractor: what to include, labour and materials, retention, CIS and reverse charge VAT in the UK, with a worked example.",
"body": """<p class="lede">A subcontractor invoices the main contractor who hired them, not the end customer. The invoice has to match the contractor's purchase order and paperwork, or it sits in a queue.</p>
<h2>What to put on the invoice</h2>
<ul>
<li>Your business name, address and tax number, and the contractor's full company name and address.</li>
<li>The contractor's <b>PO or job number</b> and the <b>site address</b>. Accounts teams look for these first.</li>
<li>What you did and when, with one line per stage or trade.</li>
<li><b>Labour and materials on separate lines.</b></li>
<li>Approved variations, each with its variation number.</li>
<li>Payment terms, the due date and your bank details.</li>
</ul>
<h2>Example of a subcontractor invoice</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>Labour: first-fix electrics, Plot 4 (PO 7781)</td><td>1</td><td>1,800.00</td><td>1,800.00</td></tr>
<tr><td>Materials: cable and back boxes</td><td>1</td><td>420.00</td><td>420.00</td></tr>
<tr><td>Variation V03: two extra sockets, labour</td><td>1</td><td>130.00</td><td>130.00</td></tr>
<tr><td><b>Total</b></td><td></td><td></td><td><b>2,350.00</b></td></tr></tbody></table>
<h2>How to get it approved the first time</h2>
<ol>
<li>Get the work signed off on site, and keep the signed sheet or an email that says it is done.</li>
<li>Ask when the contractor's cut-off day is. Many pay runs close once a month, and an invoice that misses it waits for the next one.</li>
<li>Send the invoice to the accounts address, not only to the site manager.</li>
<li>Bill variations only after you have the approval in writing.</li>
</ol>
<h2>Retention</h2>
<p>Some contracts hold back part of each payment, often 3% to 5%, until the defects period ends. Show it as a line with a negative amount so the balance is what you will actually be paid. With 5% retention on the invoice above, that is −117.50, which leaves 2,232.50. Send a separate invoice for the retention when it falls due, and put the date in your calendar, because nobody else will remind you.</p>
<h2>UK: the Construction Industry Scheme (CIS)</h2>
<p>Contractors in the scheme take tax off a subcontractor's payment and pass it to HMRC: 20% if you are registered, 30% if you are not, and nothing if you have gross payment status. VAT and the materials you paid for yourself are taken out first, so the deduction falls on the labour.</p>
<p>On the example above, the labour is 1,800 + 130 = 1,930. At 20% the contractor deducts 386.00 and pays you 1,964.00. Keep the statements they send you, because the tax already taken counts towards your bill.</p>
<h2>UK: reverse charge VAT</h2>
<p>If you and the contractor are both VAT-registered and the work comes under CIS, the reverse charge usually applies. You do not add VAT to the total. You show the rate or the amount, and write that the customer has to account for it. HMRC accepts wording such as:</p>
<blockquote><p>Reverse charge: Customer to pay the VAT to HMRC.</p></blockquote>
<h2>If you are the one hiring subcontractors</h2>
<p>Ask each subcontractor to quote your PO number and to split labour from materials. When you bill your own customer, put the subcontracted work in as part of your job at the price you agreed. You do not have to show what the subcontractor charged you, unless your contract is cost-plus.</p>
<p>Use the <a href="/contractor-invoice/">contractor invoice</a> or <a href="/construction-invoice/">construction invoice</a> to make yours in a few minutes.</p>""" + CTA,
"faq": [("Who does a subcontractor invoice?", "The main contractor who hired them, not the end customer."),
        ("Should materials be on a separate line?", "Yes. It is clearer, and in the UK the CIS deduction does not apply to materials you paid for."),
        ("How do I show retention?", "As a separate line with a negative amount, so the balance due is correct."),
        ("What is CIS deducted from?", "From your payment after VAT and the materials you paid for are taken out. The rate is 20% if you are registered, 30% if not, and 0% with gross payment status.")],
"related": [("/contractor-invoice/", "Contractor invoice"), ("/construction-invoice/", "Construction invoice"), ("/blog/how-to-invoice-for-materials-and-labor/", "How to invoice for materials and labor")]},
}

POSTS = [
{
"slug": "how-to-invoice-for-travel-expenses", "date": "2026-12-24",
"title": "How to Invoice for Travel Expenses (with Example)",
"desc": "How to bill a client for flights, trains, hotels and meals: what to agree first, how to list each expense, when to add VAT, and an example invoice.",
"h1": "How to invoice for travel expenses",
"body": """<p class="lede">Put travel expenses on the same invoice as your work, below your fee, with one line for each cost. Attach the receipts. The client should be able to tick every line against a piece of paper.</p>
<h2>Example</h2>
<p>A consultant spends two days with a client in another city:</p>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>On-site workshop, 14–15 January (days)</td><td>2</td><td>600.00</td><td>1,200.00</td></tr>
<tr><td>Expenses: return train, 14 January (receipt 1)</td><td>1</td><td>84.50</td><td>84.50</td></tr>
<tr><td>Expenses: hotel, 1 night (receipt 2)</td><td>1</td><td>118.00</td><td>118.00</td></tr>
<tr><td>Expenses: meals, daily allowance</td><td>2</td><td>30.00</td><td>60.00</td></tr>
<tr><td><b>Total</b></td><td></td><td></td><td><b>1,462.50</b></td></tr></tbody></table>
<p>Start each line with the word "Expenses" so nobody mistakes it for your fee, and number the receipts in the same order.</p>
<h2>What to agree before you book</h2>
<ul>
<li><b>What is covered.</b> Travel and hotel are common. Meals, taxis, baggage and Wi-Fi cause arguments, so name them.</li>
<li><b>Limits.</b> For example, standard class on trains, economy on flights, a hotel up to a fixed price.</li>
<li><b>Meals.</b> Real cost with receipts, or a fixed daily allowance. An allowance saves everyone time.</li>
<li><b>Who approves.</b> Get a yes by email before you book anything expensive.</li>
</ul>
<p>Wording for your quote:</p>
<blockquote><p>Travel, hotel and parking are charged at cost, with receipts. Meals are charged at 30 a day. Any single expense over 200 is agreed by email first.</p></blockquote>
<h2>At cost or with a markup?</h2>
<p>Most clients expect travel at cost. If you add a handling fee, say so in the quote. A markup the client finds by comparing your line with the receipt is hard to explain.</p>
<p>For travel in your own car, charge a rate per mile or kilometre instead of fuel. See <a href="/blog/how-to-invoice-for-mileage-reimbursement/">how to invoice for mileage</a> for the current rates.</p>
<h2>Do you add VAT to travel expenses?</h2>
<p>If you are VAT-registered in the UK, yes. HMRC sees your train ticket or hotel as a cost of doing your job, so when you recharge it, it is part of your service. In the example, 20% VAT goes on the whole 1,462.50. That is 292.50, and the invoice comes to 1,755.00. This is true even for a train ticket that had no VAT on it. If you claimed VAT back on a cost, recharge the amount without that VAT.</p>
<p>A <b>disbursement</b> is different. That is something you paid for on the client's behalf, that the client received and was responsible for, passed on at the exact price, such as a web hosting plan in their name. It stays outside the VAT.</p>
<p>Other countries have their own rules, so check with your tax office or accountant. If you are not registered for VAT, GST or sales tax, you simply recharge what you paid.</p>
<h2>When you pay up front</h2>
<p>For a long trip, do not wait for the final invoice. Send an expenses invoice as soon as you have booked, or ask for a <a href="/deposit-invoice/">deposit</a> that covers travel. You should not be lending your client the price of a flight.</p>""" + CTA,
"faq": [("Should expenses go on a separate invoice?", "They can go on the same invoice as your fee, on their own lines. Use a separate invoice when you bill the travel before the work is done."),
        ("Do I have to send receipts with the invoice?", "Send them if your contract says so or the client asks. Keep the originals in every case."),
        ("Can I add a markup to travel expenses?", "Yes, if the client agreed to it. Most travel is charged at cost."),
        ("Do I charge VAT on travel expenses?", "In the UK, a VAT-registered business adds VAT when it recharges its own travel, even if the ticket had no VAT. Rules differ in other countries.")],
"related": [("/blog/how-to-invoice-for-mileage-reimbursement/", "How to invoice for mileage"), ("/consulting-invoice/", "Consulting invoice"), ("/deposit-invoice/", "Deposit invoice")]},
{
"slug": "how-to-invoice-for-materials-and-labor", "date": "2026-12-24",
"title": "How to Invoice for Materials and Labor (with Example)",
"desc": "How to show labor and materials on an invoice, whether to list every item, how to add a markup, and what to do about sales tax, VAT and deposits.",
"h1": "How to invoice for materials and labor",
"body": """<p class="lede">Put labor first and materials below it, on separate lines. The client sees what they paid you for your time and what they paid for paint, timber or parts, and you have a clean record for tax.</p>
<h2>Example</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>Labor: prepare and paint living room and hall (hours)</td><td>14</td><td>65.00</td><td>910.00</td></tr>
<tr><td>Materials: primer and 3 cans of paint</td><td>1</td><td>186.40</td><td>186.40</td></tr>
<tr><td>Materials: filler, sandpaper, masking tape</td><td>1</td><td>24.75</td><td>24.75</td></tr>
<tr><td>Waste removal</td><td>1</td><td>40.00</td><td>40.00</td></tr>
<tr><td><b>Total</b></td><td></td><td></td><td><b>1,161.15</b></td></tr></tbody></table>
<h2>How much detail to give</h2>
<p>It depends on how you priced the job:</p>
<table><thead><tr><th>You quoted</th><th>What to show</th></tr></thead><tbody>
<tr><td>A fixed price</td><td>The price you quoted, on one or two lines. You do not owe the client a list of screws.</td></tr>
<tr><td>Time and materials</td><td>Hours, hourly rate and each group of materials, with receipts if you agreed to share them.</td></tr>
<tr><td>Cost plus a percentage</td><td>Every material at cost, then your percentage on its own line.</td></tr>
</tbody></table>
<h2>Adding a markup on materials</h2>
<p>Many trades add a markup to cover the time spent choosing, collecting and storing materials, and the risk of breakage. A 20% markup on 100 makes the price 120. That leaves you a margin of 16.7%, not 20%, because the margin is measured against the selling price. The <a href="/profit-margin-calculator/">profit margin calculator</a> works out both.</p>
<p>You do not have to print your markup on a fixed-price invoice. On a cost-plus job you do, because that is what the client agreed to.</p>
<h2>Tax on labor and materials</h2>
<ul>
<li><b>United States:</b> many states tax materials but treat labor differently, and the rules change from state to state and with the type of job. Separate lines let you tax only what is taxable. Your state's revenue department has the details.</li>
<li><b>United Kingdom:</b> if you are VAT-registered, VAT normally goes on both. If you work for a contractor under CIS, tax is held back from the labor and not from the materials you paid for, so the split decides how much you are paid.</li>
<li><b>Australia, Canada and New Zealand:</b> if you are registered for GST or HST, it normally goes on both.</li>
</ul>
<h2>Get the materials paid first</h2>
<p>On a bigger job, ask for a deposit that covers the materials before you order them. Then take it off the final invoice as an amount already paid. For the job above, a deposit of 200 paid at the start leaves 961.15 to pay at the end. The <a href="/deposit-invoice/">deposit invoice</a> shows how to set it out.</p>
<h2>If the materials cost more than you quoted</h2>
<p>Tell the client before you buy, not on the invoice. Send a short message with the old price, the new price and the reason, and keep their reply. On the invoice, put the difference on its own line, such as "Extra: oak instead of pine, agreed 12 January".</p>""" + CTA,
"faq": [("Do I have to list every material?", "No. Group small items together. List each one only if you agreed to work at cost plus a percentage, or the client asks."),
        ("Should I show my markup on materials?", "On a fixed-price job, no. On a cost-plus job, yes, because the client agreed to pay it as a percentage."),
        ("Do I charge tax on labor?", "It depends on where you are. In the UK, Australia and Canada, registered businesses normally charge VAT or GST on both. In the US it depends on the state and the type of work."),
        ("Is it labor or labour?", "Labor in American English, labour in British, Canadian and Australian English. Use the one your client uses.")],
"related": [("/construction-invoice/", "Construction invoice"), ("/handyman-invoice/", "Handyman invoice"), ("/blog/how-to-invoice-for-subcontractors/", "How to invoice as a subcontractor")]},
{
"slug": "how-to-invoice-a-day-rate", "date": "2026-12-24",
"title": "How to Invoice a Day Rate: Half Days, Overtime, Example",
"desc": "How to bill by the day: what counts as a day, how to charge half days and overtime, what to agree first, and an example day rate invoice.",
"h1": "How to invoice a day rate",
"body": """<p class="lede">With a day rate, the quantity is the number of days and the rate is your price for one day. Write the dates in the description, so the client can check them against their own calendar.</p>
<h2>Example day rate invoice</h2>
<table class="tbl"><thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody><tr><td>Camera operator, 9–11 February (days)</td><td>3</td><td>480.00</td><td>1,440.00</td></tr>
<tr><td>Half day: kit check, 8 February</td><td>1</td><td>260.00</td><td>260.00</td></tr>
<tr><td>Overtime, 10 February (hours)</td><td>2</td><td>90.00</td><td>180.00</td></tr>
<tr><td><b>Total</b></td><td></td><td></td><td><b>1,880.00</b></td></tr></tbody></table>
<p>In the <a href="/">invoice generator</a>, open Design and currency and choose Days under "Bill items by", and the column is labelled for you.</p>
<h2>Say what a day is</h2>
<p>"One day" can mean seven hours or twelve. Before you start, agree:</p>
<ul>
<li>How many hours are in a day, and whether lunch counts.</li>
<li>When overtime begins, and what it costs.</li>
<li>Whether travel days are paid, and at what rate.</li>
<li>What happens if the client cancels.</li>
</ul>
<h2>Half days</h2>
<p>A half day usually costs a little more than half of a full day, because it is hard to sell the other half. In the example a full day is 480, so half would be 240, and the half-day price is 260. If you would rather not do half days at all, put "minimum booking: one day" in your quote.</p>
<h2>Overtime</h2>
<p>Turn your day rate into an hourly rate first. A day of 480 for 8 hours is 60 an hour. At time and a half, overtime is 90 an hour. Get the extra hours agreed on the day, with a quick message that says "OK to stay until 8 pm?", and quote the date on the invoice.</p>
<h2>Cancelled days</h2>
<p>If a client cancels the evening before, you have lost the day. Many freelancers use a sliding scale, for example 100% with less than 24 hours' notice and 50% with less than 72 hours. It only holds if the client accepted it before the booking. On the invoice, call it what it is: "Cancellation fee, 9 February, less than 24 hours' notice".</p>
<h2>How to work out your day rate</h2>
<p>Add up what you need in a year: your pay, tax, holidays, equipment and insurance. Divide by the days you can really sell. Do not count on more than 200 to 220 a year once holidays, admin and quiet weeks are taken out. If you need 80,000 and sell 200 days, your rate is 400 a day. The <a href="/hourly-rate-calculator/">hourly rate calculator</a> does the same sum by the hour.</p>
<h2>When to send it</h2>
<p>For a short job, send the invoice the day it ends. For a long booking, bill every week or every two weeks, so you never have a month of unpaid days behind you.</p>""" + CTA,
"faq": [("How do I write a day rate on an invoice?", "Put the number of days in the quantity column, the price for one day in the rate column, and the dates in the description."),
        ("How much is a half day?", "It is your choice, but many people charge a little more than half of the day rate, because the other half is hard to sell."),
        ("How do I charge overtime on a day rate?", "Divide the day rate by the hours in your day, multiply by your overtime rate such as 1.5, and add it as a separate line with the hours."),
        ("Can I charge for a cancelled day?", "Yes, if the client accepted your cancellation terms before the booking.")],
"related": [("/timesheet-invoice/", "Timesheet invoice"), ("/freelance-invoice/", "Freelance invoice"), ("/hourly-rate-calculator/", "Hourly rate calculator")]},
{
"slug": "how-to-correct-an-invoice", "date": "2026-12-24",
"title": "How to Correct a Mistake on an Invoice You Already Sent",
"desc": "Sent an invoice with the wrong amount, name or tax? What to do in each case, when you need a credit note, and an email to copy.",
"h1": "How to correct an invoice you already sent",
"body": """<p class="lede">Do not edit the old invoice and send it again as if nothing happened. Your client may have both copies, and your numbers will not match theirs. Fix it with a second document that points to the first.</p>
<h2>What to do in each case</h2>
<table><thead><tr><th>The mistake</th><th>How to fix it</th></tr></thead><tbody>
<tr><td>You charged too much</td><td>Send a <a href="/credit-note-generator/">credit note</a> for the difference. Quote the invoice number.</td></tr>
<tr><td>You charged too little</td><td>Send a second invoice for the difference that quotes the first one.</td></tr>
<tr><td>The tax is wrong</td><td>Send a credit note for the whole invoice, then a new invoice with the right tax.</td></tr>
<tr><td>Wrong client name or company</td><td>Credit the whole invoice and send a new one. The name has to be the business that pays.</td></tr>
<tr><td>Wrong bank details</td><td>Tell the client at once, by phone as well as email, then send a new copy.</td></tr>
<tr><td>A typo that changes nothing about who pays, what for or how much</td><td>Send a corrected copy with the same number, marked "Corrected copy".</td></tr>
<tr><td>You have not sent it yet</td><td>Just change it. No credit note needed.</td></tr>
</tbody></table>
<h2>Example: you charged 100 too much</h2>
<p>Invoice INV-0042 says 1,250.00. It should have been 1,150.00.</p>
<ol>
<li>Make a credit note, CN-0003, for 100.00. Write "Credit for invoice INV-0042: price corrected".</li>
<li>Send it with a short note.</li>
<li>The client pays 1,150.00. In your records, INV-0042 and CN-0003 sit together and the balance is zero.</li>
</ol>
<p>Some clients would rather have one clean document. Then credit all of INV-0042 and send INV-0043 for 1,150.00.</p>
<h2>Never use the same number twice</h2>
<p>A new invoice gets the next number in your list, even when it replaces an old one. Two different invoices with the same number are the first thing an accountant or a tax inspector will ask about. A gap is fine if you can show why, so keep the cancelled invoice and its credit note. Our guide to <a href="/invoice-number/">invoice numbers</a> has more on this.</p>
<h2>An email you can copy</h2>
<blockquote><p><b>Subject:</b> Correction to invoice INV-0042</p>
<p>Hi Sam,</p>
<p>There is a mistake on invoice INV-0042 that I sent on Monday: the design work should be 1,150.00, not 1,250.00. I have attached credit note CN-0003 for the 100.00 difference, so the amount to pay is 1,150.00. The due date stays the same.</p>
<p>Sorry for the extra paperwork.</p></blockquote>
<h2>If the client has already paid</h2>
<p>The documents are the same. The only question is the money. If they paid too much, refund it or take it off the next invoice, whichever they prefer, and write that on the credit note. If they paid too little, the second invoice covers the rest.</p>
<h2>VAT and GST</h2>
<p>If you are registered for VAT or GST, the credit note also corrects the tax you owe, so it has to show the tax. Ireland's Revenue, for example, asks for a credit note when the price goes down and a supplementary invoice when it goes up. In Australia the document is called an adjustment note. If the wrong invoice is already in a tax return, ask your accountant which return the correction goes in.</p>
<h2>How to catch it next time</h2>
<p>Before you press send, check four things: the client's legal name, the amount against the quote, the tax rate and the due date. Those four are the easiest to get wrong.</p>""" + CTA,
"faq": [("Can I edit an invoice after sending it?", "Not in secret. Send a credit note, a second invoice or a clearly marked corrected copy, so both sides have the same record."),
        ("Do I cancel the invoice or send a credit note?", "They go together. A credit note for the full amount cancels the invoice, and you then send a new one."),
        ("Can I reuse the number of a cancelled invoice?", "No. Give the new invoice the next number and keep the cancelled one in your records."),
        ("What if I sent the invoice to the wrong client?", "Tell them, credit the invoice in full, and send a new invoice with a new number to the right client.")],
"related": [("/credit-note-generator/", "Credit note generator"), ("/blog/credit-note-vs-invoice/", "Credit note vs invoice"), ("/invoice-number/", "Invoice numbers")]},
]
