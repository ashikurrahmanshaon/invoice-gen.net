#!/usr/bin/env python3
"""Generates the static HTML pages for invoice-gen.net.
Run from the repo root:  python3 tools/build_pages.py .
"""
import re
import json, os, sys, html

ROOT = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import page_dates as PD
PAGE_DATES = PD.load()   # what each page said last time it was built
SEEN_DATES = {}          # what each page says in this build
SITE = "https://invoice-gen.net"
# Your social media pages. Paste each full link here once the page exists, e.g.
# "https://www.facebook.com/invoicegen", "https://x.com/invoicegen", "https://www.linkedin.com/company/invoice-gen"
# They are added to Google's knowledge panel data and as icons in the footer.
SOCIAL = []
from urllib.parse import quote as _q

def og_image(path):
    """the social share picture for this page (made by tools/og_images.py), or the general one"""
    slug = "home" if path == "/" else path.strip("/").replace("/", "-")
    if os.path.exists(os.path.join(ROOT, "assets", "og", slug + ".png")):
        return f"{SITE}/assets/og/{slug}.png"
    return f"{SITE}/assets/img/og-image.png"

def share_bar(path, title):
    u = _q(SITE + path, safe=""); t = _q(title, safe="")
    links = [
        ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}", '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>'),
        ("X", f"https://x.com/intent/post?url={u}&amp;text={t}", '<path d="M4 4l16 16M20 4 4 20"/>'),
        ("LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={u}", '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>'),
        ("WhatsApp", f"https://wa.me/?text={t}%20{u}", '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/><path d="M9 9c0 3 3 6 6 6l1-1.5-2-1-1 1c-1 0-2.5-1.5-2.5-2.5l1-1-1-2z"/>'),
    ]
    a = "".join(f'<a class="share-btn" href="{h}" target="_blank" rel="noopener nofollow" aria-label="Share on {n}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ic}</svg><span>{n}</span></a>' for n, h, ic in links)
    return f'<div class="share-bar"><span class="share-h">Share this</span>{a}<button type="button" class="share-btn" data-copy="{SITE + path}" aria-label="Copy link"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg><span>Copy link</span></button></div>'
import hashlib as _hl, glob as _gl
def _asset_version(root):
    h = _hl.md5()
    for f in sorted(_gl.glob(os.path.join(root, "assets/css/style.css")) + _gl.glob(os.path.join(root, "assets/js/*.js")) + _gl.glob(os.path.join(root, "assets/brand/*.svg"))):
        h.update(open(f, "rb").read())
    return h.hexdigest()[:8]
V = _asset_version(sys.argv[1] if len(sys.argv) > 1 else ".")  # changes whenever a stylesheet or script changes
SESSION_JS = '<script>(function(d){d.classList.add("js");try{for(var i=0;i<localStorage.length;i++){if(/^sb-.+-auth-token$/.test(localStorage.key(i))){d.classList.add("has-session");break;}}}catch(e){}})(document.documentElement);</script>'

# Google Tag Manager (container GTM-KG3ZMS55 holds the GA4 tag G-H0N8B0ZCWV).
# Consent Mode v2: analytics on by default, off in the EEA/UK/Switzerland until the visitor agrees
# (assets/js/consent.js shows the choice there). Advertising storage stays off everywhere.
GTM_ID = "GTM-KG3ZMS55"
_EEA = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"]
GTM_JS = ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
          'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"granted"});'
          'gtag("consent","default",{analytics_storage:"denied",region:' + json.dumps(_EEA).replace(" ", "") + '});'
          'try{var c=localStorage.getItem("ig-consent");if(c==="granted"||c==="denied")gtag("consent","update",{analytics_storage:c});}catch(e){}'
          '(function(w,d,s,l,i){if(navigator.webdriver)return;w[l]=w[l]||[];w[l].push({"gtm.start":new Date().getTime(),event:"gtm.js"});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src="https://www.googletagmanager.com/gtm.js?id="+i;f.parentNode.insertBefore(j,f);})(window,document,"script","dataLayer","' + GTM_ID + '");</script>')
GTM_NOSCRIPT = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>'

SPEC_JS = '<script type="speculationrules">{"prefetch":[{"source":"document","where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":["/login/*","/dashboard/*","/*\\\\?*"]}}]},"eagerness":"moderate"}]}</script>'

LOGO_SVG = '<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="32" fill="#059669"/><g transform="translate(32 32) scale(1.24) translate(-32 -32)"><path d="M23 15h18a3 3 0 0 1 3 3v31l-3-2.4-3 2.4-3-2.4-3 2.4-3-2.4-3 2.4-3-2.4-3 2.4V18a3 3 0 0 1 3-3z" fill="#fff"/><path d="m26.2 31.8 4.2 4.2 8.2-8.6" fill="none" stroke="#059669" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></g></svg>'

TOOLS = [
    ("/", "Invoice generator", "Bill a client and get paid"),
    ("/quote-generator/", "Quote generator", "Price a job before you start"),
    ("/receipt-generator/", "Receipt generator", "Confirm a payment you received"),
    ("/proforma-invoice/", "Proforma invoice", "Send a preliminary bill"),
    ("/estimate-maker/", "Estimate maker", "Give a rough cost upfront"),
    ("/timesheet-invoice/", "Timesheet invoice", "Bill shifts and hours worked"),
    ("/invoice-with-qr-code/", "Invoice with QR code", "Clients scan the code and pay"),
    ("/credit-note-generator/", "Credit note generator", "Refund or correct an invoice"),
    ("/purchase-order-generator/", "Purchase order generator", "Order goods from a supplier"),
    ("/commercial-invoice-generator/", "Commercial invoice generator", "Ship goods abroad, clear customs"),
]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_pages
import blog_pages as BLOG
import calc_pages as CALC
import guide_extra as GX
CALC_ICON = '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 18.5h8"/>'
COUNTRY = [(x[0], x[1], x[2]) for x in seo_pages.COUNTRY_PAGES]
INDUSTRY = [
    ("/contractor-invoice/", "Contractor invoice"),
    ("/cleaning-invoice/", "Cleaning invoice"),
    ("/consulting-invoice/", "Consulting invoice"),
    ("/photography-invoice/", "Photography invoice"),
    ("/self-employed-invoice/", "Self-employed invoice"),
    ("/freelance-invoice/", "Freelance invoice"),
] + [(x[0], x[1]) for x in seo_pages.TRADE_PAGES]
GUIDES = [
    ("/how-to-make-an-invoice/", "How to make an invoice"),
    ("/invoice-template/", "Invoice templates"),
    ("/invoice-vs-receipt/", "Invoice vs receipt"),
    ("/payment-terms/", "Payment terms explained"),
    ("/payment-reminder/", "Payment reminder emails"),
] + [(x[0], x[1]) for x in seo_pages.GUIDE_PAGES]
TOOL_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>'
TOOL_PATHS = {x[0] for x in seo_pages.COUNTRY_PAGES + seo_pages.TRADE_PAGES} | {"/quote-generator/", "/receipt-generator/", "/proforma-invoice/", "/estimate-maker/", "/timesheet-invoice/", "/invoice-with-qr-code/", "/contractor-invoice/", "/cleaning-invoice/", "/consulting-invoice/", "/photography-invoice/", "/self-employed-invoice/", "/invoice-template/", "/freelance-invoice/", "/credit-note-generator/", "/purchase-order-generator/", "/commercial-invoice-generator/"}
def _svg(path):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + path + '</svg>'
TOOL_ICONS = {
    "/": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    "/quote-generator/": '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
    "/receipt-generator/": '<path d="M6 3h12v18l-2-1.5-2 1.5-2-1.5-2 1.5-2-1.5L6 21z"/><path d="m9 11 2 2 4-4"/>',
    "/proforma-invoice/": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 15h.01M12 15h.01M15 15h.01"/>',
    "/estimate-maker/": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18.5h6"/>',
    "/timesheet-invoice/": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "/invoice-with-qr-code/": '<rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><path d="M14 14h2v2h-2zM18 14h2M20 17v3M14 20h3"/>',
    "/credit-note-generator/": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 14h6"/>',
    "/purchase-order-generator/": '<path d="M3 4h2l2.4 11.2a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.5L21 8H6"/><circle cx="10" cy="20" r="1"/><circle cx="17" cy="20" r="1"/>',
    "/commercial-invoice-generator/": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
}
TOOLS_MENU = ('<div class="np-col"><span class="np-h">Documents</span>' +
    "".join(f'<a href="{u}"><span class="np-ico">{_svg(TOOL_ICONS.get(u, ""))}</span><span><b>{n}</b><small>{d}</small></span></a>' for u, n, d in TOOLS) +
    '</div><div class="np-col np-biz"><span class="np-h">By business</span>' +
    "".join(f'<a href="{u}">{n.replace(" invoice", "")}</a>' for u, n in INDUSTRY[:8]) +
    '<a class="np-all" href="/guides/">All guides →</a></div>')
# ---------------------------------------------------------------- header menus (desktop dropdowns, mobile sections)
_CHEV_ICO = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
_CHEV = '<svg class="mm-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
_MI = {
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "fx": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3-1.6M12 6v2M12 16v2"/>',
    "word": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M8.5 12l1.2 5 1.8-4 1.8 4 1.2-5"/>',
    "xls": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 12l5 5M14 12l-5 5"/>',
    "print": '<path d="M7 8V3h10v5M7 17H5a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="7" y="14" width="10" height="7" rx="1"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M19 19v2H6"/>',
}
def _mi(u, n, d, ico):
    return f'<a href="{u}" class="mm-item"><span class="mm-ico">{_svg(TOOL_ICONS.get(u) or _MI[ico])}</span><span><b>{n}</b><small>{d}</small></span></a>'
def _ml(items):
    return "".join(f'<a href="{u}" class="mm-link">{n}</a>' for u, n in items)
MENUS = {
 "tools": ("/invoice-tools/", "Tools", '<div class="mm-col mm-wide"><span class="mm-h">Make a document</span>' + "".join([
     _mi("/", "Invoice generator", "Create and download a PDF invoice", "doc"),
     _mi("/quote-generator/", "Quote generator", "Price a job before you start", "doc"),
     _mi("/receipt-generator/", "Receipt generator", "Confirm a payment you received", "doc"),
     _mi("/proforma-invoice/", "Proforma invoice", "For customs or payment in advance", "doc"),
     _mi("/estimate-maker/", "Estimate maker", "An approximate price for a job", "doc"),
     _mi("/timesheet-invoice/", "Timesheet invoice", "Bill hours and shifts", "doc"),
     _mi("/invoice-with-qr-code/", "Invoice with QR code", "Clients scan it to pay", "doc"),
     _mi("/credit-note-generator/", "Credit note", "Refund or correct an invoice", "doc"),
     _mi("/purchase-order-generator/", "Purchase order", "Order from a supplier", "doc"),
     _mi("/commercial-invoice-generator/", "Commercial invoice", "For export and customs", "doc")]) +
     '</div><div class="mm-col"><span class="mm-h">Calculators</span>' + _ml([
     ("/vat-calculator/", "VAT calculator"), ("/gst-calculator/", "GST calculator"), ("/sales-tax-calculator/", "Sales tax calculator"),
     ("/due-date-calculator/", "Net 30 / due date calculator"), ("/late-fee-calculator/", "Late fee calculator"),
     ("/hourly-rate-calculator/", "Hourly rate calculator"), ("/profit-margin-calculator/", "Profit margin calculator")]) +
     '</div><div class="mm-col"><span class="mm-h">Helpers</span>' + _ml([
     ("/invoice-email-template/", "Invoice email generator"), ("/invoice-number-generator/", "Invoice number generator"),
     ("/currency-converter/", "Currency converter")]) + '<a class="mm-all" href="/invoice-tools/">All tools</a></div>'),
 "templates": ("/invoice-template/", "Templates", '<div class="mm-col mm-wide"><span class="mm-h">Free templates</span>' + "".join([
     _mi("/invoice-template/", "Online invoice template", "Fill it in here, download a PDF", "doc"),
     _mi("/invoice-template-word/", "Word template", "Editable .docx download", "word"),
     _mi("/invoice-template-excel/", "Excel template", "With formulas for the totals", "xls"),
     _mi("/blank-invoice-template/", "Blank printable invoice", "PDF to fill in by hand", "print")]) +
     '</div><div class="mm-col"><span class="mm-h">By business</span>' + _ml([(u, n.replace(" invoice", "")) for u, n in INDUSTRY]) +
     '</div><div class="mm-col"><span class="mm-h">By country</span>' + _ml([(u, n) for u, n, d in COUNTRY]) + '</div>'),
 "guides": ("/guides/", "Guides", '<div class="mm-col mm-wide"><span class="mm-h">Start here</span>' + "".join([
     _mi("/how-to-make-an-invoice/", "How to make an invoice", "What to include, step by step", "book"),
     _mi("/how-to-write-a-quote/", "How to write a quote", "Win the job with a clear price", "book"),
     _mi("/payment-terms/", "Net payment terms", "Net 30, Net 60, EOM explained", "book")]) +
     '</div><div class="mm-col"><span class="mm-h">Getting paid</span>' + _ml([
     ("/payment-reminder/", "Payment reminder emails"), ("/invoice-number/", "How to number invoices"), ("/invoice-vs-receipt/", "Invoice vs receipt"),
     ("/blog/getting-paid-faster/", "Get paid faster"), ("/blog/tax-invoice/", "What is a tax invoice")]) +
     '<a class="mm-all" href="/guides/">All guides</a><a class="mm-all" href="/blog/">Blog</a></div>'),
}
# phones get a plain menu: four things to make, then three places to look (the long lists stay on computers)
_NQ = [("/", "Invoice"), ("/quote-generator/", "Quote"), ("/receipt-generator/", "Receipt"), ("/estimate-maker/", "Estimate")]
_NSUB = {"tools": ("calc", "Calculators and more documents"), "templates": ("word", "Online, Word, Excel, by business"), "guides": ("book", "How to invoice and get paid")}
def _menu_html(path):
    quick = '<div class="nav-quick"><span class="nq-h">Create</span>' + "".join(
        f'<a href="{u}" class="nq"{" aria-current=\"page\"" if path == u else ""}><span class="nq-ico">{_svg(TOOL_ICONS[u])}</span>{n}</a>' for u, n in _NQ) + '</div>'
    out = [quick, f'<a href="/" class="nav-top nav-home"{" aria-current=\"page\"" if path == "/" else ""}>Invoice generator</a>']
    for key, (href, label, panel) in MENUS.items():
        cur = (key == "tools" and (path == "/invoice-tools/" or (path in TOOL_PATHS and path not in ("/invoice-template/", "/freelance-invoice/", "/self-employed-invoice/") and path not in {u for u, n in INDUSTRY} and path not in {u for u, n, d in COUNTRY}) or path in {x["path"] for x in CALC.CALCS})) \
            or (key == "templates" and (path.startswith("/invoice-template") or path == "/blank-invoice-template/" or path in {u for u, n in INDUSTRY} or path in {u for u, n, d in COUNTRY})) \
            or (key == "guides" and (path == "/guides/" or path.startswith("/blog/") or path in {u for u, n in GUIDES} and not path.startswith("/invoice-template")))
        ac = ' aria-current="page"' if cur else ""
        ico, sub = _NSUB[key]
        out.append(f'<div class="mm" data-mm><a href="{href}" class="nav-top"{ac}><span class="nav-ico">{_svg(_MI[ico])}</span>{label}<small class="nav-sub">{sub}</small></a><button type="button" class="mm-btn" aria-expanded="false" aria-label="Show {label.lower()} menu">{_CHEV}</button><div class="mm-panel"><div class="mm-inner">{panel}</div></div></div>')
    return "".join(out)
