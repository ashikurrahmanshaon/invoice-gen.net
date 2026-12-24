"""Honest "last changed" dates.

Each page carries the day its own content last changed, not the day the site was last built.
That one date feeds <lastmod> in the sitemap, the "Updated ..." line on guides and posts,
and dateModified in their schema. Search engines only trust these dates when they match what
actually changed on the page, so a rebuild that changes nothing must not move them.

page_dates.json holds, per page address:
  sig    a fingerprint of what a visitor reads on the page
  date   the day that fingerprint first appeared (the page's "last changed" date)
  first  the day the page itself first appeared (its "published" date); never moves
The build keeps "date" while the fingerprint stays the same and sets it to today when it changes.
"""
import datetime, hashlib, html, json, os, re

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_dates.json")
# The day in UTC, so a date is never "tomorrow" for a reader or a search engine in another time zone.
TODAY = datetime.datetime.now(datetime.timezone.utc).date().isoformat()

# Placeholders the page builders write; stamp() swaps them for the page's own date.
MOD_ISO, MOD_LONG, MOD_SHORT = "%%MOD_ISO%%", "%%MOD_LONG%%", "%%MOD_SHORT%%"
PUB_ISO = "%%PUB_ISO%%"

# Parts of <main> that are built from other pages or from the date itself. They are not the page's
# own content, so they never count as a change: sidebar, contents list, date line, button under the
# heading, share buttons, and anything that is code or drawing rather than text.
_SKIP = (r"<(script|style|svg|template)\b.*?</\1>", r"<aside\b.*?</aside>", r'<nav class="toc\b.*?</nav>',
         r'<p class="art-meta">.*?</p>', r'<p class="ph-cta[^"]*">.*?</p>', r'<div class="share-bar">.*?</div>',
         # the invoice maker itself: buttons, boxes and the preview are the tool, not the page's text
         r'<div class="doc-switch".*?</section>', r'<nav class="mobile-bar".*?</nav>', r'<dialog\b.*?</dialog>', r'<span class="gen-pill".*?</span>', r'<ul class="gen-ticks".*?</ul>', r'<p class="gen-lead-m".*?</p>')


def page_text(doc):
    """What a visitor reads on the page: title, description and the main text, one item per line."""
    t = re.search(r"<title>(.*?)</title>", doc, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', doc)
    m = re.search(r"<main\b[^>]*>(.*)</main>", doc, re.S)
    body = m.group(1) if m else doc
    for pat in _SKIP:
        body = re.sub(pat, " ", body, flags=re.S)
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body))).strip()
    return "\n".join([html.unescape(t.group(1)).strip() if t else "", html.unescape(d.group(1)).strip() if d else "", text])


def page_sig(doc):
    """Fingerprint of page_text(): the same text always gives the same fingerprint."""
    return hashlib.sha1(page_text(doc).encode("utf-8")).hexdigest()[:16]


def load():
    try:
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save(dates):
    out = "{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(dates[k], sort_keys=True)}" for k in sorted(dates)) + "\n}\n"
    try:
        with open(FILE, encoding="utf-8") as f:
            if f.read() == out:
                return False
    except OSError:
        pass
    with open(FILE, "w", encoding="utf-8") as f:
        f.write(out)
    return True


def pretty(iso, month="%B"):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime(month + ' %Y')}"


def stamp(path, doc, known, seen):
    """Give the page its date: kept while the content is the same, today when it changed. Returns the finished page."""
    sig = page_sig(doc)
    old = known.get(path) or {}
    first = old.get("first") or TODAY          # a page nobody has seen before is published today
    date = old["date"] if old.get("sig") == sig and old.get("date") else TODAY
    doc = doc.replace(PUB_ISO, first)
    if MOD_ISO in doc:
        # a guide or post is never "updated" before it was published
        pub = re.search(r'"datePublished":\s*"(\d{4}-\d\d-\d\d)', doc)
        if pub and pub.group(1) > date:
            date = pub.group(1)
    seen[path] = {"sig": sig, "date": date, "first": first}
    return doc.replace(MOD_ISO, date).replace(MOD_LONG, pretty(date)).replace(MOD_SHORT, pretty(date, "%b"))
