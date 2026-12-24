# One icon for every page that appears in a list of cards. Letters for countries and currencies, a drawing for the rest.
DOC = '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>'
ICONS = {
    "/contractor-invoice/": '<path d="M3 18h18M5 18v-3a7 7 0 0 1 14 0v3"/><path d="M10 8.5V5h4v3.5"/>',
    "/cleaning-invoice/": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16v4M17 18h4"/>',
    "/consulting-invoice/": '<path d="M4 5h16v11h-8l-4 4v-4H4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "/photography-invoice/": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.4"/>',
    "/self-employed-invoice/": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
    "/freelance-invoice/": '<path d="M5 5h14v10H5zM3 19h18"/>',
    "/web-design-invoice/": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M10 13l-2 2 2 2M14 13l2 2-2 2"/>',
    "/graphic-design-invoice/": '<path d="M12 20l8.5-8.5a2.8 2.8 0 0 0-4-4L8 16l-1 5z"/><path d="M14.5 9.5l4 4"/>',
    "/construction-invoice/": '<path d="M4 10h16v10H4zM4 15h16M9 10v5M15 15v5M8 10V6h8v4"/>',
    "/landscaping-invoice/": '<path d="M12 21v-8M12 13c0-5 3-8 8-8 0 5-3 8-8 8zM12 16c0-4-2.5-6-7-6 0 4 2.500 6 7 6z"/>',
    "/tutoring-invoice/": '<path d="M2.500 9.500 12 5l9.500 4.500L12 14z"/><path d="M6.500 11.500V16c3 2.500 8 2.500 11 0v-4.500"/>',
    "/handyman-invoice/": '<path d="M14.500 6.500a4 4 0 0 1 5-1l-2.500 2.500 1.500 1.500 2.500-2.500a4 4 0 0 1-5.500 5L8 19.500a2.100 2.100 0 0 1-3-3L12.500 9a4 4 0 0 1 2-2.500z"/>',
    "/uk-invoice-template/": "UK", "/gst-invoice/": "AU", "/canada-invoice-template/": "CA", "/eu-vat-invoice/": "EU", "/uae-vat-invoice/": "AE", "/gst-invoice-india/": "IN",
    "/eur-to-usd/": "€", "/usd-to-gbp/": "£",
    "/how-to-make-an-invoice/": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M3.500 6l1.200 1.200L7 5M3.500 12l1.200 1.200L7 11M3.500 18l1.200 1.200L7 17"/>',
    "/invoice-template/": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 10h16M10 10v10"/>',
    "/invoice-vs-receipt/": '<path d="M12 4v16M7 20h10M5 7h14"/><path d="M5 7l-2.500 6a2.700 2.700 0 0 0 5 0zM19 7l-2.500 6a2.700 2.700 0 0 0 5 0z"/>',
    "/payment-terms/": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
    "/payment-reminder/": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.500 2h-15z"/><path d="M10 21h4"/>',
    "/invoice-template-word/": DOC + '<path d="M8.500 12l1.500 5 2-4 2 4 1.500-5"/>',
    "/invoice-template-excel/": DOC + '<path d="M9.500 12l5 5.500M14.500 12l-5 5.500"/>',
    "/blank-invoice-template/": '<path d="M7 9V4h10v5M7 17H4v-8h16v8h-3"/><path d="M7 14h10v6H7z"/>',
    "/invoice-number/": '<path d="M9.500 4L7.500 20M16.500 4l-2 16M4.500 9h16M3.500 15h16"/>',
    "/how-to-write-a-quote/": '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
    "/deposit-invoice/": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.600"/>',
}
def icon(u, svg, given=""):
    """The coloured square of a card."""
    i = given or ICONS.get(u, DOC + '<path d="M9 13h6M9 17h4"/>')
    return f'<span class="tc-ico" aria-hidden="true">{svg(i) if i.startswith("<") else "<b>" + i + "</b>"}</span>'