WORDMARK = '<span class="brand-name">invoice-gen<span class="tld">.net</span></span>'


# ---------------------------------------------------------------- css: minified copy for the live site
import re as _re
_css = open(os.path.join(ROOT, "assets/css/style.css"), encoding="utf-8").read()
_css = _re.sub(r"/\*.*?\*/", "", _css, flags=_re.S)
_css = _re.sub(r"\s+", " ", _css)
_css = _re.sub(r"\s*([{};,>])\s*", r"\1", _css).replace(";}", "}")
open(os.path.join(ROOT, "assets/css/style.min.css"), "w", encoding="utf-8").write(_css.strip())

def head(title, desc, path, extra_ld=None, noindex=False):
    url = SITE + path
    # Bing flags titles over 70 characters and Google cuts them near 60: drop the brand suffix on long ones
    if title.endswith(" | invoice-gen.net") and len(title) > 65:
        title = title[: -len(" | invoice-gen.net")]
    # Keep meta descriptions within 160 characters (Bing flags longer ones): drop trailing sentences first
    if len(desc) > 160:
        _parts = _re.split(r'(?<=[.!?])\s+', desc)
        while len(_parts) > 1 and len(" ".join(_parts)) > 160:
            _parts.pop()
        _d = " ".join(_parts)
        if len(_d) > 160 or len(_d) < 70:
            _d = desc[:157].rsplit(" ", 1)[0].rstrip(",;:") + "…"
        desc = _d
    ld = [{
        "@context": "https://schema.org", "@type": "WebSite", "name": "invoice-gen.net", "alternateName": ["InvoiceGen", "invoice-gen", "Invoice Gen", "Invoice Generator"], "url": SITE + "/",
        "inLanguage": "en", "publisher": {"@id": SITE + "/#org"},
    }, dict({
        "@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "invoice-gen.net", "url": SITE + "/",
        "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png", "width": 512, "height": 512},
        "email": "support@invoice-gen.net",
        "description": "Free online invoice generator: invoices, quotes, receipts, estimates and proforma invoices as PDF.",
    }, **({"sameAs": SOCIAL} if SOCIAL else {}))]
    if extra_ld:
        ld += extra_ld
    ld_html = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in ld)
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{GTM_JS}
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
{'' if path == "/404.html" else f'<link rel="canonical" href="{url}">'}
<link rel="alternate" type="application/rss+xml" title="invoice-gen.net blog" href="{SITE}/rss.xml">
{SPEC_JS}
<meta name="theme-color" content="#0b3a2b">
<meta property="og:type" content="{'article' if extra_ld and any(x.get("@type") == "Article" for x in extra_ld) else 'website'}">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="invoice-gen.net">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image(path)}?v={V}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{title}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_image(path)}?v={V}">
<meta name="twitter:image:alt" content="{title}">
<link rel="icon" href="/favicon.ico?v={V}" sizes="48x48">
<link rel="icon" href="/favicon.svg?v={V}" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png?v={V}" sizes="32x32" type="image/png">
<link rel="icon" href="/assets/img/favicon-16.png?v={V}" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png?v={V}">
<link rel="mask-icon" href="/assets/brand/safari-pinned-tab.svg?v={V}" color="#059669">
<link rel="manifest" href="/site.webmanifest?v={V}">
<meta name="application-name" content="invoice-gen.net">
<meta name="apple-mobile-web-app-title" content="invoice-gen.net">
<meta name="msapplication-TileColor" content="#ffffff">
<meta name="format-detection" content="telephone=no">
<link rel="preload" href="/assets/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.min.css?v={V}">
{SESSION_JS}
<script src="/assets/js/consent.js?v={V}" defer></script>
{ld_html}
</head>
<body>
{GTM_NOSCRIPT}
<a class="sr-only" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="invoice-gen.net home">{LOGO_SVG}{WORDMARK}</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Main">
      <div class="nav-main">{_menu_html(path)}</div>
      <div class="nav-actions">
        <a href="#" data-auth="in" data-signout hidden>Log out</a>
        <a class="btn btn-primary btn-sm" href="/dashboard/" data-auth="in" hidden>Dashboard</a>
        <a class="nav-avatar" href="/dashboard/#settings" data-auth="in" hidden aria-label="Your account"><span id="navAvatar">?</span></a>
        <a href="/login/" data-auth="out">Log in</a>
        <a class="btn btn-primary btn-sm" href="/login/?signup=1" data-auth="out">Sign up free</a>
      </div>
    </nav>
  </div>
</header>
'''

TRUST = [
    ('<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>', "Private by default", "Nothing you type leaves your browser unless you save it to an account."),
    ('<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>', "Secure sign-in", "HTTPS everywhere, passwords stored encrypted, and only you can open your invoices."),
    ('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 14l2 2 4-4"/>', "Free, no watermark", "Every PDF is clean and yours. No trial, no card, no limit on invoices."),
    ('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>', "Made for anywhere", "150+ currencies, A4 or US Letter, and local date and number formats."),
]
TRUST_HTML = "".join(f'<li><span class="ft-ico">{_svg(i)}</span><span><b>{t}</b><small>{d}</small></span></li>' for i, t, d in TRUST)
FOOT_CTA = '''  <div class="wrap">
    <div class="foot-cta">
      <div>
        <h2>Make your next invoice in under a minute</h2>
        <p>Free, no sign-up, no watermark. Download a polished PDF or send it with Gmail, Outlook or WhatsApp.</p>
      </div>
      <div class="foot-cta-btns">
        <a class="btn btn-white" href="/#create">Create an invoice</a>
        <a class="btn btn-ghost-light" href="/login/?signup=1">Create free account</a>
      </div>
    </div>
  </div>
'''
FOOT = '''<footer class="site-footer">
<!--CTA-->  <div class="wrap"><ul class="foot-trust" aria-label="Why people trust invoice-gen.net">''' + TRUST_HTML + '''</ul></div>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a class="brand" href="/" aria-label="invoice-gen.net home">''' + LOGO_SVG + WORDMARK + '''</a>
      <p>Professional invoices, quotes and receipts for freelancers and small businesses around the world.</p>
      <a class="foot-mail" href="mailto:support@invoice-gen.net">''' + _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>') + '''support@invoice-gen.net</a>
    </div>
    <nav class="foot-mini" aria-label="Main pages"><a href="/">Invoice generator</a><a href="/invoice-template/">Invoice templates</a><a href="/quote-generator/">Quote generator</a><a href="/invoice-tools/">All tools</a><a href="/receipt-generator/">Receipt generator</a><a href="/guides/">Guides</a><a href="/estimate-maker/">Estimate maker</a><a href="/blog/">Blog</a></nav>
    <div class="foot-sec">
      <h2>Tools</h2>
      <ul><li><a href="/invoice-tools/">All tools</a></li>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n, d in TOOLS) + '''<li><a href="/currency-converter/">Currency converter</a></li><li><a href="/vat-calculator/">VAT calculator</a></li><li><a href="/hourly-rate-calculator/">Hourly rate calculator</a></li></ul>
    </div>
    <div class="foot-sec">
      <h2>By business</h2>
      <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in INDUSTRY[:8]) + '''<li><a href="/invoice-tools/">All templates</a></li></ul>
    </div>
    <div class="foot-sec">
      <h2>By country</h2>
      <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n, d in COUNTRY) + '''</ul>
    </div>
    <div class="foot-sec">
      <h2>Guides</h2>
      <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in GUIDES[:6]) + '''<li><a href="/blog/">Blog</a></li></ul>
    </div>
    <div class="foot-sec">
      <h2>Company</h2>
      <ul>
        <li><a href="/about/">About</a></li>
        <li><a href="/contact/">Contact</a></li>
        <li><a href="/privacy/">Privacy policy</a></li>
        <li><a href="/terms/">Terms of use</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <span>&copy; <span data-year>2026</span> invoice-gen.net. All rights reserved.</span>
    <nav class="foot-legal" aria-label="Legal"><a class="fl-m" href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/contact/">Contact</a></nav>
  </div>
</footer>
'''

BASE_JS = f'''<script src="/assets/js/config.js?v={V}" defer></script>
<script src="/assets/js/core.js?v={V}" defer></script>
<script src="/assets/js/motion.js?v={V}" defer></script>
'''
PDF_JS = '''<script src="/assets/vendor/jspdf.umd.min.js?v=2.5.1" defer></script>
<script src="/assets/vendor/jspdf.plugin.autotable.min.js?v=3.8.2" defer></script>
'''

_BI = lambda d: '<svg class="bi" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'
_BI_ARROW = _BI('<path d="M5 12h14m-5-5 5 5-5 5"/>')
_BI_USER = _BI('<path d="M15 19a6 6 0 0 0-12 0"/><circle cx="9" cy="8" r="4"/><path d="M19 8v6M16 11h6"/>')
_BI_LOGIN = _BI('<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4M10 17l5-5-5-5M15 12H3"/>')
_BI_GRID = _BI('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>')
def _btn_icons(h):
    """Give text-only buttons an icon that says what they do: arrow to go somewhere, person to sign up, door to log in."""
    def rep(m):
        open_tag, text = m.group(1), m.group(2)
        t = text.strip().lower()
        if not t or "btn-icon" in open_tag:
            return m.group(0)
        if "sign up" in t or "free account" in t:
            return f"{open_tag}{_BI_USER}<span class='bl'>{text}</span></a>"
        if t in ("log in", "sign in"):
            return f"{open_tag}{_BI_LOGIN}<span class='bl'>{text}</span></a>"
        if t == "dashboard":
            return f"{open_tag}{_BI_GRID}<span class='bl'>{text}</span></a>"
        return f"{open_tag}<span class='bl'>{text}</span>{_BI_ARROW.replace('class=\"bi\"', 'class=\"bi bi-go\"')}</a>"
    return re.sub(r'(<a\b[^>]*class="btn\b[^"]*"[^>]*>)([^<]+)</a>', rep, h)

def page(path, title, desc, main, scripts="", ld=None, noindex=False, chrome=True, cta=True):
    h = head(title, desc, path, ld, noindex)
    if not chrome:
        a = h.index('<header class="site-header">'); b = h.index('</header>') + len('</header>\n')
        h = h[:a] + h[b:]
        h = h.replace('<body>', '<body class="app-body">')
        # dashboard: no saved login in this browser -> straight to the login page, before anything renders
        h = h.replace('</head>', '<script>if(!document.documentElement.classList.contains("has-session"))location.replace("/login/?next="+encodeURIComponent(location.pathname+location.search+location.hash));</script>\n</head>')
    if path in ("/login/", "/dashboard/", "/app/"):
        # sign-in pages: start fetching the sign-in library and connecting to the server right away
        h = h.replace("</head>", '<link rel="preconnect" href="https://qmzwikvsmvdzirurzkxb.supabase.co" crossorigin>\n<link rel="preload" href="/assets/vendor/supabase.js?v=2.45.4" as="script">\n</head>', 1)
    html = h + '<main id="main">\n' + main + "\n</main>\n" + (FOOT.replace("<!--CTA-->", FOOT_CTA if cta else "") if chrome else "") + BASE_JS + scripts + "</body>\n</html>\n"
    html = _btn_icons(html)
    # tables of figures get a box that scrolls sideways, so on a narrow phone a column is never cut off
    html = re.sub(r'(<table class="tbl">.*?</table>)', r'<div class="tbl-wrap">\1</div>', html, flags=re.S)
    html = PD.stamp(path, html, PAGE_DATES, SEEN_DATES)
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    if path.endswith(".html"):
        out = os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", out)

ICON_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0-4-4m4 4 4-4M5 19h14"/></svg>'
ICON_SEND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 3 10 14M21 3l-7 18-4-7-7-4 18-7z"/></svg>'

# ---------------------------------------------------------------- home
FAQ = [
    ("Can I bill hours and shifts?", "Yes. Choose Timesheet in the row above the invoice. Add each shift with the date, work type, start, end and break, and the hours and total are worked out for you. The PDF includes the full timesheet."),
    ("Is invoice-gen.net really free?", "Yes. Making invoices, downloading them as PDF, printing and sending them are free with no limit. A free account adds saved invoices, saved clients and payment tracking."),
    ("Do I need an account to make an invoice?", "No. Fill in the invoice and press Download PDF. Your draft stays in this browser tab while you work. Create an account only when you want your invoices and clients kept for next time."),
    ("How do I send an invoice by email?", "Press Send by email and check the message that is written for you. Choose Gmail, Outlook, Yahoo Mail, your own email app or WhatsApp: the PDF downloads and a new message opens, ready to send. Attach the PDF and press send. It goes from your own address, so replies come to you. On a phone, Share PDF hands the invoice straight to the app you choose."),
    ("Which currencies can I use?", "150+ currencies including US Dollar, Euro, British Pound, Canadian Dollar, Australian Dollar, Swiss Franc, Japanese Yen and Indian Rupee. Amounts are formatted correctly for the currency you pick."),
    ("Can I add my logo, tax and discounts?", "Yes. Add your logo, a tax or VAT rate, a percentage or fixed discount, shipping, and any amount already paid. The balance due updates as you type."),
    ("Is my invoice data private?", "Without an account, your invoice never leaves your browser. With an account, invoices are stored in a secured database where only you can read them. We don't sell or share your data."),
]
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
app_ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": "invoice-gen.net invoice generator",
          "url": SITE + "/", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "isAccessibleForFree": True,
          "browserRequirements": "Requires JavaScript",
          "featureList": ["PDF invoice download with no watermark", "Quotes, estimates, receipts, proforma invoices, credit notes and purchase orders",
                          "Timesheet invoices billed by shifts and hours", "150+ currencies and regional tax formats (VAT, GST, sales tax)",
                          "Send with Gmail, Outlook, Yahoo Mail, WhatsApp or any email app", "Your own logo and brand colour"],
          "description": "Free online invoice generator. Create professional invoices, download PDF and email them to clients."}
howto_ld = {"@context": "https://schema.org", "@type": "HowTo", "name": "How to make an invoice online", "step": [
    {"@type": "HowToStep", "name": "Fill in the invoice", "text": "Type your business details, your client and each item straight onto the invoice."},
    {"@type": "HowToStep", "name": "Check the totals", "text": "Add tax, discount or shipping. Totals and balance due update as you type."},
    {"@type": "HowToStep", "name": "Download or send", "text": "Download a PDF, print it, or send it with Gmail, Outlook, WhatsApp or your own email app."}]}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import home_section
HOME = home_section.build(FAQ, ICON_DL, ICON_SEND)

page("/", "Free Invoice Generator & Maker (InvoiceGen): Create PDF Invoices",
     "Create an invoice online for free in under a minute. No sign-up, no watermark. Add your logo, tax and any of 150+ currencies, then download a PDF or email it.",
     HOME, f'<script src="/assets/js/invoice.js?v={V}" defer></script>\n<script src="/assets/js/pdf.js?v={V}" defer></script>\n<script src="/assets/js/app.js?v={V}" defer></script>\n',
     [app_ld, faq_ld, howto_ld])

# ---------------------------------------------------------------- keyword tool pages
# Each page is the full working generator, opened with its own document type,
# plus a short guide and FAQ written for that search.
GEN_JS = f'<script src="/assets/js/invoice.js?v={V}" defer></script>\n<script src="/assets/js/pdf.js?v={V}" defer></script>\n<script src="/assets/js/app.js?v={V}" defer></script>\n'

def guide_band(h2, intro, cols):
    items = "".join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in cols)
    return f'''<section class="band" aria-label="{h2}">
  <div class="wrap split-2">
    <div>
      <h2>{h2}</h2>
      <p class="lede">{intro}</p>
    </div>
    <dl class="feat">{items}</dl>
  </div>
</section>

'''

def related_band(path):
    links = [(u, n) for u, n in INDUSTRY if u != path][:5] + [(u, n) for u, n, d in TOOLS if u not in ("/", path)][:3]
    if path in ("/invoice-template/", "/", "/self-employed-invoice/", "/freelance-invoice/"):
        links = [("/invoice-template-word/", "Word invoice template"), ("/invoice-template-excel/", "Excel invoice template"), ("/blank-invoice-template/", "Blank printable invoice")] + links
    items = "".join(f'<li><a href="{u}"><b>{n}</b></a></li>' for u, n in links)
    return f'''<section class="band band-line" aria-label="More invoice generators">
  <div class="wrap">
    <h2>More free generators</h2>
    <ul class="chips-links">{items}</ul>
    {share_bar(path, "Free online invoice tools")}
  </div>
</section>

'''

def tool_page(path, doc, title, desc, h1, lead, guide, faq, mode="standard", unit="", region=""):
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    ld_app = dict(app_ld, name="invoice-gen.net " + h1.lower(), url=SITE + path, description=desc)
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": h1, "item": SITE + path}]}
    main = home_section.build(faq, ICON_DL, ICON_SEND, h1=h1, lead=lead, doc=doc, extra=guide_band(*guide) + related_band(path), mode=mode, unit=unit, region=region, first="pay" if path == "/invoice-with-qr-code/" else "")
    page(path, title, desc, main, GEN_JS, [ld_app, ld_faq, crumb])

tool_page("/timesheet-invoice/", "Invoice",
    "Timesheet Invoice Generator: Bill Hours and Shifts (Free PDF)",
    "Turn your shifts into an invoice. Add date, start, end and break; hours and totals work themselves out. For restaurant, kitchen and hourly work. Free PDF.",
    "Free Timesheet Invoice Generator",
    "Bill the hours you worked. Add each shift with its start, end and break, and the hours, total and tax are worked out for you. Then download a clean PDF with your timesheet attached.",
    ("What goes on a timesheet invoice", "Hourly workers in restaurants, kitchens, hotels, cleaning and events are paid for time. A clear timesheet invoice shows every shift, so the client can check it and pay quickly.", [
        ("Every shift", "Date, work type, start and end time, break and hours for each day you worked."),
        ("Breaks taken off", "Unpaid breaks are subtracted, so the hours match what you are owed."),
        ("Night shifts", "A shift that ends after midnight, like 22:00 to 02:00, still counts the right hours."),
        ("Total hours and rate", "One summary line: total hours times your rate per hour."),
        ("Tax and registration", "Add VAT or sales tax, and your tax or company number in the notes."),
        ("Where you worked", "Add the work address. It shows next to the client as Ship to.")]),
    [("How are the hours worked out?", "Hours are the time from start to end, minus the break. If the end time is earlier than the start, the shift ran past midnight and the hours are counted correctly. You can also type the hours yourself."),
     ("Can I add my logo?", "Yes. Tap Add your logo at the top of the invoice. It appears on the PDF above your name."),
     ("Who is this for?", "Anyone paid by the hour: kitchen and restaurant staff, house and cleaning help, bar and event staff, carers, tutors and freelancers who track time."),
     ("Is it free?", "Yes. Creating and downloading timesheet invoices is free, with no watermark and no sign-up. A free account saves your invoices and clients.")],
    mode="timesheet")

tool_page("/quote-generator/", "Quotation",
    "Free Quote Generator: Create a Professional Quotation PDF | invoice-gen.net",
    "Make a professional quote in minutes. Add your logo, items, tax and a valid-until date, then download the PDF or email it. Free, no sign-up.",
    "Free Quote Generator",
    "Price the job before you start. Fill in the quotation, set how long the price is valid, then download a polished PDF or email it to your client.",
    ("What to put on a quote", "A clear quote wins the job and avoids arguments later. These are the parts clients look for.", [
        ("Quote number and date", "So you and your client can refer to the same version."),
        ("Valid until", "How long the price holds. 14 or 30 days is common."),
        ("Itemised work", "Each task or product with quantity and price."),
        ("Tax and discounts", "Show them separately so the total is easy to check."),
        ("Terms", "Deposit, payment schedule and what is not included."),
        ("Next step", "Tell the client how to accept, for example by replying to the email.")]),
    [("What is the difference between a quote and an invoice?", "A quote is the price you offer before the work starts. An invoice asks for payment after the client has agreed and the work or delivery is done. When a quote is accepted, change the title to Invoice and send it as your bill."),
     ("Is this quote generator free?", "Yes. Creating, downloading and printing quotes is free with no limit and no watermark. A free account lets you save quotes and keep a client list."),
     ("How long should a quote be valid?", "Most businesses use 14 or 30 days. Set the Valid until date on the quote so the client knows when the price may change."),
     ("Can I turn a quote into an invoice?", "Yes. Open the quote, change the title at the top from Quotation to Invoice, update the dates and download or send it again.")])

tool_page("/receipt-generator/", "Receipt",
    "Free Receipt Generator: Make a Payment Receipt PDF Online | invoice-gen.net",
    "Create a professional payment receipt in seconds. Add what was paid, the payment date and method, then download a PDF or email it. Free receipt maker, no sign-up.",
    "Free Receipt Generator",
    "Confirm a payment you received. Fill in the receipt, mark it as paid, then download the PDF or email it to your customer.",
    ("What to put on a receipt", "A receipt is proof of payment. Customers keep it for their records and tax, so make it complete.", [
        ("Receipt number", "A unique number for every payment."),
        ("Payment date", "The day the money was received."),
        ("What was paid for", "Each item or service with its price."),
        ("Amount and currency", "The total received, with tax shown if you charge it."),
        ("Payment method", "Cash, card, bank transfer or PayPal. Pick it under Paid by."),
        ("Your business details", "Name, address and tax ID if you have one.")]),
    [("What is the difference between a receipt and an invoice?", "An invoice asks for payment. A receipt confirms that payment has been received. Many businesses send an invoice first and a receipt once the client pays."),
     ("How do I show that the receipt is paid?", "Receipts are marked as paid automatically. The amount paid matches the total, the balance shows zero and the PDF gets a Paid stamp. For a part payment, change the amount paid."),
     ("Is the receipt generator free?", "Yes, it's free with no limit and no watermark. You don't need an account to download or print receipts."),
     ("Can I email a receipt?", "Yes. Press Send by email and choose Gmail, Outlook, Yahoo Mail, your own email app or WhatsApp. The receipt downloads as a PDF and a message opens, ready to send. Attach the PDF and press send.")])

tool_page("/proforma-invoice/", "Proforma Invoice",
    "Proforma Invoice Generator: Free Proforma Invoice PDF",
    "Create a proforma invoice online for free. Ideal for advance payments, customs and international orders. Add items, tax and shipping, then download the PDF or email it.",
    "Free Proforma Invoice Generator",
    "Send a preliminary bill before the goods ship or the work begins. Fill in the proforma invoice, then download the PDF or email it to your buyer.",
    ("When to use a proforma invoice", "A proforma invoice tells the buyer exactly what they will be billed, before the sale is final.", [
        ("Advance payment", "Ask for a deposit or full payment before you start."),
        ("International orders", "Buyers often need one to arrange import permits or a letter of credit."),
        ("Customs", "Shows the value and description of goods being shipped."),
        ("Internal approval", "Lets the buyer's finance team approve the purchase."),
        ("Shipping and terms", "Include delivery cost, delivery date and payment terms."),
        ("Final invoice later", "Send a normal invoice once the goods are delivered.")]),
    [("What is a proforma invoice?", "A proforma invoice is a preliminary bill sent before goods are delivered or work is done. It shows what the buyer will pay but is not a demand for payment in the accounting sense."),
     ("Is a proforma invoice legally binding?", "Usually not. It's an estimate of the final invoice. Rules differ by country, so check with your accountant for tax purposes."),
     ("Can I convert a proforma into a final invoice?", "Yes. Change the title at the top to Invoice, update the number and dates, and send it once the order is complete."),
     ("Is it free?", "Yes. Creating and downloading proforma invoices is free, with no watermark and no sign-up.")])

tool_page("/estimate-maker/", "Estimate",
    "Free Estimate Maker: Create a Job Estimate PDF Online | invoice-gen.net",
    "Make a professional estimate for any job in minutes. Itemise labour and materials, add tax and a valid-until date, then download the PDF or email it. Free, no sign-up.",
    "Free Estimate Maker",
    "Give your client a clear idea of the cost before you start. Fill in the estimate, then download a polished PDF or email it.",
    ("What to put on an estimate", "Estimates are approximate, so explain what the price depends on.", [
        ("Labour and materials", "List them on separate lines so the client sees where the money goes."),
        ("Valid until", "Prices for materials change. Say how long the estimate holds."),
        ("Assumptions", "What you expect to find on the job, and what would change the price."),
        ("Tax", "Add your tax or VAT rate so the total is realistic."),
        ("Deposit", "If you need one before starting, say how much in the terms."),
        ("Contact details", "So the client can accept or ask questions quickly.")]),
    [("What is the difference between an estimate and a quote?", "An estimate is an approximate price that may change as the work goes on. A quote is a fixed price for the work described. Use whichever matches how you price the job."),
     ("Is the estimate maker free?", "Yes. Make, download and print estimates for free, with no limit and no watermark."),
     ("Can I turn an estimate into an invoice?", "Yes. When the job is done, change the title to Invoice, adjust the amounts to the final figures and send it."),
     ("Can I add my logo?", "Yes. Click Add your logo at the top of the estimate. It appears on the PDF too.")])

# ---------------------------------------------------------------- login
import app_pages
LOGIN = app_pages.login_markup()
# ---------------------------------------------------------------- invoices by business
tool_page("/contractor-invoice/", "Invoice",
    "Contractor Invoice Template: Labour and Materials (Free PDF)",
    "Create a contractor invoice with labour, materials, deposits and tax. Free template for builders, electricians, plumbers and handymen. Download the PDF or email it.",
    "Free Contractor Invoice Template",
    "Bill a job the way clients expect: labour and materials on separate lines, the deposit taken off, and the balance clear. Download the PDF or send it by email.",
    ("How to invoice a contracting job", "Clients compare your invoice with the quote. Keep the same structure so it is easy to approve.", [
        ("Job address", "Add the site address in the client details or the notes, so the invoice matches the job."),
        ("Labour", "One line per trade or stage, with hours or days and your rate."),
        ("Materials", "List the main materials with quantity and unit price. Group small parts as one line."),
        ("Deposit", "Enter any deposit already paid in Amount paid. The balance due updates by itself."),
        ("Changes", "Add agreed extra work as its own line, like Additional socket, kitchen."),
        ("Licence and tax", "Put your licence or registration number in an extra field, and add sales tax or VAT if you charge it.")]),
    [("What should a contractor invoice include?", "Your business name and licence number, the client and job address, a unique invoice number and date, labour and materials as separate lines, tax, any deposit paid, the balance due and how to pay."),
     ("Should I list materials separately?", "Yes. Clients trust an invoice more when they can see labour and materials apart. It also makes it easier to match the invoice against your quote."),
     ("How do I show a deposit?", "Enter the deposit in Amount paid. The invoice shows the total, the amount already paid and the balance still due."),
     ("Is it free?", "Yes. Make and download as many contractor invoices as you need, with no watermark and no sign-up.")])

tool_page("/cleaning-invoice/", "Invoice",
    "Free Cleaning Invoice Template: Bill Hours and Visits | invoice-gen.net",
    "Make a cleaning invoice in minutes. Add each visit's start and end time and the hours and total are worked out for you. For house and office cleaners. Free PDF.",
    "Free Cleaning Invoice Template",
    "Add each cleaning visit with its date, type, start and end time. Hours, total and tax are worked out for you, and the PDF lists every visit so your client can check it.",
    ("What a cleaning invoice should show", "Regular clients pay faster when they can see exactly which visits they are paying for.", [
        ("Each visit", "Date, type of clean, start and end time, and hours."),
        ("Type of clean", "Regular clean, deep cleaning, end of tenancy, office or windows."),
        ("Hourly rate", "One rate per hour, shown next to the total hours."),
        ("Supplies", "If you charge for products, choose Invoice in the row above the page and add them as lines."),
        ("Address", "Add the cleaning address as the work address. It shows as Ship to."),
        ("Payment details", "Bank details or a payment link in the notes, so paying takes a minute.")]),
    [("Can I invoice by the hour?", "Yes. This page opens a timesheet invoice: enter start and end times and the hours are worked out for you, minus any break."),
     ("Can I invoice a fixed price per clean?", "Yes. Choose Invoice in the row above the page and add each clean as a line with quantity 1 and your price."),
     ("How often should I invoice regular clients?", "Weekly or monthly is common. Add all visits in the period to one invoice so your client pays once."),
     ("Is it free?", "Yes. Cleaning invoices are free to make and download, with no watermark.")],
    mode="timesheet")

tool_page("/invoice-with-qr-code/", "Invoice",
    "Invoice with QR Code: Free Payment QR Invoice Generator",
    "Make an invoice with a payment QR code. Paste a PayPal, Stripe or Wise link, a euro IBAN or a UPI ID and your client scans to pay. Free PDF, no sign-up.",
    "Invoice with QR Code",
    "Add a code your client can scan with a phone to pay you. Paste your PayPal, Stripe or Wise link, a euro IBAN or a UPI ID, and the code prints next to the total on your PDF.",
    ("What the code does", "One box takes any of these and makes the right kind of code. The money goes straight to your account.", [
        ("PayPal.Me link", "Opens your PayPal page with the balance and currency filled in."),
        ("Stripe, Wise or another payment page", "Opens your page. The amount is printed next to the code."),
        ("Euro IBAN", "A bank transfer code (EPC, also called GiroCode) with your IBAN, the amount and the invoice number."),
        ("UPI ID", "Opens the client's UPI app with the amount in rupees filled in."),
        ("On screen", "The code on the PDF is also a link for payment pages, so clients reading on a computer can click it."),
        ("Always up to date", "Change an item, the tax or a deposit and the code changes with the balance.")]),
    [("How do I add a QR code to an invoice?", "Fill in the invoice, open Payment QR code and paste your payment link, IBAN or UPI ID. The code appears next to the total and prints on the PDF."),
     ("Does my client need an app to scan it?", "For PayPal, Stripe, Wise and other payment pages, the phone's camera is enough. Bank transfer codes are scanned inside a banking app, and UPI codes inside a UPI app."),
     ("Which banks read the IBAN code?", "It follows the European Payments Council standard for euro transfers, used by banking apps in countries such as Germany, Austria, Belgium, Finland and the Netherlands. Not every bank supports it, so the IBAN is printed next to the code too."),
     ("Is this the tax QR code my country requires?", "No. It is a payment code. It does not replace the Swiss QR-bill, the ZATCA code in Saudi Arabia or the signed code on Indian e-invoices, which come from official systems."),
     ("Do you take a fee?", "No. We never touch the money. PayPal, Stripe or your bank may charge their usual fees."),
     ("Is it free?", "Yes. Make and download invoices with a QR code for free, with no sign-up and no watermark.")])

tool_page("/credit-note-generator/", "Credit Note",
    "Credit Note Generator: Free Credit Note Template (PDF)",
    "Free credit note generator. Refund or reduce an invoice the right way: link the original invoice, list what you are crediting and download a PDF credit note.",
    "Free Credit Note Generator",
    "Refund part of an invoice, correct a mistake or give a discount after the fact. Link the original invoice, list what you are crediting, and download a clean PDF credit note.",
    ("When to send a credit note", "Never delete or edit an invoice you already sent. Issue a credit note against it instead.", [
        ("Refunds", "The client returned goods or you are refunding part of the price."),
        ("Mistakes", "The invoice charged too much, or the wrong tax. Credit it, then send a correct invoice."),
        ("Discounts", "You agreed a discount after the invoice went out."),
        ("Cancelled work", "Part of the job was cancelled after you invoiced it."),
        ("Original invoice", "Put the invoice number in Original invoice so both sides can match them."),
        ("Numbering", "Credit notes get their own sequence: CN-0001, CN-0002.")]),
    [("What is a credit note?", "A document that reduces or cancels the amount on an invoice you already sent. It shows the original invoice number, what is being credited and the total credit."),
     ("Is a credit note the same as a refund?", "Not quite. A credit note records that the client owes less. You can then refund the money or take it off their next invoice."),
     ("Do I need to show VAT on a credit note?", "If the original invoice had VAT, show the VAT being credited too, at the same rate."),
     ("Is it free?", "Yes. Make and download credit notes for free, with no sign-up and no watermark.")])

tool_page("/purchase-order-generator/", "Purchase Order",
    "Purchase Order Generator: Free PO Template (PDF)",
    "Free purchase order generator. Create a PO with your order lines, delivery address, delivery date and payment terms, then download the PDF or email it to your supplier.",
    "Free Purchase Order Generator",
    "Order from a supplier the professional way. List what you are buying, where and when to deliver it, and your payment terms, then download a PDF purchase order.",
    ("What a purchase order includes", "A PO is the buyer's document. When the supplier accepts it, it becomes the agreement for the order.", [
        ("PO number", "Your own reference, such as PO-0001. The supplier puts it on their invoice."),
        ("Vendor", "The supplier you are ordering from."),
        ("Order lines", "Each item with quantity and agreed price."),
        ("Delivery", "Ship-to address and the date you need it by."),
        ("Payment terms", "For example Net 30, so the supplier knows when they will be paid."),
        ("Quote reference", "If the supplier quoted first, add their quote number.")]),
    [("What is a purchase order?", "A document a buyer sends to a supplier to order goods or services. It lists the items, prices, delivery details and payment terms."),
     ("What is the difference between a purchase order and an invoice?", "The buyer sends a purchase order to place an order. The supplier sends an invoice to ask for payment, usually quoting the PO number."),
     ("Do small businesses need purchase orders?", "They are optional, but they help you track what you ordered and check supplier invoices before paying."),
     ("Is it free?", "Yes, free with no sign-up and no watermark.")])

tool_page("/commercial-invoice-generator/", "Commercial Invoice",
    "Commercial Invoice Generator: Free Template for Export (PDF)",
    "Free commercial invoice generator for international shipping. Add Incoterms, country of origin, HS codes and the consignee, then download a PDF for customs.",
    "Free Commercial Invoice Generator",
    "Ship goods abroad with the document customs ask for. Add the buyer and consignee, Incoterms, country of origin and HS codes, then download a clean PDF commercial invoice.",
    ("What customs look for", "A commercial invoice is the main document customs use to check and value a shipment.", [
        ("Seller and buyer", "Full names and addresses, plus tax or EORI numbers if you have them."),
        ("Goods", "A clear description of each item, quantity, unit price and total value."),
        ("HS code", "The tariff code for the goods, such as 6109.10 for cotton T-shirts."),
        ("Country of origin", "Where the goods were made, not where they ship from."),
        ("Incoterms", "Who pays for shipping and insurance, such as FOB or DAP."),
        ("Declaration", "A statement that the details are true, signed by the exporter.")]),
    [("What is a commercial invoice?", "An invoice for goods shipped across a border. Customs use it to check what is in the shipment, its value and where it was made."),
     ("Is a commercial invoice the same as a proforma invoice?", "No. A proforma is a quote or advance invoice sent before shipping. The commercial invoice goes with the shipment and is the final record of the sale."),
     ("Do I need HS codes?", "Most countries expect them. They decide the duty rate. Check your country's tariff lookup if you are not sure."),
     ("Is it free?", "Yes, free with no sign-up and no watermark.")])

tool_page("/consulting-invoice/", "Invoice",
    "Consulting Invoice Template: Hourly and Retainer Billing (Free)",
    "Create a consulting invoice for hourly work, day rates or retainers. Free template with tax, 150+ currencies and PDF download. Send it by email or WhatsApp.",
    "Free Consulting Invoice Template",
    "Bill hours, days or a monthly retainer. Describe the work clearly, set your rate and currency, then download a polished PDF or email it to your client.",
    ("How consultants usually bill", "Pick the model you agreed with the client and keep it the same on every invoice.", [
        ("Hourly", "Hours as the quantity and your hourly rate. Describe the work and the period."),
        ("Day rate", "Switch Bill items by to Days in the options and enter the number of days."),
        ("Retainer", "One line, like Advisory retainer, October 2026, with quantity 1."),
        ("Expenses", "Travel or software at cost, each on its own line."),
        ("Purchase order", "Large companies often need their PO number. Add it in PO / ref."),
        ("Currency", "Invoice in your client's currency to make paying easy.")]),
    [("How do I write a consulting invoice?", "Add your details and your client's, give the invoice a number and due date, then list your hours, days or retainer with the rate. Add tax if you are registered and put your payment details in the notes."),
     ("What payment terms do consultants use?", "Net 14 or Net 30 is common. Companies often pay on a 30-day cycle, so agree the terms before you start."),
     ("Can I bill in another currency?", "Yes. Choose from 150+ currencies in the options panel. Amounts are formatted the way your client expects."),
     ("Is it free?", "Yes, with no limit and no watermark.")],
    unit="hours")

tool_page("/photography-invoice/", "Invoice",
    "Photography Invoice Template: Shoots, Editing, Prints (Free)",
    "Make a photography invoice for shoots, editing, prints and travel. Free template with your logo, deposits and PDF download. For wedding, event and portrait work.",
    "Free Photography Invoice Template",
    "Bill a shoot the way you quoted it: session, editing, prints and travel on their own lines, with your logo on top and any booking deposit taken off the balance.",
    ("What to put on a photography invoice", "A clear invoice also reminds the client what they are getting.", [
        ("Session", "The shoot itself, with the date and length, like Wedding coverage, 8 hours."),
        ("Editing", "Number of edited images or hours of retouching."),
        ("Products", "Prints, albums or USB, each with quantity and price."),
        ("Travel", "Mileage or travel fee as a separate line."),
        ("Booking deposit", "Enter the deposit in Amount paid so the balance due is right."),
        ("Usage", "For commercial work, note the licence or usage rights in the terms.")]),
    [("Should I take a deposit?", "Most photographers take 25 to 50 percent to book the date. Invoice the deposit first, then enter it as Amount paid on the final invoice."),
     ("Can I add my logo?", "Yes. Tap Add your logo at the top of the invoice. It appears on the PDF."),
     ("How do I mark an invoice as paid?", "Set the status to Paid in the options. The PDF gets a Paid stamp, which works as a receipt."),
     ("Is it free?", "Yes. No watermark and no sign-up needed.")])

tool_page("/self-employed-invoice/", "Invoice",
    "Self-Employed Invoice Template: Free, Blank & Printable (PDF)",
    "Free self-employed invoice template for sole traders and freelancers in the UK, US and worldwide. Blank, simple and printable: fill it in online and download the PDF. No sign-up.",
    "Self-Employed Invoice Template",
    "A blank, simple invoice template for self-employed people and sole traders. Fill it in online with your own name, your client and the work, then download or print a clean PDF in a minute. No company or sign-up needed.",
    ("Invoicing when you are self-employed", "A sole trader invoice needs the same basics as any business invoice.", [
        ("Your name", "Your own name or trading name, with your address and email."),
        ("Unique number", "Number every invoice in order, like INV-0001, INV-0002."),
        ("What you did", "A short, plain description and the date or period of the work."),
        ("Tax", "Only add VAT or sales tax if you are registered to charge it."),
        ("Payment", "Your bank details or payment link in the notes."),
        ("Records", "Keep a copy of every invoice for your tax return. A free account saves them for you.")]),
    [("Can I send an invoice without a company?", "Yes. Self-employed people and sole traders invoice under their own name. Use your name or trading name at the top."),
     ("Do I have to charge tax?", "Only if you are registered for VAT, GST or sales tax. If you are not, leave the tax rate at 0."),
     ("How do I number my invoices?", "Use a simple sequence and never reuse a number. invoice-gen.net counts up for you automatically."),
     ("Is it free?", "Yes. Free to make, download and print, with no watermark.")])

page("/login/", "Log in or sign up | invoice-gen.net", "Log in to invoice-gen.net to keep your invoices and clients and see what has been paid.",
     LOGIN, f'<script src="/assets/js/invoice.js?v={V}" defer></script>\n<script src="/assets/js/auth.js?v={V}" defer></script>\n', noindex=True, cta=False)

# ---------------------------------------------------------------- dashboard
DASH = app_pages.dash_markup(LOGO_SVG, WORDMARK)
page("/dashboard/", "Dashboard | invoice-gen.net", "Your saved invoices and clients on invoice-gen.net.",
     DASH, f'<script src="/assets/js/invoice.js?v={V}" defer></script>\n<script src="/assets/js/pdf.js?v={V}" defer></script>\n<script src="/assets/js/dashboard.js?v={V}" defer></script>\n', noindex=True, chrome=False)

# ---------------------------------------------------------------- country and trade pages (tools/seo_pages.py)
for _p in seo_pages.COUNTRY_PAGES + seo_pages.TRADE_PAGES:
    tool_page(_p[0], _p[3], _p[4], _p[5], _p[6], _p[7], _p[8], _p[9], mode=_p[10], unit=_p[11], region=_p[12])

# ---------------------------------------------------------------- app editor (logged in)
_ed = home_section.build(FAQ, ICON_DL, ICON_SEND)
_a = _ed.index('<div class="gen-head">'); _b = _ed.index('<!--/head-->') + len('<!--/head-->')
_ed = _ed[:_a] + _ed[_b:]
_ed = _ed[:_ed.index('<section class="band', _ed.index('</dialog>'))]
_ed = _ed.replace('aria-labelledby="gen-title"', 'aria-labelledby="wsTitle"')
WS = app_pages.workspace_markup(_ed, LOGO_SVG, WORDMARK)
page("/app/", "Invoice editor | invoice-gen.net", "Create and edit invoices in your invoice-gen.net account.",
     WS, f'<script src="/assets/js/invoice.js?v={V}" defer></script>\n<script src="/assets/js/pdf.js?v={V}" defer></script>\n<script src="/assets/js/app.js?v={V}" defer></script>\n', noindex=True, chrome=False)

# ---------------------------------------------------------------- articles
import datetime
def _head_cta(body):
    """Pages that end with a call to action also get it under the heading, so visitors from search can start at once."""
    dl = re.search(r'<div class="dl-card">.*?<p class="dl-meta">(.*?)</p>\s*<a class="btn btn-primary btn-icon" href="([^"]+)" download>(.*?)</a>\s*<a class="dl-alt" href="([^"]+)">(.*?)</a>', body, re.S)
    if dl:
        # the file is what the visitor came for: same button, same words and same link as the card further down
        label = re.sub(r"<[^>]+>", "", re.sub(r"<svg\b.*?</svg>", "", dl.group(3), flags=re.S)).strip()
        return (f'\n    <p class="ph-cta ph-dl"><a class="btn btn-primary btn-icon" href="{dl.group(2)}" download>{ICON_DL}<span class="bl">{label}</span></a>'
                f'<span>{dl.group(1)}</span><a class="ph-alt" href="{dl.group(4)}">{dl.group(5)}</a></p>')
    m = re.search(r'<div class="cta-box">.*?<a class="btn btn-primary" href="([^"]+)">(.*?)</a>', body, re.S)
    if not m:
        return ""
    return f'\n    <p class="ph-cta"><a class="btn btn-primary" href="{m.group(1)}">{m.group(2)}</a><span>Free, no sign-up. PDF in one click.</span></p>'

_PLAIN = ("/about/", "/contact/", "/privacy/", "/terms/")
def _slug(t):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", t).lower()).strip("-")[:60]

def _toc(body):
    """Give every h2 an id and return (body, toc html). Skips the call-to-action heading."""
    items = []
    def rep(m):
        attrs, text = m.group(1), m.group(2)
        if 'id="' in attrs or text.strip() == "Make your invoice now":
            return m.group(0)
        sid = _slug(text); items.append((sid, re.sub(r"<[^>]+>", "", text)))
        return f'<h2{attrs} id="{sid}">{text}</h2>'
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", rep, body, flags=re.S)
    if len(items) < 3:
        return body, ""
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return body, f'<nav class="toc" aria-label="On this page"><p class="toc-h">On this page</p><ol>{lis}</ol></nav>'

def _toc_inline(toc):
    """The contents list inside the article, for screens with no sidebar: one line until tapped, so the text starts at once."""
    if not toc:
        return ""
    ol = toc[toc.index("<ol>"):toc.index("</ol>") + 5]
    n = ol.count("<li>")
    return ('<nav class="toc toc-inline" aria-label="On this page"><details><summary><span class="toc-h">On this page</span>'
            f'<span class="toc-n">{n} sections</span>{_CHEV_ICO}</summary>{ol}</details></nav>')

def _more(path, n=5):
    """A few other guides and articles for the sidebar, different on each page, so every guide gets links."""
    pool = [("/how-to-make-an-invoice/", "How to make an invoice"), ("/payment-terms/", "Net payment terms explained"),
            ("/payment-reminder/", "Payment reminder emails"), ("/invoice-vs-receipt/", "Invoice vs receipt")]
    pool += [(x[0], x[1]) for x in seo_pages.GUIDE_PAGES]
    pool += [("/blog/" + b["slug"] + "/", b["h1"]) for b in BLOG.POSTS]
    pool = [x for x in pool if x[0] != path]
    k = int(_hl.md5(path.encode()).hexdigest(), 16)
    pick = [pool[(k + i * 7) % len(pool)] for i in range(len(pool))]
    seen, out = set(), []
    for u, t in pick:
        if u not in seen:
            seen.add(u); out.append((u, t))
        if len(out) == n:
            break
    lis = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in out)
    return f'<div class="side-more"><p class="toc-h">More guides</p><ul>{lis}</ul></div>'

def article(path, title, desc, h1, crumbs_name, body, ld=None):
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": crumbs_name, "item": SITE + path}]}
    plain = path in _PLAIN
    toc = ""
    if not plain:
        body, toc = _toc(body)
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    mins = max(2, round(words / 220))
    meta = "" if plain else f'\n    <p class="art-meta"><span>By the invoice-gen.net team</span><span>Updated <time datetime="{PD.MOD_ISO}">{PD.MOD_SHORT}</time></span><span>{mins} min read</span></p>'
    lede = "" if plain else f'\n    <p class="lede">{html.escape(desc)}</p>'
    side = ""
    if toc:
        side = f'''<aside class="art-side">{toc}
  <div class="side-cta"><p class="side-cta-h">Make an invoice now</p><p>Free, no sign-up, no watermark.</p><a class="btn btn-primary" href="/#create">Open the generator</a></div>
  {_more(path)}
</aside>'''
    main = f'''<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / {crumbs_name}</p>
    <h1>{h1}</h1>{lede}{meta}{_head_cta(body)}
  </div>
</section>
<div class="art-wrap{' has-side' if side else ''}">
<article class="article">
{_toc_inline(toc)}
{body}
{share_bar(path, h1) if not plain else ""}
</article>
{side}
</div>'''
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
              "mainEntityOfPage": SITE + path, "datePublished": PD.PUB_ISO, "dateModified": PD.MOD_ISO,
              "author": {"@type": "Organization", "name": "invoice-gen.net", "url": SITE + "/"},
              "publisher": {"@type": "Organization", "name": "invoice-gen.net", "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png"}},
              "image": og_image(path)}
    extra = [art_ld] if not plain else []
    page(path, title, desc, main, "", [crumb_ld] + extra + (ld or []))

CTA = '''  <div class="cta-box">
    <h2>Make your invoice now</h2>
    <p>Free, no sign-up needed. Download the PDF or email it to your client.</p>
    <a class="btn btn-primary" href="/#create">Open the invoice generator</a>
  </div>'''

article("/how-to-make-an-invoice/", "How to Make an Invoice: Step-by-Step Guide and Free Template",
        "How to make an invoice step by step: what to include, a finished example, rules by country, common mistakes, and a free generator to create one online.",
        "How to make an invoice", "How to make an invoice", '''  <p>An invoice is a request for payment. It tells your client what you did, how much it costs, and when and how to pay. A clear invoice gets paid faster and keeps your records straight for tax time.</p>
''' + GX.top_for("/how-to-make-an-invoice/") + '''
  <h2>What every invoice must include</h2>
  <ul>
    <li><strong>The word “Invoice”</strong> at the top, so it isn't mistaken for a quote.</li>
    <li><strong>A unique invoice number</strong>, such as INV-0001, INV-0002. Never reuse a number.</li>
    <li><strong>Issue date and due date.</strong> The due date is the date payment is expected.</li>
    <li><strong>Your details:</strong> business name, address, email, phone, and your tax or VAT number if you have one.</li>
    <li><strong>Your client's details:</strong> name or company, address and email.</li>
    <li><strong>Each item or service</strong> with a short description, quantity, rate and line amount.</li>
    <li><strong>Subtotal, tax, discount and total</strong>, clearly shown.</li>
    <li><strong>How to pay:</strong> bank details, PayPal or a payment link.</li>
  </ul>
  <h2>Step by step</h2>
  <ol>
    <li>Open the <a href="/">invoice generator</a> and add your logo and business details.</li>
    <li>Give the invoice a number. invoice-gen.net counts up for you automatically.</li>
    <li>Set the issue date and a due date. 7, 14 or 30 days are common.</li>
    <li>Add your client's name, address and email.</li>
    <li>List each service or product. Use plain descriptions your client will recognise, like “Logo design, 3 concepts”.</li>
    <li>Add tax if you charge it, plus any discount or shipping.</li>
    <li>Write payment instructions in the Notes box.</li>
    <li>Download the PDF or press Send by email.</li>
  </ol>
  <h2>Choosing payment terms</h2>
  <table>
    <thead><tr><th>Term</th><th>Meaning</th></tr></thead>
    <tbody>
      <tr><td>Due on receipt</td><td>Pay as soon as the invoice arrives.</td></tr>
      <tr><td>Net 7 / Net 14</td><td>Pay within 7 or 14 days of the issue date.</td></tr>
      <tr><td>Net 30</td><td>Pay within 30 days. Common for companies.</td></tr>
      <tr><td>50% upfront</td><td>Half before work starts, half on delivery. Good for new clients.</td></tr>
    </tbody>
  </table>
  <h2>Tips for getting paid faster</h2>
  <ul>
    <li>Send the invoice the day the work is delivered.</li>
    <li>Make paying easy: put full payment details on the invoice.</li>
    <li>Send a polite reminder a few days before the due date.</li>
    <li>Mark invoices as paid so you always know who still owes you.</li>
  </ul>
''' + GX.extra_for("/how-to-make-an-invoice/")[0] + CTA, GX.extra_for("/how-to-make-an-invoice/")[1])

tool_page("/invoice-template/", "Invoice",
    "Free Invoice Template: Fill In Online, Download PDF (No Sign-Up)",
    "Free invoice template you fill in online. Add your logo, choose a design, colour and any of 150+ currencies, then download a PDF or email it. No Word or Excel needed.",
    "Free Invoice Template",
    "A ready-made invoice template you fill in right here, like a form. Add your logo, pick Classic, Modern or Minimal, and download a clean PDF. Nothing to install, no Word or Excel columns to fix.",
    ("How to fill in the template for your business", "The template is the same for everyone. What changes is how you write the lines.", [
        ("Freelancer or consultant", "Hours as the quantity and your hourly rate as the rate. Describe the work and the dates."),
        ("Designer or developer", "One line per deliverable or project stage, quantity 1."),
        ("Shop or online seller", "One line per product with the quantity sold, then add shipping."),
        ("Agency", "The monthly retainer as one line, with extra work on lines below."),
        ("Contractor or trade", "Labour and materials on separate lines, so the client sees both."),
        ("Selling abroad", "Pick the client's currency and region style; dates, numbers and paper size follow.")]),
    [("Is this invoice template really free?", "Yes. Fill it in, download the PDF and print or email it as often as you like. No sign-up, no trial and no watermark."),
     ("Can I use the template in Word or Excel?", "There is no file to download and edit. You fill in the template online and get a PDF, which is what clients expect and cannot be changed by mistake."),
     ("Which invoice template designs are there?", "Three designs, Classic, Modern and Minimal, each in six colours. Your logo goes at the top."),
     ("Does the template work for my country?", "Yes. It has 150+ currencies, your own tax label (VAT, GST, sales tax), A4 or US Letter paper and local date formats. See the country templates for the UK, EU, Canada, Australia, UAE and India."),
     ("Can I save my invoices?", "With a free account every invoice is saved to your dashboard, with your client list and paid and unpaid totals.")])

tool_page("/freelance-invoice/", "Invoice",
    "Freelance Invoice Generator: Free Template for Freelancers (PDF)",
    "Free freelance invoice generator for hourly or project work. Bill clients abroad in their currency, add your payment details and download a PDF or email it.",
    "Freelance Invoice Generator",
    "Bill hourly or by the project, in your client's currency. Add your payment details once, then download a clean PDF or send it with Gmail, Outlook or WhatsApp.",
    ("How freelancers usually invoice", "Agree how you will bill before you start, and keep it the same on every invoice.", [
        ("Hourly", "Hours as the quantity and your hourly rate. Write the period, like Website updates, 1 to 15 March."),
        ("Per project", "One line per milestone or deliverable with quantity 1."),
        ("Deposit first", "For big projects, invoice 25 to 50% up front, then show it in Amount paid on the final invoice."),
        ("Clients abroad", "Invoice in their currency (USD, GBP, EUR) and add Wise, Payoneer or PayPal details in Notes."),
        ("Tax", "Leave tax at 0% unless you are registered for VAT, GST or sales tax."),
        ("Track payments", "With a free account you see what is paid, owed and overdue in one place.")]),
    [("How do I make a freelance invoice?", "Add your name and your client's, an invoice number and due date, then list your hours or project stages with your rate. Put your payment details in Notes and download the PDF."),
     ("What should a freelancer put on an invoice?", "Your name and contact details, the client's details, a unique invoice number, the date and due date, a description of the work, the amount, and how to pay."),
     ("Do freelancers need to charge tax?", "Only if you are registered for VAT, GST or sales tax. Many freelancers are not, so they leave tax at 0%."),
     ("Can I invoice a client in another country?", "Yes. Choose their currency from 150+ options and write your international payment details, such as Wise, Payoneer or PayPal."),
     ("Is it free?", "Yes. Free with no watermark and no limit on invoices.")],
    unit="hours")

def faq_ld(pairs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}

def faq_html(pairs):
    return "  <h2>Questions</h2>\n" + "\n".join(f'  <h3>{q}</h3>\n  <p>{a}</p>' for q, a in pairs) + "\n"

IVR_FAQ = [
    ("Is a paid invoice the same as a receipt?", "Often it can serve as one. If you mark an invoice as paid and it shows the amount and date received, many clients accept it as proof of payment. Some businesses still prefer a separate receipt."),
    ("Do I need to send both?", "Send an invoice to ask for payment. Send a receipt when the client asks for proof, or when they paid on the spot without an invoice."),
    ("Can I make a receipt for free?", "Yes. Use the free receipt generator, mark it as paid and download the PDF."),
]
article("/invoice-vs-receipt/", "Invoice vs Receipt: The Difference and When to Send Each",
        "An invoice asks for payment; a receipt confirms it. Learn the difference, what each must include, and when to send an invoice, a receipt or both.",
        "Invoice vs receipt: what's the difference?", "Invoice vs receipt", '''  <p>An <strong>invoice</strong> asks your client to pay. A <strong>receipt</strong> confirms that they already did. They look alike, but they happen at different moments and do different jobs.</p>
  <table>
    <thead><tr><th></th><th>Invoice</th><th>Receipt</th></tr></thead>
    <tbody>
      <tr><td>When</td><td>Before payment</td><td>After payment</td></tr>
      <tr><td>Purpose</td><td>Requests payment</td><td>Proves payment</td></tr>
      <tr><td>Key dates</td><td>Issue date and due date</td><td>Date the money was received</td></tr>
      <tr><td>Shows</td><td>Balance due and how to pay</td><td>Amount paid and payment method</td></tr>
      <tr><td>Number</td><td>Invoice number, like INV-0042</td><td>Receipt number, often linked to the invoice</td></tr>
    </tbody>
  </table>
  <h2>When to send an invoice</h2>
  <p>Send an invoice when you have delivered work or goods and expect to be paid later. It gives your client a due date and the details they need to pay, and gives you a record for your accounts.</p>
  <h2>When to send a receipt</h2>
  <p>Send a receipt when a client pays you, especially if they paid in cash, on the spot, or asked for proof for their own records or expenses.</p>
  <h2>Turning an invoice into a receipt</h2>
  <p>On invoice-gen.net you can open a paid invoice, set the status to <strong>Paid</strong> and enter the amount paid. The PDF gets a Paid stamp and a zero balance. Or use the <a href="/receipt-generator/">receipt generator</a> to make a separate receipt.</p>
''' + faq_html(IVR_FAQ) + CTA, ld=[faq_ld(IVR_FAQ)])

PT_FAQ = [
    ("What does Net 30 mean?", "Net 30 means the full amount is due 30 days after the invoice date. Net 7 and Net 14 work the same way with 7 or 14 days."),
    ("What payment terms should I use?", "For individuals and small clients, 7 or 14 days works well. Larger companies often pay on Net 30. For a new client or a big job, ask for a deposit upfront."),
    ("Can I charge a late fee?", "In many countries you can, if it was agreed in advance. State it in your terms, for example: a late fee of 2% per month applies after the due date. Check the rules where you work."),
]
article("/payment-terms/", "Net Payment Terms Explained: Net 30, Net 60, Net 10th, EOM",
        "What net payment terms mean on an invoice: Net 0, Net 10, Net 10th, Net 30, Net 60, net monthly, EOM and 2/10 Net 30, with due date examples and wording to copy.",
        "Net payment terms explained", "Payment terms", '''  <p>Payment terms tell your client <strong>when</strong> and <strong>how</strong> to pay. "Net" terms are the most common: <strong>Net 30</strong> means the full amount is due 30 days after the invoice date. Clear terms are one of the simplest ways to get paid on time.</p>
  <h2>What does "net" mean on an invoice?</h2>
  <p>"Net" means the full amount of the invoice, with no early-payment discount taken off. The number after it is how many calendar days the client has to pay, counted from the invoice date. So an invoice dated 1 March on <strong>Net 30</strong> is due on 31 March. Use the <a href="/due-date-calculator/">due date calculator</a> to get the exact date for any terms.</p>
  <h2>Net payment terms at a glance</h2>
  <table>
    <thead><tr><th>Term</th><th>What it means</th><th>Invoice dated 1 March is due</th></tr></thead>
    <tbody>
      <tr><td>Due on receipt / Net 0</td><td>Pay as soon as the invoice arrives.</td><td>1 March</td></tr>
      <tr><td>Net 7</td><td>Pay within 7 days of the invoice date.</td><td>8 March</td></tr>
      <tr><td>Net 10</td><td>Pay within 10 days.</td><td>11 March</td></tr>
      <tr><td>Net 10th</td><td>Pay by the 10th of the month after the invoice. Not the same as Net 10.</td><td>10 April</td></tr>
      <tr><td>Net 15</td><td>Pay within 15 days. Popular with freelancers.</td><td>16 March</td></tr>
      <tr><td>Net 30</td><td>Pay within 30 days. The most common term for businesses.</td><td>31 March</td></tr>
      <tr><td>Net 45</td><td>Pay within 45 days.</td><td>15 April</td></tr>
      <tr><td>Net 60</td><td>Pay within 60 days. Common with large companies and retailers.</td><td>30 April</td></tr>
      <tr><td>Net 90</td><td>Pay within 90 days. Usually only for big corporate buyers.</td><td>30 May</td></tr>
      <tr><td>Net monthly / EOM</td><td>Pay by the end of the month the invoice was issued.</td><td>31 March</td></tr>
      <tr><td>30 days EOM</td><td>Pay 30 days after the end of the invoice month.</td><td>30 April</td></tr>
      <tr><td>2/10 Net 30</td><td>Take 2% off if you pay within 10 days; otherwise pay the full amount within 30 days.</td><td>11 March with discount, 31 March in full</td></tr>
      <tr><td>50% upfront</td><td>Half before the work starts, the rest on delivery.</td><td>Deposit before work starts</td></tr>
    </tbody>
  </table>
  <h2>Net 30 vs Net 60</h2>
  <p>Net 60 gives the client twice as long, which ties up your money for two months. Agree to it only with clients who pay reliably, and consider a small discount for paying early (for example 2/10 Net 60). For new clients, Net 15 or Net 30 is safer.</p>
''' + '''  <h2>Which terms to choose</h2>
  <ul>
    <li><strong>New client or large job:</strong> ask for a deposit, then Net 7 on the final invoice.</li>
    <li><strong>Regular small clients:</strong> Net 7 or Net 14.</li>
    <li><strong>Large companies:</strong> Net 30 is normal. Ask early if they need a purchase order number.</li>
  </ul>
  <h2>Wording you can copy</h2>
  <ul>
    <li>Payment is due within 14 days of the invoice date.</li>
    <li>Please pay by bank transfer and use the invoice number as the reference.</li>
    <li>A deposit of 50% is due before work begins. The balance is due on completion.</li>
  </ul>
  <p>On invoice-gen.net, choose <strong>Payment due</strong> in the options to set the due date, and edit the <strong>Terms</strong> box at the bottom of the invoice.</p>
''' + faq_html(PT_FAQ) + CTA, ld=[faq_ld(PT_FAQ)])

PR_FAQ = [
    ("When should I send a payment reminder?", "A friendly reminder a few days before the due date works well. Send a second one on the day after the due date, and a firmer one a week later."),
    ("Should I attach the invoice again?", "Yes. Attach the PDF every time so your client doesn't have to search for it."),
    ("What if the client still doesn't pay?", "Call them, check the invoice reached the right person, and offer a payment plan if needed. If it is still unpaid, look at your local small claims process."),
]
article("/payment-reminder/", "Payment Reminder Email Templates for Unpaid Invoices | invoice-gen.net",
        "Polite and firm payment reminder emails you can copy for unpaid and overdue invoices, with tips on when to send each one.",
        "Payment reminder emails for unpaid invoices", "Payment reminder", '''  <p>Most late payments are simply forgotten. A short, polite reminder usually fixes it. Here are three emails you can copy and adjust.</p>
  <h2>1. Friendly reminder, before the due date</h2>
  <blockquote><p>Subject: Invoice INV-0042 due on 14 March</p><p>Hi Sam,<br>A quick reminder that invoice INV-0042 for $1,250.00 is due on 14 March. I've attached it again for convenience. Payment details are at the bottom of the invoice.<br>Thanks,<br>Alex</p></blockquote>
  <h2>2. Gentle follow-up, just after the due date</h2>
  <blockquote><p>Subject: Invoice INV-0042 is now due</p><p>Hi Sam,<br>Invoice INV-0042 for $1,250.00 was due yesterday. Could you let me know when payment is planned? If it's already on its way, thank you and please ignore this message.<br>Best,<br>Alex</p></blockquote>
  <h2>3. Firm reminder, a week or more overdue</h2>
  <blockquote><p>Subject: Overdue: invoice INV-0042</p><p>Hi Sam,<br>Invoice INV-0042 for $1,250.00 is now 8 days overdue. Please arrange payment by Friday, 22 March. If there's a problem with the invoice, reply and I'll sort it out straight away.<br>Regards,<br>Alex</p></blockquote>
  <h2>Tips that help</h2>
  <ul>
    <li>Keep it short and friendly. Assume it was an oversight.</li>
    <li>Always include the invoice number, amount and due date.</li>
    <li>Attach the invoice PDF again.</li>
    <li>With a free account, your dashboard shows which invoices are overdue, so you know which ones to chase.</li>
  </ul>
''' + faq_html(PR_FAQ) + CTA, ld=[faq_ld(PR_FAQ)])

for _g in seo_pages.GUIDE_PAGES:
    article(_g[0], _g[3], _g[4], _g[5], _g[1], _g[6] + "\n" + GX.extra_for(_g[0])[0] + "\n" + CTA, GX.extra_for(_g[0])[1])

article("/guides/", "Invoicing Guides: Templates, Payment Terms and Reminders | invoice-gen.net",
        "Free guides for freelancers and small businesses: how to make an invoice, payment terms, reminders, receipts, and invoice templates for your type of work.",
        "Invoicing guides", "Guides", '''  <p>Short, practical guides to invoicing and getting paid. Each one links to a free generator so you can put it into practice straight away.</p>
  <h2>Getting paid</h2>
  <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in GUIDES) + '''</ul>
  <h2>From the blog</h2>
  <ul>''' + "".join(f'<li><a href="/blog/{b["slug"]}/">{b["h1"]}</a></li>' for b in BLOG.POSTS) + '''</ul>
  <h2>Invoice templates by business</h2>
  <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in INDUSTRY) + '''<li><a href="/timesheet-invoice/">Timesheet invoice for restaurant and hourly staff</a></li></ul>
  <h2>Invoice templates by country</h2>
  <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n, d in COUNTRY) + '''</ul>
  <h2>Other documents</h2>
  <ul>''' + "".join(f'<li><a href="{u}">{n}</a></li>' for u, n, d in TOOLS if u != "/") + '''</ul>
''' + CTA)

article("/about/", "About invoice-gen.net: Free Invoices for Small Businesses", "invoice-gen.net is a free invoice generator for freelancers and small businesses.",
        "About invoice-gen.net", "About", '''  <p class="lead">invoice-gen.net is a free online invoice generator for freelancers, small shops and growing businesses that need a professional invoice without buying accounting software.</p>
  <div class="facts">
    <div><b>Free to use</b><span>Make, download and print invoices with no account and no watermark.</span></div>
    <div><b>Built for speed</b><span>Type straight onto the invoice. Totals, tax and the balance due work themselves out.</span></div>
    <div><b>Your data stays yours</b><span>Without an account, invoices never leave your browser. With one, only you can see them.</span></div>
  </div>
  <h2>Free account</h2>
  <p>A free account adds saved invoices, a client list, and paid and overdue tracking. Sending works without an account: Gmail, Outlook, Yahoo Mail, WhatsApp or your own email app opens with the message written.</p>
  <h2>Get in touch</h2>
  <p>Questions or ideas for the next feature? <a href="/contact/">Contact us</a>.</p>
''' + CTA)

article("/contact/", "Contact invoice-gen.net: Support for the Free Invoice Generator", "Contact the invoice-gen.net team for help, feedback or account questions. We reply by email, usually within one working day.",
        "Contact", "Contact", '''  <p class="lead">Help, feedback or business enquiries: we read every message.</p>
  <div class="contact-card">
    <div><span class="cc-label">Email</span><a class="cc-mail" href="mailto:support@invoice-gen.net">support@invoice-gen.net</a><span class="cc-note">We usually reply within two working days.</span></div>
    <a class="btn btn-dark" href="mailto:support@invoice-gen.net">Send an email</a>
  </div>
  <h2>Delete your account</h2>
  <p>To delete your account and all your saved invoices, email us from the address you signed up with. We will confirm once everything is removed.</p>
  <h2>Before you write</h2>
  <p>Most questions are answered in the <a href="/#faq">FAQ</a> and the <a href="/how-to-make-an-invoice/">invoice guide</a>.</p>''')

article("/privacy/", "Privacy Policy | invoice-gen.net", "How invoice-gen.net collects, uses and protects your information, including invoices, client details and account data.",
        "Privacy policy", "Privacy policy", '''  <p><em>Last updated: 23 December 2026</em></p>
  <h2>Without an account</h2>
  <p>Invoices you make without an account stay in your browser tab and are cleared when you close it. They are not sent to our servers. PDFs are created in your browser.</p>
  <h2>With an account</h2>
  <p>We store your email address, your invoices, clients and business details so you can use them again. Data is stored with Supabase and protected so that only your account can read it. Passwords are stored encrypted (hashed); we cannot see them. We do not sell your data.</p>
  <h2>Sending invoices</h2>
  <p>Send by email opens your own mail service or app (Gmail, Outlook, Yahoo Mail, WhatsApp, or the email app on your device) with the message filled in. The PDF is saved to your device for you to attach. The message and the PDF go from your browser to the service you chose; they are not sent to our servers. On phones, Share PDF hands the file to the app you pick in the same way.</p>
  <p>Sending from invoice-gen.net itself is not switched on at the moment. If we switch it on, we will pass the recipient's address, your message and the PDF to our email provider (Resend) to deliver it, and keep a record of the send (time and recipient) to prevent abuse.</p>
  <h2>Cookies and analytics</h2>
  <p>We use browser storage to keep you logged in, to keep your draft while the tab is open, and to remember small choices on this device: your invoice numbering, the business details you ask us to reuse, and the service you last sent with.</p>
  <p>We use Google Analytics (through Google Tag Manager) to count visits and see which pages are useful. It sets cookies and sends Google your approximate location, device and the pages you open. It never sees what you type into an invoice. Visitors in the EEA, the UK and Switzerland are asked first, and analytics stays off unless they accept. We do not run ads, and advertising cookies are off for everyone.</p>
  <p><a href="#" data-cookie-settings>Change your cookie choice</a>. You can also block analytics with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out add-on</a>.</p>
  <h2>Your choices</h2>
  <p>You can edit or delete any invoice or client in your dashboard. To delete your account entirely, email <a href="mailto:support@invoice-gen.net">support@invoice-gen.net</a>.</p>
  <p class="hint">This policy is a starting point. Have it reviewed for the laws that apply to your business.</p>''')

article("/terms/", "Terms of Use | invoice-gen.net", "The terms for using invoice-gen.net, the free online invoice generator, including accounts, acceptable use and liability.",
        "Terms of use", "Terms of use", '''  <p><em>Last updated: 2 December 2026</em></p>
  <p>By using invoice-gen.net you agree to these terms.</p>
  <h2>Using the service</h2>
  <ul>
    <li>invoice-gen.net is provided free of charge, as is, without warranty.</li>
    <li>You are responsible for the accuracy of your invoices, including tax amounts and legal requirements in your country.</li>
    <li>Do not use invoice-gen.net to send spam, fake invoices or fraudulent payment requests. We may suspend accounts that do.</li>
    <li>Email sending has a daily limit per account to protect deliverability.</li>
  </ul>
  <h2>Your content</h2>
  <p>You own your invoices and data. You give us permission to store and process them only to provide the service.</p>
  <h2>Changes</h2>
  <p>We may update these terms and the service. Significant changes will be announced on this page.</p>
  <p class="hint">These terms are a starting point. Have them reviewed for the laws that apply to your business.</p>''')

# ---------------------------------------------------------------- 404

# ---------------------------------------------------------------- all tools page
INDUSTRY_DESC = dict({x[0]: x[2] for x in seo_pages.TRADE_PAGES}, **{
    "/contractor-invoice/": "Labour and materials on separate lines, deposit taken off.",
    "/cleaning-invoice/": "Each visit with start and end time, hours worked out for you.",
    "/consulting-invoice/": "Hourly, day rate or monthly retainer billing.",
    "/photography-invoice/": "Session, editing, prints and travel, with a booking deposit.",
    "/self-employed-invoice/": "A simple invoice under your own name.",
    "/freelance-invoice/": "Hourly or project work, clients at home or abroad.",
})
GUIDE_DESC = {
    "/how-to-make-an-invoice/": "What to include, step by step, with a checklist.",
    "/invoice-template/": "Fill in the free template online and download a PDF.",
    "/invoice-vs-receipt/": "What each one is for, and when to send it.",
    "/payment-terms/": "Net 30, due on receipt and deposits, with wording to copy.",
    "/payment-reminder/": "Three polite to firm emails for unpaid invoices.",
}
GUIDE_DESC.update({x[0]: x[2] for x in seo_pages.GUIDE_PAGES})
ARROW_SVG = _svg('<path d="M5 12h14m-5-5 5 5-5 5"/>')
def _card(u, n, d, icon=""):
    ico = f'<span class="tc-ico">{_svg(icon)}</span>' if icon else ""
    return f'<li><a class="tc" href="{u}">{ico}<span class="tc-t"><b>{n}</b><small>{d}</small></span><span class="tc-go" aria-hidden="true">{ARROW_SVG}</span></a></li>'

TOOLS_MAIN = f"""<section class="page-head tools-head">
  <div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / Tools</p>
    <h1>Free invoicing tools</h1>
    <p class="lede">Every tool opens the same simple editor, set up for that job. No sign-up, no watermark.</p>
  </div>
</section>
<section class="band tools-band" aria-labelledby="t-docs">
  <div class="wrap">
    <h2 id="t-docs">Documents</h2>
    <ul class="tool-grid">{"".join(_card(u, n, d, TOOL_ICONS.get(u, "")) for u, n, d in TOOLS)}</ul>
  </div>
</section>
<section class="band band-line tools-band" aria-labelledby="t-biz">
  <div class="wrap">
    <h2 id="t-biz">Invoice templates by business</h2>
    <ul class="tool-grid tool-grid-sm">{"".join(_card(u, n, INDUSTRY_DESC.get(u, "")) for u, n in INDUSTRY)}</ul>
  </div>
</section>
<section class="band band-line tools-band" aria-labelledby="t-country">
  <div class="wrap">
    <h2 id="t-country">Invoice templates by country</h2>
    <ul class="tool-grid tool-grid-sm">{"".join(_card(u, n, d) for u, n, d in COUNTRY)}</ul>
  </div>
</section>
<section class="band band-line tools-band" aria-labelledby="t-fx">
  <div class="wrap">
    <h2 id="t-fx">Calculators and currency</h2>
    <ul class="tool-grid tool-grid-sm">{_card("/currency-converter/", "Currency converter", "Today's rates for 150+ currencies.", '<circle cx="12" cy="12" r="9"/><path d="M8 10h7l-2-2M16 14H9l2 2"/>')}{_card("/eur-to-usd/", "EUR to USD", "Euro to US dollar today.")}{_card("/usd-to-gbp/", "USD to GBP", "US dollar to British pound today.")}{"".join(_card(x["path"], x["name"], x["card"], CALC_ICON) for x in CALC.CALCS)}</ul>
  </div>
</section>
<section class="band band-line tools-band" aria-labelledby="t-guides">
  <div class="wrap">
    <h2 id="t-guides">Guides</h2>
    <ul class="tool-grid tool-grid-sm">{"".join(_card(u, n, GUIDE_DESC.get(u, "")) for u, n in GUIDES)}</ul>
  </div>
</section>"""
page("/invoice-tools/", "Free Invoicing Tools: Invoice, Quote, Receipt and More",
     "All free invoicing tools in one place: invoice, quote, receipt, proforma, estimate and timesheet generators, templates by business and practical guides.",
     TOOLS_MAIN, "", [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Tools", "item": SITE + "/invoice-tools/"}]}])

# ---------------------------------------------------------------- currency converter (tools/fx_pages.py, assets/js/fx.js)
import fx_pages as FX
FX_JS = f'<script src="/assets/js/fx.js?v={V}" defer></script>\n'
def fx_page(path, title, desc, h1, lead, a, b, crumb, faq, extra_html=""):
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]}
    ld_app = {"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "url": SITE + path, "applicationCategory": "FinanceApplication",
              "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": desc}
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Currency converter", "item": SITE + "/currency-converter/"}]
    if path != "/currency-converter/":
        crumbs.append({"@type": "ListItem", "position": 3, "name": crumb, "item": SITE + path})
    main = f'''<section class="page-head fx-head">
  <div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / {'<a href="/currency-converter/">Currency converter</a> / ' + crumb if path != "/currency-converter/" else "Currency converter"}</p>
    <h1>{h1}</h1>
    <p class="lede">{lead}</p>
    {FX.converter(a, b)}
  </div>
</section>
<section class="band band-line">
  <div class="wrap">
    {FX.tables()}
    <h2 class="fx-h2">Popular conversions</h2>
    {FX.chips((a, b) if path != "/currency-converter/" else None)}
  </div>
</section>
<article class="article">
{extra_html}
{FX.INVOICE_TIPS}
<h2>Questions</h2>
{FX.faq_html(faq)}
{share_bar(path, h1)}
</article>'''
    page(path, title, desc, main, FX_JS, [ld_app, ld_faq, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}])

fx_page("/currency-converter/", "Currency Converter: Live Exchange Rates for 160+ Currencies | invoice-gen.net",
    "Free currency converter with today's exchange rates for 150+ currencies: dollar, euro, pound, rupee, taka, dirham and more. Convert amounts and make an invoice in any currency.",
    "Currency converter", "Convert between 150+ currencies with today's exchange rates. Then make an invoice in your client's currency in one click.",
    "USD", "EUR", "Currency converter",
    [("Which currencies can I convert?", "More than 160, including the US dollar, euro, British pound, Indian rupee, Bangladeshi taka, UAE dirham, Saudi riyal, Canadian and Australian dollars, yen and yuan."),
     ("Where do the rates come from?", "From ExchangeRate-API, which collects rates from central banks and market sources and updates them every day. If it can't be reached, the page uses European Central Bank rates through Frankfurter."),
     ("Is this the rate my bank will give me?", "Not exactly. These are mid-market rates. Banks and payment apps add a margin or fee, so the amount you receive is usually a little lower."),
     ("Is it free?", "Yes. The converter and the invoice generator are free, with no sign-up.")])
for _a, _b in FX.PAIRS:
    _na, _nb = FX.NAMES[_a], FX.NAMES[_b]
    _t = {"AED": "UAE Dirham (Dubai)", "SAR": "Saudi Riyal"}
    fx_page(FX.pair_path(_a, _b), f"{_a} to {_b}: Convert {_t.get(_a, _na)} to {_t.get(_b, _nb)}s Today" if _b in ("USD",) else f"{_a} to {_b}: Convert {_t.get(_a, _na)} to {_t.get(_b, _nb)} Today | invoice-gen.net",
        f"Convert {_na} to {_nb} ({_a} to {_b}) with today's exchange rate. Quick conversion table, the reverse rate, and a free invoice generator in {_b}.",
        f"{_a} to {_b}: {_na} to {_nb}", f"Today's {_na} to {_nb} exchange rate, with a quick table for common amounts and the reverse rate from {_b} to {_a}.",
        _a, _b, f"{_a} to {_b}", FX.faq_pairs(_a, _b),
        f'<p>Billing a client who pays in {_b}? Check the rate here, then <a href="/?new=1&amp;currency={_b}#create">make an invoice in {_b}</a>. Going the other way? See <a href="{FX.pair_path(_b, _a)}">{_b} to {_a}</a>.</p>' + FX.about(_a, _b))

# ---------------------------------------------------------------- calculators (tools/calc_pages.py, assets/js/calc.js)
def calc_page(c):
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in c["faq"]]}
    ld_app = {"@context": "https://schema.org", "@type": "WebApplication", "name": c["name"], "url": SITE + c["path"], "applicationCategory": "FinanceApplication",
              "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": c["desc"]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Tools", "item": SITE + "/invoice-tools/"},
        {"@type": "ListItem", "position": 3, "name": c["name"], "item": SITE + c["path"]}]}
    others = "".join(f'<li><a href="{x["path"]}"><b>{x["name"]}</b></a></li>' for x in CALC.CALCS if x["path"] != c["path"])
    main = f'''<section class="page-head fx-head">
  <div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / <a href="/invoice-tools/">Tools</a> / {c["name"]}</p>
    <h1>{c["h1"]}</h1>
    <p class="lede">{c["lead"]}</p>
    <div class="calc-card" data-calc="{c["key"]}">
      <div class="calc-form">{c["form"]}</div>
      <div class="calc-out" aria-live="polite">{c["results"]}
        <a class="btn btn-primary btn-block" href="{c["cta_href"]}">{c["cta"]}</a>
      </div>
    </div>
  </div>
</section>
<article class="article">
{c["body"]}
<h2>Questions</h2>
{FX.faq_html(c["faq"])}
<h2>More free calculators</h2>
<ul class="chips-links">{others}<li><a href="/currency-converter/"><b>Currency converter</b></a></li></ul>
{'<p>Have a website? <a href="/calculator-widgets/">Add this calculator to your own page</a>, free.</p>' if c["key"] in ("vat", "gst", "stax", "late", "due", "rate", "margin") else ""}
{share_bar(c["path"], c["h1"])}
</article>'''
    page(c["path"], c["title"], c["desc"], main, f'<script src="/assets/js/calc.js?v={V}" defer></script>\n', [ld_app, ld_faq, crumb])
for _c in CALC.CALCS:
    calc_page(_c)

# ---------------------------------------------------------------- calculators other sites can place on their own pages
EMBED = [("vat", 670), ("gst", 720), ("stax", 710), ("late", 1000), ("due", 555), ("rate", 980), ("margin", 715)]
_CB = {c["key"]: c for c in CALC.CALCS}
for _k, _hgt in EMBED:
    _c = _CB[_k]
    _d = os.path.join(ROOT, "embed", _k); os.makedirs(_d, exist_ok=True)
    with open(os.path.join(_d, "index.html"), "w", encoding="utf-8") as f:
        f.write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_c["name"]}</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{SITE}{_c["path"]}">
<link rel="stylesheet" href="/assets/css/style.min.css?v={V}">
</head>
<body class="embed">
<main>
  <div class="calc-card" data-calc="{_k}">
    <div class="calc-form">{_c["form"]}</div>
    <div class="calc-out" aria-live="polite">{_c["results"]}</div>
  </div>
  <p class="embed-by"><a href="{SITE}{_c["path"]}" target="_blank" rel="noopener">{_c["name"]}</a> by <a href="{SITE}/" target="_blank" rel="noopener">invoice-gen.net</a></p>
</main>
<script src="/assets/js/calc.js?v={V}" defer></script>
</body>
</html>
''')
with open(os.path.join(ROOT, "embed", ".htaccess"), "w", encoding="utf-8") as f:
    f.write("# these small pages are made to be shown inside other sites\n<IfModule mod_headers.c>\n  Header always unset X-Frame-Options\n  Header unset X-Frame-Options\n</IfModule>\n")

def _snip(k, hgt):
    c = _CB[k]
    return (f'<iframe src="{SITE}/embed/{k}/" title="{c["name"]}" width="100%" height="{hgt}" style="border:0;max-width:760px" loading="lazy"></iframe>\n'
            f'<p>{c["name"]} by <a href="{SITE}{c["path"]}">invoice-gen.net</a></p>')
_opts = "".join(f'<option value="{k}" data-h="{hgt}" data-p="{_CB[k]["path"]}">{_CB[k]["name"]}</option>' for k, hgt in EMBED)
_wfaq = [("Does it cost anything?", "No. The widgets are free for any site, personal or business, with no account, no key and no limit on visitors."),
         ("Will it slow my page down?", "Very little. The widget loads only when a reader scrolls near it, and it has no ads and no tracking."),
         ("Do I need to know how to code?", "No. Copy the code and paste it where you want the calculator: a Custom HTML block in WordPress, an Embed block in Squarespace or Webflow, or an HTML box in Wix or Blogger."),
         ("Do the tax rates stay up to date?", "Yes. The calculator is loaded from invoice-gen.net, so when we change a rate, your page shows the new one without any work."),
         ("Do I have to keep the credit line?", "No. The last line of the code says where the calculator comes from. We are glad if you keep it, and the calculator works without it."),
         ("Can I change the size?", "Yes. Change the height number in the code. The width follows your page, down to phone size.")]
page("/calculator-widgets/", "Free Calculator Widgets for Your Website | invoice-gen.net",
     "Add a free VAT, GST, sales tax, late fee, due date, hourly rate or profit margin calculator to your website. Copy one line of code. No sign-up, no ads.",
     f'''<section class="page-head fx-head"><div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / <a href="/invoice-tools/">Tools</a> / Calculator widgets</p>
    <h1>Free calculator widgets for your website</h1>
    <p class="lede">Put a working tax or invoice calculator on your blog, help page or accounting site. Pick one, copy the code, paste it in. Free, with no sign-up and no ads.</p>
    <div class="wg">
      <label class="cf"><span class="cf-l">Calculator</span><select class="in" id="wgPick">{_opts}</select></label>
      <label class="cf"><span class="cf-l">Code for your page</span><textarea class="in" id="wgCode" rows="6" readonly spellcheck="false">{html.escape(_snip("vat", 670))}</textarea></label>
      <button type="button" class="btn btn-primary btn-lg" id="wgCopy">Copy the code</button>
    </div>
  </div></section>
<article class="article">
<h2>How it will look</h2>
<div class="wg-frame"><iframe id="wgView" src="/embed/vat/" title="VAT calculator" width="100%" height="670" loading="lazy"></iframe></div>
<h2>How to add it</h2>
<ol><li>Choose a calculator above.</li><li>Press <b>Copy the code</b>.</li><li>Paste it into your page. In WordPress use a <b>Custom HTML</b> block; in Squarespace or Webflow use an <b>Embed</b> block; in Wix choose <b>Embed HTML</b>.</li></ol>
<h2>Who they are for</h2>
<p>Bookkeepers and accountants who answer the same VAT question every week, blogs that explain tax or freelancing, and shops that want buyers to see the price with tax. The reader gets the answer on your page instead of leaving it.</p>
<h2>Questions</h2>
{FX.faq_html(_wfaq)}
<h2>The calculators</h2>
<ul class="chips-links">{"".join(f'<li><a href="{_CB[k]["path"]}"><b>{_CB[k]["name"]}</b></a></li>' for k, _ in EMBED)}</ul>
</article>''',
     '''<script>(function(){var p=document.getElementById("wgPick"),c=document.getElementById("wgCode"),v=document.getElementById("wgView"),b=document.getElementById("wgCopy");
function draw(){var o=p.options[p.selectedIndex],k=o.value,h=o.dataset.h,n=o.textContent,s="https://invoice-gen.net";c.value=\'<iframe src="\'+s+"/embed/"+k+\'/" title="\'+n+\'" width="100%" height="\'+h+\'" style="border:0;max-width:760px" loading="lazy"></iframe>\\n<p>\'+n+\' by <a href="\'+s+o.dataset.p+\'">invoice-gen.net</a></p>\';v.src="/embed/"+k+"/";v.title=n;v.height=h;b.textContent="Copy the code"}
p.addEventListener("change",draw);b.addEventListener("click",function(){c.select();(navigator.clipboard?navigator.clipboard.writeText(c.value):Promise.reject()).catch(function(){document.execCommand("copy")}).then(function(){b.textContent="Copied"})})})()</script>
''',
     [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in _wfaq]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Tools", "item": SITE + "/invoice-tools/"}, {"@type": "ListItem", "position": 3, "name": "Calculator widgets", "item": SITE + "/calculator-widgets/"}]}])

# ---------------------------------------------------------------- blog (tools/blog_pages.py), at the old site's addresses
import datetime as _dt
import html as _html
def _pretty(d):
    return _dt.date.fromisoformat(d).strftime("%-d %B %Y")
def blog_post(b):
    path = "/blog/" + b["slug"] + "/"
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in b["faq"]]}
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": b["h1"], "description": b["desc"],
           "mainEntityOfPage": SITE + path, "datePublished": b["date"], "dateModified": PD.MOD_ISO, "image": og_image(path),
           "author": {"@type": "Organization", "name": "invoice-gen.net", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "invoice-gen.net", "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png"}}}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
        {"@type": "ListItem", "position": 3, "name": b["h1"], "item": SITE + path}]}
    rel = "".join(f'<li><a href="{u}"><b>{t}</b></a></li>' for u, t in b["related"])
    body, toc = _toc(b["body"] + '\n<h2>Questions</h2>')
    body = body[:body.rindex("<h2")]
    q_id = "questions"
    mins = max(2, round(len(re.sub(r"<[^>]+>", " ", b["body"]).split()) / 220))
    side = f'''<aside class="art-side">{toc}
  <div class="side-cta"><p class="side-cta-h">Make an invoice now</p><p>Free, no sign-up, no watermark.</p><a class="btn btn-primary" href="/#create">Open the generator</a></div>
  {_more(path)}
</aside>''' if toc else ""
    main = f'''<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / {b["h1"]}</p>
    <h1>{b["h1"]}</h1>
    <p class="lede">{html.escape(b["desc"])}</p>
    <p class="art-meta"><span>By the invoice-gen.net team</span><span>Updated <time datetime="{PD.MOD_ISO}">{PD.MOD_LONG}</time></span><span>{mins} min read</span></p>
  </div>
</section>
<div class="art-wrap{' has-side' if side else ''}">
<article class="article">
{_toc_inline(toc)}
{body}
<h2 id="{q_id}">Questions</h2>
{FX.faq_html(b["faq"])}
<h2>Related</h2>
<ul class="chips-links">{rel}<li><a href="/blog/"><b>All articles</b></a></li></ul>
{share_bar(path, b["h1"])}
</article>
{side}
</div>'''
    page(path, b["title"], b["desc"], main, "", [art, faq_ld, crumb])
for _b in BLOG.POSTS:
    blog_post(_b)
_cards = "".join(f'<li class="blog-card"><a href="/blog/{b["slug"]}/"><h2>{b["h1"]}</h2><p>{b["desc"]}</p></a></li>' for b in BLOG.POSTS)
page("/blog/", "Invoicing Blog: Guides for Freelancers & Small Businesses | invoice-gen.net",
     "Practical invoicing guides: mileage, credit notes, due dates, retainers, milestone payments, VAT and tax invoices, commercial invoices and getting paid faster.",
     f'''<section class="page-head"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / Blog</p><h1>Invoicing blog</h1>
<p class="lede">Short, practical guides to invoicing and getting paid, written for freelancers and small businesses.</p></div></section>
<section class="band"><div class="wrap"><ul class="blog-grid">{_cards}</ul>
<p class="blog-more">More guides: <a href="/how-to-make-an-invoice/">How to make an invoice</a> · <a href="/payment-terms/">Payment terms</a> · <a href="/payment-reminder/">Payment reminders</a> · <a href="/invoice-number/">Invoice numbers</a> · <a href="/guides/">All guides</a></p></div></section>''',
     "", [{"@context": "https://schema.org", "@type": "Blog", "name": "invoice-gen.net blog", "url": SITE + "/blog/",
           "blogPost": [{"@type": "BlogPosting", "headline": b["h1"], "url": SITE + "/blog/" + b["slug"] + "/", "datePublished": b["date"]} for b in BLOG.POSTS]}])
# .htaccess: serve the real blog posts instead of the old-URL redirects below them
import re as _re_ht
_ht = os.path.join(ROOT, ".htaccess")
_slugs = "|".join(_re_ht.escape(b["slug"]) for b in BLOG.POSTS)
_hts = open(_ht, encoding="utf-8").read()
_hts = _re_ht.sub(r"(  # BLOG-POSTS \(written by tools/build_pages.py\)\n).*?(  # /BLOG-POSTS)",
                  lambda m: m.group(1) + "  RewriteRule ^blog/(index\\.html)?$ - [L]\n  RewriteRule ^blog/(" + _slugs + ")(/|/index\\.html)?$ - [L]\n" + m.group(2), _hts, flags=_re_ht.S)
open(_ht, "w", encoding="utf-8").write(_hts)
# RSS feed for the blog
from email.utils import format_datetime as _fdt
with open(os.path.join(ROOT, "rss.xml"), "w", encoding="utf-8") as f:
    items = "".join(f"<item><title>{_html.escape(b['h1'])}</title><link>{SITE}/blog/{b['slug']}/</link><guid>{SITE}/blog/{b['slug']}/</guid><pubDate>{_fdt(_dt.datetime.fromisoformat(b['date'] + 'T09:00:00+00:00'))}</pubDate><description>{_html.escape(b['desc'])}</description></item>" for b in sorted(BLOG.POSTS, key=lambda x: x["date"], reverse=True))
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>invoice-gen.net blog</title><link>{SITE}/blog/</link><description>Invoicing guides for freelancers and small businesses</description><language>en</language>{items}</channel></rss>\n')

page("/404.html", "Page not found | invoice-gen.net", "This page doesn't exist.",
     '''<section class="article notfound"><p class="nf-code">404</p><h1>That page doesn't exist</h1><p>The link may be old or mistyped. Everything you need starts on the invoice generator.</p><p class="nf-actions"><a class="btn btn-primary" href="/">Make an invoice</a><a class="btn btn-ghost" href="/invoice-tools/">See all tools</a></p></section>
<section class="band nf-popular" aria-labelledby="nf-pop"><div class="wrap"><h2 id="nf-pop">Popular pages</h2><ul class="tool-grid tool-grid-sm">''' + "".join(_card(u, n, d, TOOL_ICONS.get(u, "")) for u, n, d in TOOLS) + _card("/invoice-template/", "Invoice templates", "Fill in online and download a PDF.") + _card("/guides/", "Guides", "Payment terms, reminders and more.") + _card("/login/", "Log in", "Your saved invoices and clients.") + '''</ul></div></section>''',
     noindex=True)

# ---------------------------------------------------------------- sitemap
import datetime
SITEMAP = [("/", "weekly", "1.0")] + [(u, "monthly", "0.9") for u, n, d in TOOLS if u != "/"] + [
    ("/invoice-tools/", "monthly", "0.8"), ("/invoice-template/", "monthly", "0.8"), ("/how-to-make-an-invoice/", "monthly", "0.8"),
    ("/freelance-invoice/", "monthly", "0.8")] + [(u, "monthly", "0.8") for u, n in INDUSTRY if u != "/freelance-invoice/"] + [
    ("/guides/", "monthly", "0.7"), ("/invoice-vs-receipt/", "monthly", "0.7"), ("/payment-terms/", "monthly", "0.7"), ("/payment-reminder/", "monthly", "0.7"), ("/about/", "yearly", "0.4"), ("/contact/", "yearly", "0.4"),
    ("/privacy/", "yearly", "0.2"), ("/terms/", "yearly", "0.2")] + [
    (x[0], "monthly", "0.8") for x in seo_pages.COUNTRY_PAGES] + [(x[0], "monthly", "0.7") for x in seo_pages.GUIDE_PAGES] + [
    ("/currency-converter/", "daily", "0.8")] + [(x["path"], "monthly", "0.8") for x in CALC.CALCS] + [("/calculator-widgets/", "monthly", "0.7"),
    ("/blog/", "weekly", "0.7")] + [("/blog/" + b["slug"] + "/", "monthly", "0.7") for b in BLOG.POSTS] + [(FX.pair_path(a, b), "daily", "0.7") for a, b in FX.PAIRS]
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    for u, c, pr in SITEMAP:
        img = og_image(u)
        im = f"<image:image><image:loc>{img}</image:loc></image:image>" if "/assets/og/" in img else ""
        f.write(f"  <url><loc>{SITE}{u}</loc><lastmod>{SEEN_DATES[u]['date']}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority>{im}</url>\n")
    f.write("</urlset>\n")
print("wrote sitemap.xml")
print("page dates", "updated" if PD.save(SEEN_DATES) else "unchanged", "|", sum(1 for v in SEEN_DATES.values() if v["date"] == PD.TODAY), "of", len(SEEN_DATES), "pages changed today")

# ---------------------------------------------------------------- llms.txt (for AI answer engines: ChatGPT, Perplexity, Gemini, Claude)
import re as _re2, html as _html
def _meta(u):
    fp = os.path.join(ROOT, "index.html") if u == "/" else os.path.join(ROOT, u.strip("/"), "index.html")
    t = open(fp, encoding="utf-8").read()
    title = _html.unescape(_re2.search(r"<title>(.*?)</title>", t).group(1))
    desc = _html.unescape(_re2.search(r'name="description" content="(.*?)"', t).group(1))
    return title, desc
_groups = [("Free generators", [u for u, n, d in TOOLS] + ["/invoice-tools/", "/invoice-template/"]),
           ("Invoices by business", [u for u, n in INDUSTRY]),
           ("Invoices by country", [x[0] for x in seo_pages.COUNTRY_PAGES]),
           ("Calculators", [x["path"] for x in CALC.CALCS] + ["/calculator-widgets/"]),
           ("Blog", ["/blog/"] + ["/blog/" + b["slug"] + "/" for b in BLOG.POSTS]),
           ("Currency converter", ["/currency-converter/"] + [FX.pair_path(a, b) for a, b in FX.PAIRS]),
           ("Guides", ["/how-to-make-an-invoice/", "/invoice-vs-receipt/", "/payment-terms/", "/payment-reminder/", "/guides/"] + [x[0] for x in seo_pages.GUIDE_PAGES]),
           ("About", ["/about/", "/contact/", "/privacy/", "/terms/"])]
with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
    f.write("# invoice-gen.net\n\n> Free online invoice generator. Make invoices, quotes, receipts, estimates and proforma invoices in the browser and download a PDF, with no sign-up and no watermark. 150+ currencies, tax and VAT, discounts, logos, and invoice styles for the US, UK, EU, Canada, Australia, Japan, Asia, the Middle East and more. Invoices can be sent with Gmail, Outlook, Yahoo Mail, WhatsApp or any email app. A free account adds saved invoices, saved clients and a payments dashboard.\n\n")
    seen = set()
    for g, urls in _groups:
        f.write(f"## {g}\n\n")
        for u in urls:
            if u in seen: continue
            seen.add(u); ti, de = _meta(u)
            f.write(f"- [{ti}]({SITE}{u}): {de}\n")
        f.write("\n")
print("wrote llms.txt")
