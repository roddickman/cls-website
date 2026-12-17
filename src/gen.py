import html, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

OUT = sys.argv[1]
PREVIEW = len(sys.argv) > 2 and sys.argv[2] == "preview"
# Draft articles: shown in the preview only. The live build leaves them out, along with any block that links to them.
DRAFTS = {"anti-snap-euro-cylinders-explained"}
if not PREVIEW and DRAFTS:
    POSTS[:] = [p_ for p_ in POSTS if p_["slug"] not in DRAFTS]
    def _nodraft(v): return not any(f"tips-and-advice/{x})" in str(v) for x in DRAFTS)
    for p_ in POSTS: p_["blocks"] = [b for b in p_["blocks"] if _nodraft(b)]
    for p_ in SERVICE_PAGES.values(): p_["blocks"] = [b for b in p_["blocks"] if _nodraft(b)]
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css")).read()

def href(slug, depth):
    if slug.startswith(("http", "tel:", "mailto:", "#")):
        return slug
    frag = ""
    if "#" in slug:
        slug, frag = slug.split("#", 1); frag = "#" + frag
    p = "../" * depth + (slug.strip("/") + "/" if slug else "")
    if PREVIEW:
        p += "index.html"
    return (p or "./") + frag

def md(t, d):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{href(m.group(2), d)}">{m.group(1)}</a>', t)

def img(name, alt, d, cls="ph", eager=False):
    src = "../" * d + "images/" + name
    return (f'<div class="{cls}"><img src="{src}" alt="{html.escape(alt)}" {'fetchpriority="high"' if eager else 'loading="lazy"'} decoding="async" '
            f'onerror="this.parentNode.classList.add(\'noimg\');this.remove()"></div>')

KEY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
TICK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M7.7 14.3 3.4 10l1.4-1.4 2.9 2.9 7.5-7.5 1.4 1.4z"/></svg>'
MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3 3 17v20h34V17z" fill="var(--door)"/>'
        '<circle cx="20" cy="21" r="5" fill="var(--stone)"/><path d="M17.6 24h4.8l1.4 8h-7.6z" fill="var(--stone)"/></svg>')

def asset(n, d):
    return "../" * d + "assets/" + n

def call_btn(label=None, cls="btn call"):
    return f'<a class="{cls}" href="tel:{TEL}">{KEY}<span>{label or "Call " + PHONE}</span></a>'

def quote_btn(d, cls="btn ghost"):
    return f'<a class="{cls}" href="{href("contact", d)}">Get a quote</a>'

def badges():
    return '<ul class="badges">' + "".join(f"<li>{TICK}{b}</li>" for b in BADGES) + "</ul>"

NAV = [("", "Home"), ("services", "Services"), ("about", "About"), ("locations", "Locations"),
       ("tips-and-advice", "Tips & Advice"), ("contact", "Contact")]

MEGA = [("Emergencies", ["locked-out", "burglary-repairs", "lost-keys", "broken-key-extraction"]),
        ("Locks and doors", ["door-lock-replacement", "upvc-lock-repair", "garage-door-lock-repair", "digital-door-locks", "master-keyed-systems"]),
        ("Safes and key safes", ["safe-installations", "safe-opening", "key-safe-installation"])]
CHEV = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

def header(d, active):
    cur = lambda s: " aria-current=page" if s == active else ""
    cols = "".join(f'<div class="mcol"><p class="mh">{h}</p>' + "".join(f'<a href="{href(k, d)}"{cur(k)}>{SVC[k][1]}</a>' for k in ks) + '</div>' for h, ks in MEGA)
    mega = (f'<div class="dd"><a class="ddl" href="{href("services", d)}"{cur("services")}>Services</a>'
            f'<button class="ddt" type="button" aria-expanded="false" aria-controls="mega" aria-label="Show services">{CHEV}</button>'
            f'<div class="mega" id="mega">{cols}<a class="mall" href="{href("services", d)}">View all services &rarr;</a></div></div>')
    rest = "".join(f'<a href="{href(s, d)}"{cur(s)}>{n}</a>' for s, n in NAV if s not in ("", "services"))
    sv = lambda p_: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p_}</svg>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top tb"><div class="tb1"><div class="wrap">
<span class="tbarea">{sv('<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>')}<span>Cotswolds, Gloucestershire, Wiltshire &amp; Oxfordshire</span></span>
<a class="tbr" href="tel:{TEL}">{sv('<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>')}<span>{PHONE}</span></a>
<a href="mailto:{EMAIL}">{sv('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>')}<span>{EMAIL}</span></a>
</div></div>
<div class="tb2"><div class="wrap">
<a class="brand" href="{href("", d)}" aria-label="Cotswolds Lock and Safe home"><img class="tblogo" src="{asset("logo-556.webp", d)}" srcset="{asset("logo-278.webp", d)} 1x, {asset("logo-556.webp", d)} 2x" alt="Cotswolds Lock &amp; Safe" width="278" height="40"></a>
<nav id="nav" aria-label="Main"><a class="hm" href="{href("", d)}"{cur("")}>Home</a>{mega}{rest}</nav>
<a class="tcall" href="tel:{TEL}" aria-label="Call us today {PHONE}"><span class="tcn"><span class="tci">{KEY}</span><span class="tcx"><small>Call us today</small> <b>{PHONE}</b></span></span></a>
<button class="menu" aria-expanded="false" aria-controls="nav"><span></span>Menu</button>
</div></div>
</header>'''

def cta_band(title, d):
    return f'''<section class="cbanw"><div class="wrap"><div class="cban">{img("hero-alt.jpg", "", d, "pbg")}
<div class="cbt"><h2>{html.escape(title)}</h2><p>Call us or send a message. Local, DBS checked and fully insured, with no call-out charge.</p>
<div class="btns">{call_btn()}{quote_btn(d, "btn white")}</div></div></div></div></section>'''

REVIEWS = "https://search.google.com/local/reviews?placeid=ChIJcUm9cPjMdkgRLSHMsyjwBh0"
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3 6.6 7.2.7-5.4 4.8 1.6 7.1L12 17.5 5.6 21.2l1.6-7.1L1.8 9.3 9 8.6z"/></svg>'
def reviews_link(cls="revlink"):
    return f'<a class="{cls}" href="{REVIEWS}" target="_blank" rel="noopener">{STAR}<span>Read our reviews on Google</span></a>'

REVIEWS_LIST = [
    ("Sarah C.", "Lost patio door keys", ["I recently lost the keys to my patio door and needed a locksmith urgently. The service was excellent from start to finish. They arrived promptly, explained the options clearly, and fitted a brand-new lock quickly and professionally.", "The work was completed to a high standard, the price was fair, and everything was left clean and tidy. The new lock works perfectly and has given me peace of mind. Friendly, reliable, and efficient service \u2013 I would highly recommend them to anyone needing a locksmith."]),
    ("Andy S.", "uPVC front door repair", ["Had an issue with the locking mechanism on my UPVC front door, which meant not only was it secured by only one bar instead of 5, we couldn\u2019t open it from outside.", "Having already tried 5 other window/door suppliers who either weren\u2019t interested or couldn\u2019t come out for almost a month, I finally found Nigel of Cotswolds Lock and Safe.", "Not only was he able and willing to come out within the hour, he did exactly that, fixed the door and his fee was very reasonable. I wasn\u2019t home but my wife found Nigel to be thoroughly professional and a genuinely nice person.", "Very pleased with the service he provided and will be keeping hold of his details for sure."]),
    ("Linda G.", "Front door lock repair", ["Wow, fantastic response, organised a visit to come out, and knew what would be needed from my description of our issue. A very polite young man, clean worker and most importantly we now have a working front door, and I have a happy husband, LadyG"]),
    ("Clare C.", "Locksmith visit", ["Fantastic service from Nigel! Arrived within a few days of calling, was prompt, polite and efficient, did the job with no mess at all and gave extremely good advice. Will do jobs other locksmiths won\u2019t touch. Would highly recommend."]),
]

REVIEW_EXCERPTS = {
    "Sarah C.": "The service was excellent from start to finish. They arrived promptly, explained the options clearly, and fitted a brand-new lock quickly and professionally.",
    "Andy S.": "Not only was he able and willing to come out within the hour, he did exactly that, fixed the door and his fee was very reasonable.",
    "Linda G.": "Wow, fantastic response, organised a visit to come out, and knew what would be needed from my description of our issue.",
    "Clare C.": "Fantastic service from Nigel! Arrived within a few days of calling, was prompt, polite and efficient, did the job with no mess at all and gave extremely good advice.",
}

def reviews(d):
    stars = '<span class="rstars" role="img" aria-label="5 out of 5 stars">' + STAR * 5 + "</span>"
    gmark = '<svg class="gmark" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.2-2.1 3.5-5.1 3.5-8.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.7-4.9h-4v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.3 14.3a7.2 7.2 0 0 1 0-4.6V6.6h-4a12 12 0 0 0 0 10.8z"/><path fill="#EA4335" d="M12 4.8c1.8 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1C6.3 6.9 8.9 4.8 12 4.8z"/></svg>'
    cards = ""
    chev = lambda d_: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d_}"/></svg>'
    for n, topic, ps in REVIEWS_LIST:
        body = "".join(f"<p>{html.escape(p)}</p>" for p in ps)
        cards += (f'<figure class="rcard"><div class="rtop">{stars}{gmark}</div>'
                  f'<blockquote class="clamp">{body}</blockquote><button class="rmore" type="button" aria-haspopup="dialog">Read more</button>'
                  f'<figcaption><span class="ravatar" aria-hidden="true">{n[0]}</span><span><strong>{n}</strong><small>{topic}</small></span></figcaption></figure>')
    return ('<section class="band revc" id="reviews"><div class="wrap">'
            '<div class="rvhead"><p class="eyebrow">Reviews from Google</p><h2>What our customers say</h2><p>Real reviews from local customers, posted on our Google Business Profile.</p><span class="rvrule"></span></div>'
            f'<div class="rcar"><button class="rarr prev" type="button" aria-label="Previous reviews">{chev("m15 6-6 6 6 6")}</button><div class="rtrack">{cards}</div><button class="rarr next" type="button" aria-label="Next reviews">{chev("m9 6 6 6-6 6")}</button></div>'
            f'<div class="rvcta"><a class="rvlink" href="{REVIEWS}" target="_blank" rel="noopener">Read all our reviews on Google <span aria-hidden="true">&rarr;</span></a></div>'
            '<dialog class="rdlg" aria-label="Customer review"><button class="rdx" type="button" aria-label="Close">&times;</button><div class="rdb"></div></dialog>'
            '</div></section>')

MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3zm2 2v.5l7 4.5 7-4.5V7zm14 2.9-7 4.5-7-4.5V17h14z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'

# Optional photo uploads on the quote form. Set PHOTOS = False to remove them everywhere.
PHOTOS = False
CAM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13.5" r="3.5"/></svg>'
def photo_field(fid):
    if not PHOTOS: return ""
    return (f'<div class="qphotos"><label class="qpbtn" for="{fid}">{CAM}<span>Add photos</span><small>Optional, up to 3</small></label>'
            f'<input id="{fid}" class="qpin" type="file" name="photo1" accept="image/jpeg,image/png,image/webp,image/heic,image/heif" multiple>'
            f'<input type="file" name="photo2" accept="image/*" hidden><input type="file" name="photo3" accept="image/*" hidden>'
            f'<p class="qplist" aria-live="polite"></p></div>')

def quote_form(d, card=True, sfx=""):
    return f'''<form class="quote{" qcard" if card else ""}" name="quote" method="POST" data-netlify="true" netlify-honeypot="company" action="/contact/thanks/">
{"<p class=qh>Get a free quote</p><p class=qsub>Fill in the form and we&#x27;ll get back to you. In a hurry? Call " + PHONE + ".</p>" if card else ""}
<input type="hidden" name="form-name" value="quote"><p class="hp" aria-hidden="true"><input name="company" tabindex="-1" autocomplete="off" aria-label="Company"></p>
<div class="qrow2"><div><label for="f-name{d}{sfx}">Name</label><input id="f-name{d}{sfx}" name="name" required autocomplete="name"></div>
<div><label for="f-pc{d}{sfx}">Postcode</label><input id="f-pc{d}{sfx}" name="postcode" required autocomplete="postal-code" autocapitalize="characters" maxlength="10"></div></div>
<label for="f-email{d}{sfx}">Email</label><input id="f-email{d}{sfx}" name="email" type="email" required autocomplete="email">
<label for="f-msg{d}{sfx}">Message</label><textarea id="f-msg{d}{sfx}" name="message" rows="{5 if card else 7}" required placeholder="Tell us what you need help with"></textarea>
{photo_field(f"f-ph{d}{sfx}")}
<button class="btn call" type="submit">Send my request</button><p class="formnote" role="status"></p>
</form>'''

CHECKS = ["No call-out charge", "DBS checked and fully insured", "Honest, upfront pricing"]

def band_form(d):
    return f'''<div class="fband hq" id="quote"><p>Get in touch with Cotswolds Lock &amp; Safe today. Send us an enquiry using the form below and we'll get back to you as soon as possible.</p>
<form class="iform" name="quote" method="POST" data-netlify="true" netlify-honeypot="company" action="/contact/thanks/">
<input type="hidden" name="form-name" value="quote"><p class="hp" aria-hidden="true"><input name="company" tabindex="-1" autocomplete="off" aria-label="Company"></p>
<label class="sr" for="b-name{d}">Name</label><input id="b-name{d}" name="name" placeholder="Name" required autocomplete="name">
<label class="sr" for="b-email{d}">Email</label><input id="b-email{d}" name="email" type="email" placeholder="Email" required autocomplete="email">
<label class="sr" for="b-pc{d}">Postcode</label><input id="b-pc{d}" name="postcode" placeholder="Postcode" required autocomplete="postal-code" maxlength="10">
<label class="sr" for="b-msg{d}">How can we help?</label><textarea id="b-msg{d}" name="message" rows="5" required placeholder="How can we help? Tell us what's happened, e.g. locked out, uPVC door won't lock, key snapped in the lock, or a safe you'd like fitted."></textarea>
{photo_field(f"b-ph{d}")}
<div class="ifoot"><span>Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a>. No call-out charge.</span><button class="btn dark" type="submit">Enquire now</button></div></form><p class="formnote" role="status"></p></div>'''

def svc_hero2(title, sub, d, photo, alt, crumbs=""):
    w = html.escape(title).rsplit(" ", 2)
    h1 = f'{w[0]} <span class="acc">{" ".join(w[1:])}</span>' if len(w) == 3 else html.escape(title)
    stats = "".join(f'<li><i>{_sv(p)}</i><span><b>{a}</b><small>{b}</small></span></li>' for p, a, b in HERO_BOX)
    return f'''<section class="sh2"><div class="sh2bg"><img src="{"../" * d}images/{photo}" alt="{html.escape(alt)}" fetchpriority="high"></div>
<div class="wrap sh2in"><div class="sh2txt">{crumbs}<h1>{h1}</h1><p class="lede">{html.escape(sub)}</p>
<div class="btns hbtns"><a class="btn call hcall" href="tel:{TEL}">{KEY}<span>Call now: {PHONE}</span></a><a class="btn hq2" href="{href("contact", d)}">Get a free quote<svg class="tri" viewBox="0 0 10 10" aria-hidden="true"><path d="M3 1.5 7.5 5 3 8.5z"/></svg></a></div>
<ul class="hboxes hstat">{stats}</ul></div></div></section>'''

def photo_hero(title, sub, d, photo, alt, crumbs="", eyebrow=""):
    return wide_hero(d, title, sub, crumbs, photo=photo, alt=alt, form=False)

SHIELD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 9.6 8 11 4.6-1.4 8-6 8-11V5zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.9-4.9 1.4 1.4z"/></svg>'
CLOCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.6 3.5 2-1 1.7L11 13.7V6h2z"/></svg>'
POUND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4c-3 0-5 2-5 5v2H8v2h2v3c0 1-.5 2-1.5 2.5V20H17v-2h-6c.6-.7 1-1.6 1-2.6V13h3v-2h-3V9c0-1.8 1.2-3 3-3 1 0 1.8.3 2.4.8l1.2-1.6C17.7 4.4 16.4 4 15 4z"/></svg>'
GMARK = '<svg class="gmark" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.2-2.1 3.5-5.1 3.5-8.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.7-4.9h-4v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.3 14.3a7.2 7.2 0 0 1 0-4.6V6.6h-4a12 12 0 0 0 0 10.8z"/><path fill="#EA4335" d="M12 4.8c1.8 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1C6.3 6.9 8.9 4.8 12 4.8z"/></svg>'

def accent_h1(t):
    for sep in (" across ", " in "):
        i = t.rfind(sep)
        if i > 0:
            j = i + len(sep)
            return f'{html.escape(t[:j])}<span class="acc">{html.escape(t[j:])}</span>'
    return html.escape(t)

HERO_BOX = [('<path d="M8 2v4M16 2v4M3 10h18"/><rect x="3" y="4" width="18" height="17" rx="2"/>', "35+", "Years' experience"),
            ('<path d="M16 6.5A4 4 0 0 0 8.5 8.5V20H17M6 13h8"/>', "&pound;0", "Call-out charge"),
            ('<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/>', "DBS", "Checked &amp; insured")]

def hero_pill():
    return f'<a class="hpill" href="{REVIEWS}" target="_blank" rel="noopener">{GMARK}<span>Read our Google reviews</span></a>'

def hero_btns():
    return (f'<div class="btns hbtns"><a class="btn call hcall" href="tel:{TEL}">{KEY}<span>Call now: {PHONE}</span></a>'
            f'<a class="btn hq2 dq" href="#quote">Get a free quote<svg class="tri" viewBox="0 0 10 10" aria-hidden="true"><path d="M3 1.5 7.5 5 3 8.5z"/></svg></a><a class="btn hq2 mq" href="#quote-m">Get a free quote<svg class="tri" viewBox="0 0 10 10" aria-hidden="true"><path d="M3 1.5 7.5 5 3 8.5z"/></svg></a></div>')

def hero_boxes():
    return '<ul class="hboxes hstat">' + "".join(f'<li><i>{_sv(p)}</i><span><b>{a}</b><small>{b}</small></span></li>' for p, a, b in HERO_BOX) + '</ul>'

def usp_band():
    return ('<section class="uband"><div class="wrap"><h2 class="sr">Why choose us</h2><ul>' + "".join(
        f'<li><span class="uic">{ic}</span><strong>{a}</strong><small>{b}</small></li>' for ic, a, b in WHY_STRIP) + '</ul></div></section>')

def wide_hero(d, title="Trusted, local locksmiths across the Cotswolds", sub="Emergency lockouts, uPVC repairs, lock changes and safes for homes and businesses across Gloucestershire, Wiltshire and Oxfordshire. Family-run for over 35 years.", crumbs="", photo=None, alt="", form=True, bgimg="hero-wide.jpg", overlap=False):
    badges = "".join(f'<li><span class="wic">{ic}</span><span>{t}</span></li>' for ic, t in
                     [(POUND, "No call-out<br>charge"), (SHIELD, "DBS checked &amp;<br>fully insured"), (CLOCK, "35+ years<br>experience")])
    bg = "" if photo else f'<div class="whbg"><img src="{"../" * d}images/{bgimg}" alt="" fetchpriority="high"></div>'
    pic = f'<div class="svpic"><img src="{"../" * d}images/{photo}" alt="{html.escape(alt)}" fetchpriority="high"></div>' if photo else ""
    inhero = form and not photo
    formhtml = f'''{"" if inhero else '<div class="wrap">'}<div class="whform hq qx{" hf" if inhero else ""}" id="quote">
<div class="qxmain"><h2>Get a free quote</h2><p class="qxsub">Tell us what&#x27;s happened and we&#x27;ll get back to you with advice or a price.</p>
<form class="qform" name="quote" method="POST" data-netlify="true" netlify-honeypot="company" action="/contact/thanks/">
<input type="hidden" name="form-name" value="quote"><p class="hp" aria-hidden="true"><input name="company" tabindex="-1" autocomplete="off" aria-label="Company"></p>
<div class="qrow2"><div class="qf"><label class="sr" for="w-name">Name</label><input id="w-name" name="name" required autocomplete="name" placeholder="Name*"></div><div class="qf"><label class="sr" for="w-pc">Postcode</label><input id="w-pc" name="postcode" required autocomplete="postal-code" maxlength="10" placeholder="Postcode*"></div></div>
<div class="qf"><label class="sr" for="w-email">Email</label><input id="w-email" name="email" type="email" required autocomplete="email" placeholder="Email*"></div>
<div class="qf"><label class="sr" for="w-msg">How can we help?</label><textarea id="w-msg" name="message" rows="4" required placeholder="How can we help?*"></textarea></div>
{photo_field("w-ph")}
<div class="qff"><button class="btn call qsub2" type="submit"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 11.2 21 3.5l-4.6 17.3-5.2-5.6 6-7.7-8 6.4z"/></svg><span>Submit</span></button></div></form><p class="formnote" role="status"></p></div></div>{"" if inhero else "</div>"}''' if form else ""
    qbtns = (f'<a class="btn wghost dq" href="#quote">Get a free quote</a><a class="btn wghost mq" href="#quote-m">Get a free quote</a>' if form
             else f'<a class="btn wghost" href="{href("contact", d)}">Get a free quote</a>')
    return f'''<section class="whero wh2{" svhero" if photo else ""}{" wov" if overlap else ""}{"" if form else " noform"}"><div class="whtop">{bg}
<div class="wrap whin{" whf" if inhero else ""}"><div class="whtext">{crumbs}
<h1>{accent_h1(title) if inhero else html.escape(title)}</h1>
<p class="lede">{html.escape(sub)}</p>
{hero_btns() if inhero else f'<div class="btns">{call_btn("Call now: " + PHONE)}{qbtns}</div>'}
{'' if inhero else f'<ul class="whbadges">{badges}</ul>'}
</div>{pic}{formhtml if inhero else ""}</div></div>
{"" if inhero else formhtml}</section>'''

def mobile_quote(d, inline=False):
    f = quote_form(d, sfx="m")
    return f'<div class="mobq" id="quote-m">{f}</div>' if inline else f'<section class="band mobq" id="quote-m"><div class="wrap">{f}</div></section>'

SHOW_CK = False  # tracking and cookie banner removed for now (James, 16 Dec); set to bool(GA_ID or ADS_ID) to bring back
CKLINK = '<a href="#" class="cksettings">Cookie settings</a>' if SHOW_CK else ""

def footer(d):
    svc = "".join(f'<li><a href="{href(s, d)}">{SVC[s][1]}</a></li>' for s in FOOTER_SERVICES)
    areas = "".join(f'<li><a href="{href(TOWN_PAGES[k], d)}">{k} locksmith</a></li>' for k in FOOTER_TOWNS)
    return f'''<footer class="foot"><div class="wrap fgrid">
<div><a class="brand" href="{href("", d)}"><img src="{asset("logo-white-612.webp", d)}" srcset="{asset("logo-white-306.webp", d)} 1x, {asset("logo-white-612.webp", d)} 2x" alt="Cotswolds Lock &amp; Safe" width="306" height="44" loading="lazy" decoding="async"></a>
<p>Family-run locksmiths serving the Cotswolds, Gloucestershire, Wiltshire and Oxfordshire for over 35 years.</p></div>
<div><h3>Contact us</h3><ul><li>Call: <a href="tel:{TEL}">{PHONE}</a></li><li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{reviews_link("frev")}</li></ul></div>
<div><h3>Our services</h3><ul>{svc}<li><a href="{href("services", d)}">View all services</a></li></ul></div>
<div><h3>Areas</h3><ul>{areas}<li><a href="{href("locations", d)}">All locations</a></li></ul></div>
</div><div class="wrap legal"><span>&copy; 2026 Cotswolds Lock and Safe. All rights reserved.</span><span class="llinks"><a href="{href("privacy", d)}">Privacy &amp; cookies</a>{CKLINK}</span></div></footer>'''

LD = {"@type": "Locksmith", "@id": SITE + "/#business", "name": "Cotswolds Lock and Safe",
      "url": SITE + "/", "telephone": "+44" + TEL[1:], "email": EMAIL,
      "logo": SITE + "/assets/logo.png", "image": SITE + "/assets/og-image.png",
      "areaServed": ["Cotswolds", "Gloucestershire", "Wiltshire", "Oxfordshire"] + TOWNS_ALL,
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "18:00"}],
      "sameAs": ["https://www.facebook.com/people/Cotswolds-Lock-and-Safe/61577053276454/", "https://maps.app.goo.gl/Dppgz4n192chSMFFA"],
      "description": "Family-run locksmith serving the Cotswolds for over 35 years."}

SCRIPT = '''<script>{const b=document.querySelector('.menu'),n=document.getElementById('nav');
b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o)});document.querySelectorAll('.ddt').forEach(t=>t.addEventListener('click',e=>{e.stopPropagation();const dd=t.closest('.dd'),o=dd.classList.toggle('open');t.setAttribute('aria-expanded',String(o))}));document.addEventListener('click',e=>{document.querySelectorAll('.dd.open').forEach(dd=>{if(!dd.contains(e.target)){dd.classList.remove('open');dd.querySelector('.ddt').setAttribute('aria-expanded','false')}})});
document.querySelectorAll('.rcar').forEach(c=>{const t=c.querySelector('.rtrack'),p=c.querySelector('.prev'),n=c.querySelector('.next');if(!p||!n)return;const st=()=>{p.disabled=t.scrollLeft<4;n.disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-4};const go=d=>t.scrollBy({left:d*(t.firstElementChild.offsetWidth+18),behavior:'smooth'});p.onclick=()=>go(-1);n.onclick=()=>go(1);t.addEventListener('scroll',st,{passive:true});requestAnimationFrame(st)});const rfit=()=>document.querySelectorAll('.rmore').forEach(m=>{const q=m.previousElementSibling;if(q.classList.contains('clamp'))m.hidden=q.scrollHeight<=q.clientHeight+2});requestAnimationFrame(rfit);addEventListener('load',rfit);addEventListener('resize',rfit);document.querySelectorAll('.rmore').forEach(m=>m.addEventListener('click',()=>{const c=m.closest('.rcard'),g=document.querySelector('.rdlg');if(!g)return;const b=g.querySelector('.rdb');b.innerHTML='';const x=c.cloneNode(true);x.querySelector('.rmore').remove();x.querySelector('blockquote').classList.remove('clamp');b.append(x);g.showModal()}));document.querySelectorAll('.rdlg').forEach(g=>{g.querySelector('.rdx').onclick=()=>g.close();g.addEventListener('click',e=>{if(e.target===g)g.close()})});document.querySelectorAll('form[data-netlify]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const b=f.querySelector('button[type=submit]');if(b){b.disabled=true;b.dataset.t=b.textContent;b.textContent='Sending...'}
const done=()=>{const m=document.createElement('div');m.className='fdone';m.setAttribute('role','status');m.tabIndex=-1;m.innerHTML=DONE;f.parentNode.querySelectorAll(':scope>h2,:scope>p:not(.formnote)').forEach(e=>e.remove());f.replaceWith(m);const n=m.parentNode.querySelector('.formnote');if(n)n.remove();m.focus()};
if(PREVIEW){done();return}
fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()}).then(r=>{if(!r.ok)throw 0;done()}).catch(()=>{f.submit()})}))}</script>'''

IMGJS = """<script>{const L=[...document.querySelectorAll('img[loading=lazy]')];
L.forEach(i=>{if(i.complete)return;i.classList.add('fi');const s=()=>i.classList.add('in');i.addEventListener('load',s,{once:true});i.addEventListener('error',s,{once:true})});
const c=navigator.connection;if(!(c&&c.saveData)){const go=()=>setTimeout(()=>L.forEach(i=>{i.loading='eager'}),200);document.readyState==='complete'?go():addEventListener('load',go,{once:true})}}</script>"""

DONE_HTML = (f'<span class="fdic">{TICK}</span><p><strong>Your message has been received and we will get back to you shortly.</strong></p>'
             f'<p>If you require immediate assistance, please give us a call.</p><a class="btn call" href="tel:{TEL}">{KEY}<span>Call {PHONE}</span></a>')
CONSENT_HEAD = """<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});
gtag('set','ads_data_redaction',true);
(function(){var c=null;try{c=localStorage.getItem('cls-consent')}catch(e){}if(c==='granted'){gtag('consent','update',{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'})}})();
</script>"""
def tag_scripts():
    ids = [i for i in (GA_ID, ADS_ID) if i]
    if not ids:
        return ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script>'
            "<script>gtag('js',new Date());" + "".join(f"gtag('config','{i}');" for i in ids) + "</script>")

def cookie_banner(d):
    return f'''<div class="ckb" id="ckb" role="dialog" aria-live="polite" aria-label="Cookie preferences" hidden><div class="ckin">
<p><span class="ckl"><strong>Cookies on this site.</strong> We'd like to use analytics cookies to see how people use our website and to measure our adverts, so we can improve them. They're only set if you accept. </span><span class="cks">We'd like to use optional analytics cookies. </span><a href="{href("privacy", d)}">Privacy &amp; cookies</a></p>
<div class="ckbtns"><button type="button" class="btn call" data-ck="granted">Accept<span class="ckl"> cookies</span></button><button type="button" class="btn dark" data-ck="denied">Reject<span class="ckl"> cookies</span></button></div></div></div>'''

CONSENT_JS = """<script>{const b=document.getElementById('ckb');let c=null;try{c=localStorage.getItem('cls-consent')}catch(e){}
const show=()=>{b.hidden=false};if(!c)show();
b.querySelectorAll('[data-ck]').forEach(x=>x.addEventListener('click',()=>{const v=x.dataset.ck;try{localStorage.setItem('cls-consent',v)}catch(e){}
gtag('consent','update',{ad_storage:v,ad_user_data:v,ad_personalization:v,analytics_storage:v});b.hidden=true}));
document.querySelectorAll('.cksettings').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();show();b.querySelector('button').focus()}))}</script>"""


FONTCSS = "@font-face{font-family:'Inter';font-style:normal;font-weight:400 600;font-display:swap;src:url(FONTDIR/inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}@font-face{font-family:'Montserrat';font-style:normal;font-weight:700 800;font-display:swap;src:url(FONTDIR/montserrat-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}"

VDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images", "v")
VARS = {}
for _f in (os.listdir(VDIR) if os.path.isdir(VDIR) else []):
    _m = re.match(r"(.+)-(\d+)\.webp$", _f)
    if _m: VARS.setdefault(_m.group(1), []).append(int(_m.group(2)))
from PIL import Image as _Im
_ID = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
ORIGW = {f: _Im.open(os.path.join(_ID, f)).width for f in os.listdir(_ID) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))}
def add_srcset(doc):
    def fix(m):
        tag = m.group(0)
        if "srcset=" in tag: return tag
        pre, stem = m.group(1), m.group(3)
        ws = sorted(VARS.get(stem, []))
        if not ws: return tag
        ss = ", ".join(f"{pre}images/v/{stem}-{w}.webp {w}w" for w in ws)
        ow = ORIGW.get(m.group(2))
        if ow and ow > ws[-1]: ss += f", {pre}images/{m.group(2)} {ow}w"
        if 'fetchpriority="high"' in tag: sz = "100vw"
        elif 'loading="lazy"' in tag: sz = "auto, (max-width:760px) 92vw, 560px"
        else: sz = "(max-width:760px) 92vw, 560px"
        return tag.replace("<img ", f'<img srcset="{ss}" sizes="{sz}" ', 1)
    return re.sub(r'<img [^>]*?src="((?:\.\./)*)images/(([^"/]+)\.(?:jpe?g|png|webp))"[^>]*>', fix, doc)

def page(path, title, meta, body, active="", ld=None, crumbs=None, noindex=False):
    d = path.count("/")
    canon = SITE + "/" + (path.rsplit("index.html", 1)[0])
    graph = [LD] + ([ld] if ld else []) + ([crumbs_ld(crumbs)] if crumbs else [])
    ldj = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph})}</script>'
    doc = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(meta)}">
{"<meta name=robots content=noindex>" if noindex else f'<link rel="canonical" href="{canon}">'}
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(meta)}">
<meta property="og:type" content="{"article" if ld and ld.get("@type")=="BlogPosting" else "website"}"><meta property="og:url" content="{canon}">
<meta property="og:site_name" content="Cotswolds Lock &amp; Safe"><meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}/assets/og-image.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{asset("favicon-32.png", d)}"><link rel="apple-touch-icon" href="{asset("apple-touch-icon.png", d)}">
<meta name="theme-color" content="#f8a11b">
<link rel="preload" href="{asset("fonts/montserrat-latin.woff2", d)}" as="font" type="font/woff2" crossorigin><link rel="preload" href="{asset("fonts/inter-latin.woff2", d)}" as="font" type="font/woff2" crossorigin>
{(CONSENT_HEAD + tag_scripts()) if SHOW_CK else ""}
<style>{FONTCSS.replace("FONTDIR", asset("fonts", d).rstrip("/"))}{CSS}</style>{ldj}</head><body>
{header(d, active)}<main id="main">{body}</main>{footer(d)}
{cookie_banner(d) if SHOW_CK else ""}{IMGJS}{SCRIPT.replace("PREVIEW", "true" if PREVIEW else "false").replace("DONE", json.dumps(DONE_HTML))}{CONSENT_JS if SHOW_CK else ""}
</body></html>'''
    fp = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(add_srcset(doc))

def blocks_html(blocks, d, mid):
    out, i = [], 0
    for kind, val in blocks:
        if kind == "h2": out.append(f"<h2>{md(val, d)}</h2>")
        elif kind == "h3": out.append(f"<h3>{md(val, d)}</h3>")
        elif kind == "p": out.append(f"<p>{md(val, d)}</p>")
        elif kind == "bullets": out.append('<ul class="ticks">' + "".join(f"<li>{TICK}<span>{md(x, d)}</span></li>" for x in val) + "</ul>")
        elif kind == "steps": out.append('<ol class="steps">' + "".join(f"<li><span>{md(x, d)}</span></li>" for x in val) + "</ol>")
        elif kind == "list":
            if val == "SAFE_LIST": val = SAFE_LIST_MAIN
            elif val == "SAFE_LIST_SWINDON": val = safe_list_local("Swindon")
            elif val == "SAFE_LIST_CIRENCESTER": val = safe_list_local("Cirencester")
            out.append('<div class="items">' + "".join(f"<div class=item><span class=itk>{TICK}</span><div><h3>{md(a, d)}</h3><p>{md(b, d)}</p></div></div>" for a, b in val) + "</div>")
        elif kind == "mid":
            out.append(f'<aside class="mid"><p>{html.escape(mid)}</p>{call_btn()}</aside>' + (mobile_quote(d, True) if mid else ""))
    return "\n".join(out)

def hero(title, sub, d, pic, extra=""):
    return f'''<section class="hero"><div class="wrap hgrid">
<div class="htext"><h1>{html.escape(title)}</h1><p class="lede">{html.escape(sub)}</p>
<div class="btns">{call_btn()}{quote_btn(d)}</div>{badges()}{extra}</div>
<div class="hpic">{pic}</div></div></section>'''

SEO_TITLES = {
    "locked-out": "Locked Out? Fast Emergency Locksmith",
    "digital-door-locks": "Digital & Smart Door Lock Installation",
    "key-safe-installation": "Key Safe Installation in the Cotswolds",
    "burglary-repairs": "Burglary Repairs & Lock Changes",
    "broken-key-extraction": "Broken Key Extraction & Removal",
    "safe-installations": "Safe Installation in Swindon & the Cotswolds",
    "safe-opening": "Safe Opening Services, Cotswolds",
    "lost-keys": "Lost Keys? Lock Changes & Rekeying",
    "upvc-lock-repair": "uPVC Door Lock Repair, Cotswolds",
    "garage-door-lock-repair": "Garage Door Lock Repair",
    "master-keyed-systems": "Master Key Systems for Businesses",
    "door-lock-replacement": "Door Lock Replacement & Upgrades",
    "safe-installations-swindon": "Safe Installation in Swindon",
    "safe-installations-cirencester": "Safe Installation in Cirencester",
    "cirencester-locksmith": "Locksmith in Cirencester",
    "swindon-locksmith": "Locksmith in Swindon",
    "witney-locksmith": "Locksmith in Witney",
    "lechlade-locksmith": "Locksmith in Lechlade",
}

DOOR = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "door.svg")).read()

SVC_POSTS = {"locked-out": ("rogue-locksmiths-and-the-49er-scam-how-to-avoid-them", "How to spot a rogue locksmith and avoid the \u201c49er\u201d scam"),
             "upvc-lock-repair": ("upvc-door-problems-why-it-wont-lock-and-what-to-do", "Why your uPVC door won\u2019t lock, and what to do"),
             "door-lock-replacement": ("are-your-locks-insurance-compliant-the-homeowners-guide-to-bs-3621", "Are your locks insurance-compliant? Our guide to BS 3621"),
             **({} if (not PREVIEW and "anti-snap-euro-cylinders-explained" in DRAFTS) else {"burglary-repairs": ("anti-snap-euro-cylinders-explained", "Anti-snap euro cylinders explained")}),
             "lost-keys": ("are-your-locks-insurance-compliant-the-homeowners-guide-to-bs-3621", "Choosing insurance-approved locks: our guide to BS 3621")}
TOWN_PAGES_ALL = {t["town"]: k for k, t in TOWN.items()}
POST_SVC = {"rogue-locksmiths-and-the-49er-scam-how-to-avoid-them": ["locked-out", "lost-keys", "door-lock-replacement"],
            "anti-snap-euro-cylinders-explained": ["door-lock-replacement", "upvc-lock-repair", "burglary-repairs"],
            "upvc-door-problems-why-it-wont-lock-and-what-to-do": ["upvc-lock-repair", "door-lock-replacement", "locked-out"],
            "are-your-locks-insurance-compliant-the-homeowners-guide-to-bs-3621": ["door-lock-replacement", "burglary-repairs", "lost-keys"]}

def service_like(slug, p, active="services"):
    path = slug + "/index.html"; d = 1
    parent = ("Services", "services") if active == "services" else ("Locations", "locations")
    trail = [("Home", ""), parent, (p["title"], slug)]
    crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <a href="{href(parent[1], d)}">{parent[0]}</a></nav>'
    body = photo_hero(p["title"], p["sub"], d, p["img"], p["alt"], crumbs)
    if True:
        body = body.replace('<section class="whero', '<section class="whero sv-usp', 1) + ufeat(UFEAT_SAFE if slug.startswith("safe-installations") else None)
    side = (f'<aside class="sside"><div class="scard"><p class="sct">{html.escape(p["mid"] or "Need a locksmith?")}</p>'
            f'<p>Local, DBS checked and fully insured. Speak directly to the locksmith.</p>'
            f'<div class="sbtns">{call_btn()}{quote_btn(d)}</div>'
            '<ul class="schk">' + "".join(f"<li>{TICK}<span>{c}</span></li>" for c in CHECKS) + '</ul>' + reviews_link() + '</div></aside>')
    extra = ""
    if slug in SVC_POSTS:
        po = next(o for o in POSTS if o["slug"] == SVC_POSTS[slug][0])
        extra += f'<p class="further">Further reading: <a href="{href("tips-and-advice/" + po["slug"], d)}">{html.escape(SVC_POSTS[slug][1])}</a></p>'
    if active == "services" and slug != "safe-installations":
        extra += ('<div class="svareas"><h2>Areas we cover</h2><p>We cover 30+ miles around Swindon, across Gloucestershire, Wiltshire and Oxfordshire, including:</p><ul class="tnear">'
                  + "".join(f'<li><a href="{href(TOWN_PAGES_ALL[n], d)}">{PIN}<span>{n}</span></a></li>' for n in sorted(TOWN_PAGES_ALL))
                  + f'</ul><p class="svall"><a href="{href("locations", d)}">See all the areas we cover &rarr;</a></p></div>')
    body += f'<section class="band"><div class="wrap"><div class="bx sbody"><div class="prose">{blocks_html(p["blocks"], d, p["mid"])}{extra}</div>{side}</div></div></section>'
    if slug.startswith("safe-installations"): body += safe_calc(d) + safe_types(d)
    if p.get("faq"):
        body += ('<section class="band"><div class="wrap narrowfaq"><h2 class="ctr">' + slug.split("-")[-1].title() + ' safe installation FAQs</h2><div class="faq">'
                 + "".join(f'<details{" open" if n == 0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for n, (q, a) in enumerate(p["faq"])) + '</div></div></section>')
    body += cta_band(p["end"], d) + related(slug, d)
    page(path, f'{SEO_TITLES.get(slug, p["title"])} | Cotswolds Lock & Safe', p["meta"], body, active,
         service_ld(p.get("service", p["title"]), slug, p["meta"], p.get("area")), trail)

SAFE_GRADES = [("S1", "EN 14450", 2000), ("S2", "EN 14450", 4000), ("Grade 0", "EN 1143-1", 6000), ("Grade 1", "EN 1143-1", 10000),
               ("Grade 2", "EN 1143-1", 17500), ("Grade 3", "EN 1143-1", 35000), ("Grade 4", "EN 1143-1", 60000),
               ("Grade 5", "EN 1143-1", 100000), ("Grade 6", "EN 1143-1", 150000), ("Grade 7", "EN 1143-1", 250000)]

_S = 'fill="none" stroke="#151515" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
_O = '#f8a11b'
SAFE_ART = {
 "Freestanding home safes": f'<rect x="38" y="14" width="44" height="50" rx="4" fill="#fff" {_S}/><rect x="44" y="20" width="32" height="38" rx="2" {_S}/><circle cx="68" cy="39" r="4" fill="{_O}" stroke="#151515" stroke-width="2"/><path d="M58 39h6" {_S}/><path d="M42 64v4M78 64v4M20 68h80" {_S}/><path d="M46 67l-3 5M74 67l3 5" stroke="{_O}" stroke-width="3" stroke-linecap="round"/>',
 "Fire-resistant safes": f'<rect x="30" y="18" width="40" height="46" rx="4" fill="#fff" {_S}/><rect x="36" y="24" width="28" height="34" rx="2" {_S}/><path d="M48 41h10" {_S}/><path d="M18 68h84" {_S}/><path d="M88 62c-9 0-13-7-10-15 1 4 4 5 5 4-2-8 3-14 9-17-2 6 3 8 4 13 1-2 1-4 0-6 5 4 6 10 4 14-2 5-6 7-12 7z" fill="{_O}" stroke="#151515" stroke-width="2.2" stroke-linejoin="round"/>',
 "Wall safes": f'<rect x="8" y="6" width="104" height="68" fill="#efe9df"/>' + "".join(f'<path d="M8 {y}h104" stroke="#d6cdbd" stroke-width="1.6"/>' for y in (17,28,39,50,61)) + "".join(f'<path d="M{x} {y}v11" stroke="#d6cdbd" stroke-width="1.6"/>' for r, y in enumerate((6,17,28,39,50,61)) for x in ((24,48,72,96) if r % 2 else (12,36,60,84,108))) + f'<rect x="36" y="18" width="48" height="44" rx="3" fill="#fff" stroke="#151515" stroke-width="2.5"/><rect x="42" y="24" width="36" height="32" rx="2" fill="none" stroke="#151515" stroke-width="2"/><circle cx="68" cy="40" r="5" fill="{_O}" stroke="#151515" stroke-width="2"/><path d="M68 35v3" stroke="#151515" stroke-width="1.6"/><path d="M48 34v12" stroke="#151515" stroke-width="3" stroke-linecap="round"/>',
 "Business and cash safes": f'<path d="M10 70h100" {_S}/><rect x="16" y="12" width="40" height="58" rx="3" fill="#fff" {_S}/><rect x="22" y="18" width="28" height="12" rx="1.5" fill="#ecebe7" stroke="#151515" stroke-width="2"/><path d="M26 24h20" stroke="#151515" stroke-width="3" stroke-linecap="round"/><rect x="22" y="36" width="28" height="28" rx="2" {_S}/><circle cx="44" cy="50" r="3.5" fill="{_O}" stroke="#151515" stroke-width="2"/><rect x="62" y="56" width="30" height="13" rx="2" fill="{_O}" stroke="#151515" stroke-width="2.2"/><rect x="64" y="45" width="30" height="13" rx="2" fill="#fff" stroke="#151515" stroke-width="2.2"/><circle cx="79" cy="51.5" r="3.5" fill="none" stroke="#151515" stroke-width="1.8"/><path d="M68 48.5v6M90 48.5v6" stroke="#151515" stroke-width="1.6"/>' + "".join(f'<rect x="97" y="{y}" width="14" height="5" rx="2.5" fill="{_O}" stroke="#151515" stroke-width="1.8"/>' for y in (64,59,54)),
 "Key locks": f'<circle cx="60" cy="40" r="26" fill="{_O}" stroke="#151515" stroke-width="2.5"/><circle cx="60" cy="40" r="19" fill="none" stroke="#151515" stroke-width="1.6" opacity=".35"/><circle cx="60" cy="33" r="8" fill="#151515"/><path d="M55.5 36h9l3.5 18h-16z" fill="#151515"/>',
 "Combination locks": f'<circle cx="60" cy="40" r="26" fill="#fff" {_S}/><circle cx="60" cy="40" r="14" fill="{_O}" stroke="#151515" stroke-width="2.5"/><path d="M60 26v8" {_S}/>' + "".join(f'<path d="M60 16v{5 if i%3==0 else 3}" stroke="#151515" stroke-width="2" transform="rotate({i*30} 60 40)"/>' for i in range(12)) + '<path d="M60 8l-4 5h8z" fill="#151515"/>',
 "Digital keypad locks": f'<rect x="38" y="6" width="44" height="68" rx="6" fill="#fff" {_S}/><rect x="44" y="12" width="32" height="10" rx="2" fill="#151515"/><path d="M48 17h4M55 17h4M62 17h4" stroke="{_O}" stroke-width="2.5" stroke-linecap="round"/>' + "".join(f'<rect x="{45+c*11}" y="{27+r*11}" width="8" height="8" rx="2" fill="{_O if (r,c)==(3,2) else "#ecebe7"}" stroke="#151515" stroke-width="1.6"/>' for r in range(4) for c in range(3)),
}
def safe_art(name):
    return f'<div class="start"><svg viewBox="0 0 120 80" role="img" aria-hidden="true">{SAFE_ART[name]}</svg></div>'

def safe_types(d):
    types = "".join(f'<li>{safe_art(t)}<h3>{html.escape(t)}</h3><p>{html.escape(x)}</p></li>' for t, x in SAFE_TYPES)
    locks = "".join(f'<div class="stlock">{safe_art(t)}<h3>{html.escape(t)}</h3><p>{html.escape(x)}</p><dl>' + "".join(f'<dt>{a}</dt><dd>{html.escape(b)}</dd>' for a, b in pts) + '</dl></div>' for t, x, pts in SAFE_LOCKS)
    return (f'<section class="band"><div class="wrap"><div class="bx stypes"><h2>Types of safe</h2>'
            f'<p class="stin">The right safe depends on what you&#x27;re storing, where it can go and what your insurer needs. These are the main types we supply and fit.</p>'
            f'<ul class="stgrid">{types}</ul>'
            f'<h2 class="stl">Key, combination or digital keypad?</h2><p class="stin">Most safes come with a choice of lock. Each one has its strengths, and we&#x27;ll help you pick the one that suits how you&#x27;ll use the safe.</p>'
            f'<div class="stlocks">{locks}</div></div></div></section>')

def safe_calc(d):
    rows = "".join(f'<tr data-g="{i}"><th scope="row">{g}</th><td>&pound;{c:,}</td><td>&pound;{c*10:,}</td></tr>' for i, (g, std, c) in enumerate(SAFE_GRADES))
    data = json.dumps([[g, c] for g, std, c in SAFE_GRADES])
    return f'''<section class="band" id="safe-grade"><div class="wrap"><div class="bx scalc">
<div class="scin"><h2>Which safe grade do I need?</h2>
<p>Enter roughly how much you plan to keep in the safe and we&#x27;ll show you the grade insurers usually expect for that amount.</p>
<form class="scf" onsubmit="return false"><label for="sc-cash">Cash</label><div class="scfld"><span>&pound;</span><input id="sc-cash" inputmode="numeric" autocomplete="off" placeholder="0"></div>
<label for="sc-val">Jewellery and other valuables</label><div class="scfld"><span>&pound;</span><input id="sc-val" inputmode="numeric" autocomplete="off" placeholder="0"></div></form>
<div class="scres" aria-live="polite"><p class="scr0">Enter an amount to see the recommended grade.</p></div></div>
<div class="sctab"><table><caption>Typical insurance ratings for overnight storage</caption><thead><tr><th scope="col">Grade</th><th scope="col">Cash</th><th scope="col">Valuables</th></tr></thead><tbody>{rows}</tbody></table>
<p class="scnote">These are typical UK ratings. S1 and S2 are tested to EN 14450, and Grades 0 to 7 to EN 1143-1. Valuables are usually rated at ten times the cash figure, but every insurer sets its own limits, so always check your policy. A safe only meets its rating when it&#x27;s properly anchored, which is why professional fitting matters.</p></div>
</div></div></section>
<script>{{const G={data},f=n=>'£'+n.toLocaleString('en-GB'),c=document.getElementById('sc-cash'),v=document.getElementById('sc-val'),r=document.querySelector('.scres'),rows=document.querySelectorAll('.sctab tr[data-g]'),num=e=>{{const x=parseFloat((e.value||'').replace(/[^0-9.]/g,''));return isFinite(x)&&x>0?x:0}};
const run=()=>{{const a=num(c),b=num(v);rows.forEach(t=>t.classList.remove('on'));if(!a&&!b){{r.innerHTML='<p class="scr0">Enter an amount to see the recommended grade.</p>';return}}
const need=a*10+b,i=G.findIndex(g=>g[1]*10>=need);
if(i<0){{r.innerHTML='<p class="scl">For more than '+f(G[G.length-1][1])+' cash or '+f(G[G.length-1][1]*10)+' in valuables</p><p class="scg">Let&#x27;s talk</p><p>You&#x27;ll need a high-security safe and your insurer&#x27;s sign-off. <a href="{href("contact", d)}">Get in touch</a> and we&#x27;ll help you find the right one.</p>';return}}
rows[i].classList.add('on');const g=G[i];
r.innerHTML='<p class="scl">Recommended minimum</p><p class="scg">'+g[0]+'</p><p>Rated for about '+f(g[1])+' in cash or '+f(g[1]*10)+' in valuables.'+(a&&b?' Cash and valuables share the same rating, so we&#x27;ve combined them.':'')+'</p><a class="btn dark" href="{href("contact", d)}">Get a quote for a {{G}} safe</a>'.replace('{{G}}',g[0])}};
[c,v].forEach(e=>e.addEventListener('input',()=>{{const p=e.value.replace(/[^0-9]/g,'');e.value=p?Number(p).toLocaleString('en-GB'):'';run()}}))}}</script>'''

RELATED = {
 "door-lock-replacement": ["upvc-lock-repair", "digital-door-locks", "lost-keys"],
 "safe-installations": ["safe-opening", "key-safe-installation", "door-lock-replacement"],
 "upvc-lock-repair": ["door-lock-replacement", "burglary-repairs", "locked-out"],
 "burglary-repairs": ["door-lock-replacement", "upvc-lock-repair", "lost-keys"],
 "digital-door-locks": ["door-lock-replacement", "master-keyed-systems", "key-safe-installation"],
 "locked-out": ["lost-keys", "broken-key-extraction", "door-lock-replacement"],
 "garage-door-lock-repair": ["door-lock-replacement", "upvc-lock-repair", "lost-keys"],
 "broken-key-extraction": ["locked-out", "lost-keys", "door-lock-replacement"],
 "lost-keys": ["locked-out", "door-lock-replacement", "broken-key-extraction"],
 "key-safe-installation": ["safe-installations", "digital-door-locks", "door-lock-replacement"],
 "safe-opening": ["safe-installations", "key-safe-installation", "locked-out"],
 "master-keyed-systems": ["door-lock-replacement", "digital-door-locks", "key-safe-installation"],
}

def related(slug, d):
    bykey = {s[0]: s for s in SERVICES}
    others = [bykey[k] for k in RELATED.get(slug, []) if k in bykey] or [s for s in SERVICES if s[0] != slug][:3]
    c = "".join(hcard(o[0], d) for o in others)
    allc = (f'<a class="hcard hcall" href="{href("services", d)}"><div class="hctx"><span class="hcic">{ARROW}</span><h3>All our services</h3>'
            f'<p>Not sure what you need? See everything we do, or give us a call.</p><span class="hcm">View all services &rarr;</span></div></a>')
    return ('<section class="band msvc rel"><div class="wrap"><div class="mhead"><h2>Other services</h2><p>Locks, doors and safes for homes and businesses across the Cotswolds.</p></div>'
            f'<div class="hgrid hg4 noic">{c}{allc}</div></div></section>')

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.2 5.2 20 12l-6.8 6.8-1.4-1.4 4.4-4.4H4v-2h12.2l-4.4-4.4z"/></svg>'

def svc_tiles(d):
    t = "".join(f'<a class="stile" href="{href(s[0], d)}">{img(s[3], s[4], d)}<span class="stx"><span class="stn">{s[1]}</span><span class="std">{html.escape(s[2])}</span></span><span class="sarr">{ARROW}</span></a>' for s in SERVICES)
    return (f'<div class="stiles">{t}<a class="stile sall" href="{href("services", d)}"><span class="stx"><span class="stn">All locksmith services</span>'
            f'<span class="std">Not sure what you need? See everything we do.</span></span><span class="sarr">{ARROW}</span></a></div>')

def all_card(d, shown):
    extra = [x[1] for x in SERVICES if x[0] not in shown][:4]
    lis = "".join(f'<li>{TICK}<span>{html.escape(n)}</span></li>' for n in extra)
    wm = '<svg class="mallwm" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 14a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm5.6-4A6 6 0 1 0 12.6 14H16v3h3v-3h2v-4z"/></svg>'
    return (f'<a class="mcard mall2" href="{href("services", d)}">{wm}<div class="mallin"><span class="malle">{len(SERVICES)} <span class="mlx">locksmith </span>services</span><h3>All our services</h3>'
            f'<p class="mallp">Also including:</p><ul class="mallul">{lis}</ul></div><div class="mallft"><h3>View all services</h3><span>See everything<span class="mlx"> we do</span> &rarr;</span></div></a>')

HOME_SERVICES = ["locked-out", "upvc-lock-repair", "door-lock-replacement", "lost-keys", "safe-installations", "safe-opening"]

SVC_IC = {
 "locked-out": '<path d="M5 21V4a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v17M3 21h15"/><circle cx="13" cy="12" r="1"/><path d="M19 8v6M17 12l2 2 2-2"/>',
 "upvc-lock-repair": '<rect x="7" y="2.5" width="6" height="19" rx="1.5"/><path d="M13 9h6a1.5 1.5 0 0 1 0 3h-6"/><circle cx="10" cy="16" r="1.2"/>',
 "door-lock-replacement": '<rect x="4.5" y="10.5" width="15" height="11" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/><path d="M12 15v2.5"/>',
 "safe-installations": '<rect x="3" y="3.5" width="18" height="16" rx="2"/><circle cx="11" cy="11.5" r="3.5"/><path d="M17 9v5M6 19.5V21M18 19.5V21"/>',
 "safe-opening": '<rect x="3" y="3.5" width="18" height="16" rx="2"/><circle cx="12" cy="11.5" r="4"/><path d="M12 7.5v2M12 13.5v2M8 11.5h2M14 11.5h2"/>',
 "lost-keys": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.8-9.8M17 6l2.5 2.5M14.5 8.5 17 11"/>',
 "burglary-repairs": '<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="M12 8v5M12 16.2v.3"/>',
 "garage-door-lock-repair": '<path d="M3 21V9l9-5.5L21 9v12"/><path d="M6.5 21v-9h11v9M6.5 15h11M6.5 18h11"/>',
 "digital-door-locks": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M9 7h.01M12 7h.01M15 7h.01M9 10.5h.01M12 10.5h.01M15 10.5h.01M9 14h.01M12 14h.01M15 14h.01M12 18h.01"/>',
 "broken-key-extraction": '<circle cx="6.5" cy="17.5" r="3.5"/><path d="m9 15 4-4M15 9l5.5-5.5M18 6l2 2M11.5 8.5l1 1"/>',
 "key-safe-installation": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01"/>',
 "master-keyed-systems": '<circle cx="12" cy="6" r="3"/><path d="M12 9v4M12 13l-6 4M12 13l6 4M12 13v5"/><circle cx="6" cy="18.5" r="1.5"/><circle cx="18" cy="18.5" r="1.5"/><circle cx="12" cy="19.5" r="1.5"/>',
}

def hcard(k, d, h="h3"):
    return (f'<a class="hcard" href="{href(k, d)}"><div class="hctx"><span class="hcic">{_sv(SVC_IC.get(k, ""))}</span><{h}>{SVC[k][1]}</{h}>'
            f'<p>{html.escape(SVC[k][2])}</p><span class="hcm">Learn more &rarr;</span></div>{img(SVC[k][3], SVC[k][4], d, "ph hcph")}</a>')

def home_cards(d):
    c = "".join(f'<a class="hcard" href="{href(k, d)}"><div class="hctx"><span class="hcic">{_sv(SVC_IC.get(k, ""))}</span><h3>{SVC[k][1]}</h3>'
                f'<p>{html.escape(SVC[k][2])}</p><span class="hcm">Learn more &rarr;</span></div>{img(SVC[k][3], SVC[k][4], d, "ph hcph")}</a>' for k in HOME_SERVICES)
    return (f'<div class="hgrid noic">{c}</div>'
            f'<div class="hcmore"><a class="btn hcmorebtn" href="{href("services", d)}">View all services <span aria-hidden="true">&rarr;</span></a></div>')

def classic_tiles(d):
    return f'<div class="tiles">{"".join(card(s, d) for s in SERVICES)}<a class="tile more" href="{href("services", d)}"><span>View all services &rarr;</span></a></div>'

def card(s, d):
    return f'<a class="tile" href="{href(s[0], d)}">{img(s[3], s[4], d)}<span class="tag">{s[1]} &rarr;</span></a>'

ICONS = [
    '<path d="M12 3 2 11h3v9h5v-6h4v6h5v-9h3z"/>',
    '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.6 3.5 2-1 1.7L11 13.7V6h2z"/>',
    '<path d="M15 4c-3 0-5 2-5 5v2H8v2h2v3c0 1-.5 2-1.5 2.5V20H17v-2h-6c.6-.7 1-1.6 1-2.6V13h3v-2h-3V9c0-1.8 1.2-3 3-3 1 0 1.8.3 2.4.8l1.2-1.6C17.7 4.4 16.4 4 15 4z"/>',
    '<path d="M12 2 4 5v6c0 5 3.4 9.6 8 11 4.6-1.4 8-6 8-11V5zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.9-4.9 1.4 1.4z"/>',
    '<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>',
]

STATS = '''<section class="statsw"><div class="wrap"><div class="stats">
<div><strong>35+</strong><span>Years of local experience</span></div>
<div><strong>&pound;0</strong><span>Call-out charge</span></div>
</div></div></section>'''

WHY6 = WHY + [("No call&#8209;out charge", "You only pay for the work we do, never just for us turning up.")]
ICONS6 = ICONS + ['<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm4.3 7.7-5 5a1 1 0 0 1-1.4 0l-2.2-2.2 1.4-1.4 1.5 1.5 4.3-4.3z"/>']

def why(d):
    return ('<div class="why6">' + "".join(f'<div><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg></span><h3>{a}</h3><p>{b}</p></div>'
            for (a, b), ic in zip(WHY6, ICONS6)) + "</div>")

STEPS = [("Get in touch", "Call us or send an enquiry. Tell us about the door, lock or safe and what's gone wrong."),
         ("Honest quote", "We explain the problem and give you a clear, upfront price before any work starts."),
         ("Expert work", "We fix it on the spot where we can, using non-destructive methods wherever possible."),
         ("Checked and tidy", "We test everything works smoothly and leave your property secure and tidy.")]

def how(d):
    return '<div class="steps4">' + "".join(f'<div><span class="bign">{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(STEPS)) + "</div>"

def steps_row(d):
    arrow = '<span class="sarw" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg></span>'
    ic = ['<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/>',
          '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
          '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
          '<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/>']
    items = [f'<li class="snoic"><div><b>0{i+1}</b><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(STEPS)]
    return '<ol class="srow">' + f'<li class="sarli" aria-hidden="true">{arrow}</li>'.join(items) + '</ol>'


FAQS = [
    ("Do you charge a call-out fee?", "No. There's no call-out charge. You only pay for the work we do, and we'll give you a clear price before we start."),
    ("How quickly can you get to me if I'm locked out?", "We get to emergency lockouts as quickly as we can. When you call, we'll give you an honest idea of when we can be there, and our vehicles are equipped to fix most problems on the spot."),
    ("Will you damage my door or lock to get me in?", "We use non-destructive entry wherever possible, which protects your existing locks and keeps costs down. If a lock does need replacing, we can fit a new one there and then."),
    ("My uPVC door won't lock. Does it need replacing?", "Usually not. Most uPVC problems are caused by misalignment or a worn gearbox, and these can often be fixed by adjusting the door or replacing just the faulty part."),
    ("Which areas do you cover?", "We cover the Cotswolds and the surrounding parts of Gloucestershire, Wiltshire and Oxfordshire, including Swindon, Cirencester, Witney, Lechlade, Fairford, Tetbury, Burford and Carterton."),
    ("Are your locksmiths vetted?", "Yes. All of our locksmiths are DBS checked and fully insured, and we're a family-run local business rather than a call centre."),
]

def faq(d):
    return '<div class="faq">' + "".join(f'<details{" open" if i == 0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i, (q, a) in enumerate(FAQS)) + "</div>"

# Coverage map (self-contained SVG, approximate positions)
MAP_LON0, MAP_LAT0, MAP_LON1, MAP_LAT1, MAP_K = -2.58, 52.02, -0.98, 51.10, 7.0
MAP_CENTRE, MAP_R_MI = (51.558, -1.781), 30
def _xy(lat, lon):
    return round((lon - MAP_LON0) * 69.2 * MAP_K, 1), round((MAP_LAT0 - lat) * 111.2 * MAP_K, 1)
def _pl(pts):
    return " ".join(f"{x},{y}" for x, y in (_xy(a, b) for a, b in pts))
MAP_TOWNS = [  # name, lat, lon, label dx, dy, anchor, size class
    ("Swindon", 51.558, -1.781, 16, -12, "start", "big"),
    ("Cirencester", 51.718, -1.968, -14, -8, "end", ""), ("Witney", 51.785, -1.485, 12, -8, "start", ""),
    ("Lechlade", 51.693, -1.692, 12, 16, "start", ""),
    ("Highworth", 51.631, -1.712, 12, 6, "start", ""), ("Fairford", 51.709, -1.783, -12, -8, "end", ""),
    ("Burford", 51.809, -1.636, -12, 16, "end", ""), ("Carterton", 51.759, -1.594, 12, 14, "start", ""),
    ("Faringdon", 51.657, -1.586, 12, 6, "start", ""), ("Chippenham", 51.458, -2.115, 12, 6, "start", ""),
    ("Royal Wootton Bassett", 51.539, -1.902, -12, 16, "end", ""), ("Cricklade", 51.641, -1.857, -12, 4, "end", ""),
    ("Malmesbury", 51.584, -2.098, -12, -6, "end", ""), ("Tetbury", 51.637, -2.159, -12, -6, "end", ""),
    ("Stroud", 51.745, -2.217, -12, 6, "end", ""), ("Cheltenham", 51.900, -2.078, 12, -6, "start", ""),
    ("Gloucester", 51.864, -2.244, -12, 6, "end", ""), ("Northleach", 51.830, -1.838, -12, 2, "end", ""),
    ("Bourton-on-the-Water", 51.885, -1.758, 12, 6, "start", ""), ("Stow-on-the-Wold", 51.930, -1.722, 0, -12, "middle", ""),
    ("Chipping Norton", 51.942, -1.545, 12, 6, "start", ""), ("Woodstock", 51.848, -1.354, 12, 6, "start", ""),
    ("Oxford", 51.752, -1.258, 12, 6, "start", ""), ("Abingdon", 51.671, -1.283, 12, 6, "start", ""),
    ("Didcot", 51.609, -1.241, 12, 6, "start", ""), ("Wantage", 51.588, -1.426, -10, 18, "middle", ""),
    ("Hungerford", 51.414, -1.515, 0, 22, "middle", ""), ("Newbury", 51.401, -1.323, 12, 6, "start", ""),
    ("Marlborough", 51.420, -1.729, 12, 6, "start", ""), ("Pewsey", 51.341, -1.766, 12, 6, "start", ""),
    ("Devizes", 51.351, -1.995, 12, 6, "start", ""), ("Calne", 51.438, -2.004, 0, 22, "middle", ""),
    ("Corsham", 51.432, -2.186, -12, 12, "end", ""), ("Melksham", 51.373, -2.138, 12, 6, "start", ""),
    ("Trowbridge", 51.319, -2.208, 12, 6, "start", ""), 
]
MAP_ROADS = [
    ("mway", [(51.51, -2.62), (51.505, -2.36), (51.505, -2.16), (51.525, -1.95), (51.535, -1.84), (51.522, -1.76), (51.50, -1.62), (51.47, -1.51), (51.44, -1.32), (51.43, -1.15), (51.44, -0.96)]),
    ("mway", [(52.05, -2.17), (51.90, -2.17), (51.80, -2.27), (51.66, -2.42), (51.55, -2.55), (51.50, -2.60)]),
    ("road", [(51.522, -1.76), (51.60, -1.79), (51.641, -1.857), (51.718, -1.968), (51.80, -2.10), (51.864, -2.244)]),
    ("road", [(51.864, -2.244), (51.900, -2.078), (51.830, -1.838), (51.809, -1.636), (51.785, -1.485), (51.752, -1.258), (51.75, -0.96)]),
    ("road", [(51.381, -2.359), (51.432, -2.186), (51.458, -2.115), (51.438, -2.004), (51.42, -1.85), (51.420, -1.729), (51.414, -1.515), (51.401, -1.323), (51.42, -0.96)]),
    ("road", [(51.930, -1.722), (51.885, -1.758), (51.830, -1.838), (51.718, -1.968), (51.584, -2.098), (51.458, -2.115), (51.373, -2.138), (51.319, -2.208)]),
    ("road", [(51.558, -1.781), (51.60, -1.65), (51.657, -1.586), (51.70, -1.42), (51.752, -1.258)]),
    ("road", [(51.558, -1.781), (51.631, -1.712), (51.693, -1.692), (51.809, -1.636), (51.942, -1.545), (52.03, -1.50)]),
    ("road", [(51.522, -1.76), (51.47, -1.74), (51.420, -1.729), (51.341, -1.766), (51.25, -1.78)]),
    ("road", [(52.03, -1.20), (51.848, -1.354), (51.752, -1.258), (51.671, -1.283), (51.609, -1.30), (51.401, -1.323), (51.25, -1.33)]),
    ("road", [(51.718, -1.968), (51.709, -1.783), (51.693, -1.692)]),
    ("road", [(51.414, -1.515), (51.588, -1.426), (51.671, -1.283)]),
    ("road", [(51.522, -1.76), (51.43, -1.86), (51.351, -1.995), (51.373, -2.138)]),
]
MAP_RIVER = [(51.68, -2.04), (51.66, -1.95), (51.641, -1.857), (51.66, -1.78), (51.693, -1.692), (51.70, -1.55), (51.715, -1.45), (51.73, -1.37), (51.752, -1.262), (51.69, -1.27), (51.671, -1.278), (51.63, -1.20), (51.56, -1.13), (51.50, -1.10), (51.47, -0.98)]

def coverage_map(d):
    W, _ = _xy(MAP_LAT1, MAP_LON1); _, H = _xy(MAP_LAT1, MAP_LON0)
    cx, cy = _xy(*MAP_CENTRE); r = round(MAP_R_MI * 1.609 * MAP_K, 1)
    import math
    ex, ey = round(cx + r * math.cos(math.radians(15)), 1), round(cy + r * math.sin(math.radians(15)), 1)
    mx, my = (cx + ex) / 2, (cy + ey) / 2
    roads = "".join(f'<polyline class="{c}c" points="{_pl(p)}"/>' for c, p in MAP_ROADS) + "".join(f'<polyline class="{c}" points="{_pl(p)}"/>' for c, p in MAP_ROADS)
    towns = ""
    for name, lat, lon, dx, dy, an, big in MAP_TOWNS:
        x, y = _xy(lat, lon)
        slug = TOWN_PAGES.get(name)
        cls = "tmain" if slug else "tdot"
        rad = 11 if big else 8 if slug else 5
        dot = f'<circle class="{cls}" cx="{x}" cy="{y}" r="{rad}"/><text class="tlab{" tlb" if slug else ""}{" tbig" if big else ""}" x="{x + dx}" y="{y + dy}" text-anchor="{an}">{name}</text>'
        towns += f'<a href="{href(slug, d)}">{dot}</a>' if slug else dot
    regions = "".join(f'<text class="rlab" x="{_xy(a, b)[0]}" y="{_xy(a, b)[1]}" text-anchor="middle">{t}</text>' for t, a, b in [("GLOUCESTERSHIRE", 51.99, -2.30), ("OXFORDSHIRE", 51.99, -1.22), ("WILTSHIRE", 51.14, -2.00), ("BERKSHIRE", 51.32, -1.15)])
    return f'''<figure class="cmap"><svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="cmapt"><title id="cmapt">Map showing our coverage area, 30+ miles around Swindon, including {", ".join(t[0] for t in MAP_TOWNS)}</title>
<rect width="{W}" height="{H}" class="land"/><polyline class="river" points="{_pl(MAP_RIVER)}"/>{roads}
<circle class="rad" cx="{cx}" cy="{cy}" r="{r}"/><line class="rline" x1="{cx}" y1="{cy}" x2="{ex}" y2="{ey}"/>
{regions}<text class="rtxt" x="{mx + 10}" y="{my}" transform="rotate(15 {mx + 10} {my})" text-anchor="middle" dy="-8">30+ miles</text>{towns}</svg>
<figcaption><span><i class="k1"></i>Town pages</span><span><i class="k2"></i>Other towns</span><span><i class="k3"></i>30+ miles around Swindon</span><span class="cnote">Positions are approximate.</span></figcaption></figure>'''

PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
def town_grid(d):
    return '<ul class="tgrid">' + "".join(f'<li><a href="{href(TOWN_PAGES[t], d)}" aria-label="Locksmith in {t}">{PIN}<span>{t.replace("Royal Wootton Bassett", "Wootton Bassett")}</span><i>&rarr;</i></a></li>' for t in TOWNS_ALL) + '</ul>'

def areas_list(d, items=TOWNS_ALL):
    return '<ul class="towns">' + "".join(
        f'<li><a href="{href(TOWN_PAGES[t], d)}">{t}</a></li>' if t in TOWN_PAGES else f"<li>{t}</li>" for t in items) + "</ul>"

def crumbs_ld(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + (s + "/" if s else "")} for i, (n, s) in enumerate(crumbs)]}

def service_ld(name, slug, desc, area=None):
    return {"@type": "Service", "name": name, "serviceType": name, "url": f"{SITE}/{slug}/", "description": desc,
            "provider": {"@id": SITE + "/#business"}, "areaServed": area or ["Cotswolds", "Gloucestershire", "Wiltshire", "Oxfordshire"]}

# ---------- build ----------
if os.path.exists(OUT):
    for x in os.listdir(OUT):
        if x != "images":
            q = os.path.join(OUT, x); shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
os.makedirs(OUT, exist_ok=True)
shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), os.path.join(OUT, "assets"))
shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "images"), os.path.join(OUT, "images"), dirs_exist_ok=True)

# Home
d = 0
def _sv(p): return f'<svg class="st" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
WHY_STRIP = [(_sv('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'), "Emergency callouts", "An honest arrival time when you call."),
             (_sv('<path d="M16 6.5A4 4 0 0 0 8.5 8.5V20H17M6 13h8"/>'), "Upfront pricing", "A clear price before any work starts."),
             (_sv('<path d="M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17M3 21h18"/><circle cx="14.5" cy="12" r="1"/>'), "Non-destructive entry", "We protect your locks wherever possible."),
             (_sv('<path d="M3 11 12 4l9 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>'), "Local and family-run", "You speak to us, never a call centre.")]

ABT_IC = {
 "shield": _sv('<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/>'),
 "users": _sv('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 0 1 5.5 5"/>'),
 "search": _sv('<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.3-4.3"/>'),
 "wrench": _sv('<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>'),
}

USP = [('<path d="M16 6.5A4 4 0 0 0 8.5 8.5V20H17M6 13h8"/>', "No call-out charge"),
       ('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', "Emergency callouts"),
       ('<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/>', "DBS checked &amp; insured"),
       ('<path d="M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17M3 21h18"/><circle cx="14.5" cy="12" r="1"/>', "Non-destructive entry"),
       ('<path d="M12 2.5 14.8 8.3l6.2.8-4.6 4.3 1.2 6.2L12 16.6 6.4 19.6l1.2-6.2L3 9.1l6.2-.8z"/>', "35+ years experience")]

def usp_bar():
    return '<div class="uspbar"><div class="wrap"><ul>' + "".join(f'<li>{_sv(p)}<span>{t}</span></li>' for p, t in USP) + '</ul></div></div>'

def why_strip(d):
    return ('<section class="wsband"><div class="wrap"><div class="bx wstrip"><h2 class="sr">Why choose us</h2>' + "".join(
        f'<div><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg></span><span><strong>{a}</strong><small>{b}</small></span></div>'
        for ic, a, b in WHY_STRIP) + '</div></div></section>')

def review_strip(d):
    stars = '<span class="rstars" role="img" aria-label="5 out of 5 stars">' + STAR * 5 + "</span>"
    return (f'<section class="rstrip"><div class="wrap"><div class="rsin">{stars}<p><strong>Rated by local customers on Google.</strong> '
            f'<span class="rsq">&ldquo;Prompt, polite and efficient, did the job with no mess at all and gave extremely good advice.&rdquo; Clare C.</span></p>'
            f'<a href="#reviews">Read our reviews &rarr;</a></div></div></section>')

UFEAT = [('<path d="M16 6.5A4 4 0 0 0 8.5 8.5V20H17M6 13h8"/>', "No call&#8209;out charge", "You only pay for the work we do, never just for us turning up."),
         ('<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/>', "DBS checked &amp; insured", "Trained, vetted locksmiths you can trust in your home."),
         ('<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>', "35+ years&#x27; experience", "Local and family-run. You speak to us, never a call centre."),
         ('<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>', "Repair before replace", "Honest advice and a clear price before any work starts.")]

UFEAT_SAFE = UFEAT[:3] + [('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="m9 13 2 2 4-4"/>', "Free site survey", "We check where the safe will go and recommend the right safe and fixings.")]

def ufeat(items=None):
    return ('<section class="ufeat"><div class="wrap"><h2 class="sr">Why choose us</h2><ul>' + "".join(
        f'<li><span class="ufic">{_sv(p)}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for p, a, b in (items or UFEAT)) + '</ul></div></section>')

home = wide_hero(d, bgimg="about-fitting.jpg")
home += ufeat()
home += f'''<section class="band msvc"><div class="wrap">
<div class="mhead"><h2>Locksmith services for every home and business</h2><p>Whether it's a lockout, a sticking uPVC door or a new safe, we've got you covered. We'll explain your options, give you a clear price, and get your property secure again.</p></div>
{home_cards(d)}</div></section>
{mobile_quote(d)}
<section class="band hbw habout"><div class="wrap"><div class="ab3">
<div class="ab3img"><span class="ab3ring" aria-hidden="true"></span>{img("cylinder-fitting-crop.jpg", "A locksmith fitting a new brass euro cylinder to a navy composite door", d, "ab3ph")}<div class="ab3badge">{ABT_IC["shield"]}<span><strong>DBS checked &amp; insured</strong><small>For your peace of mind</small></span></div></div>
<div class="ab3text"><p class="eyebrow">About us</p><h2>Your local locksmiths <span class="acc">you can trust</span></h2>
<p>Locked out, a door that won't lock, or a safe that needs fitting? We're a local, family-run team and we've been doing this for over 35 years. Whatever the job, the person you speak to is the locksmith who turns up.</p>
<p>We take time to find out what's actually wrong, fix it where a repair will do, and tell you the price before we start.</p>
<ul class="ab3ticks"><li>{TICK}Local &amp; family-run</li><li>{TICK}DBS checked &amp; insured</li><li>{TICK}Repair before replace</li><li>{TICK}No call-out charge</li></ul>
<a class="btn call ab3btn" href="{href("about", d)}">More about us <span aria-hidden="true">&rarr;</span></a></div>
<div class="ab3stats">
<div>{_sv('<path d="M8 2v4M16 2v4M3 10h18"/><rect x="3" y="4" width="18" height="17" rx="2"/>')}<span><b>35+</b><small>Years of experience</small></span></div>
<div>{_sv('<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z"/><circle cx="12" cy="9" r="2.5"/>')}<span><b>30+</b><small>Miles covered around Swindon</small></span></div>
<div>{_sv('<path d="M16 6.5A4 4 0 0 0 8.5 8.5V20H17M6 13h8"/>')}<span><b>&pound;0</b><small>Call-out charge</small></span></div>
</div></div>
<div class="absteps"><div class="howbox"><p class="eyebrow ctr">Simple and straightforward</p><h2 class="ctr">How we work</h2>{how(d)}</div></div></div></section>
{reviews(d)}
<section class="band hbd harea2"><div class="wrap"><div class="ha2">
<div class="ha2text"><p class="eyebrow">Areas we cover</p><h2>Local locksmiths covering <span class="acc">30+ miles around Swindon</span></h2>
<p class="halede">Based in the Cotswolds, we work across Wiltshire, Gloucestershire and Oxfordshire, from Swindon and Cirencester to Witney, Chippenham and the villages in between.</p>
<ul class="ha2pts"><li>{PIN}<span><b>Wiltshire</b> Swindon, Chippenham, Marlborough &amp; more</span></li><li>{PIN}<span><b>Gloucestershire</b> Cirencester, Tetbury, Fairford &amp; more</span></li><li>{PIN}<span><b>Oxfordshire</b> Witney, Burford, Faringdon &amp; more</span></li></ul>
<div class="habtns">{call_btn("Call now: " + PHONE)}</div></div>
<div class="ha2panel"><div class="ha2hd"><p class="ha2ph">Towns we cover</p><span>and the villages around them</span></div>{town_grid(d).replace("</ul>", f'<li class="tgall"><a href="{href("locations", d)}"><span>All locations</span><i>&rarr;</i></a></li></ul>')}<p class="hanote">Don't see your town? We probably still cover it. Just give us a call.</p></div>
</div></div></section>
<section class="band hbw"><div class="wrap narrowfaq"><h2 class="ctr">Frequently asked questions</h2>{faq(d)}</div></section>
{cta_band("Contact us today", d)}'''
page("index.html", "Locksmith in the Cotswolds & Swindon | Cotswolds Lock & Safe",
     "Family-run Cotswolds locksmith for 35+ years: lockouts, uPVC repairs, lock changes and safes in Gloucestershire, Wiltshire and Oxfordshire. No call-out charge.",
     home, "")


# Services
d = 1
scards = "".join(hcard(x[0], d, "h2") for x in SERVICES)
body = f'''<section class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <span>Services</span></nav>
<h1>Our services</h1><p class="lede">Lockouts, lock repairs and replacements, safes and security upgrades for homes and businesses across the Cotswolds.</p></div></section>
<section class="band"><div class="wrap"><div class="hgrid noic">{scards}</div></div></section>
{cta_band("Need a locksmith?", d)}'''
page("services/index.html", "Locksmith Services | Cotswolds Lock & Safe",
     "Lockouts, lock replacement, uPVC repairs, broken key extraction, safes, key safes, digital locks and master key systems across the Cotswolds.", body, "services", crumbs=[("Home", ""), ("Services", "services")])

# About
STATS4 = f'''<div class="ab3stats">
<div>{_sv('<path d="M8 2v4M16 2v4M3 10h18"/><rect x="3" y="4" width="18" height="17" rx="2"/>')}<span><b>35+</b><small>Years of experience</small></span></div>
<div>{_sv('<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z"/><circle cx="12" cy="9" r="2.5"/>')}<span><b>30+</b><small>Miles covered around Swindon</small></span></div>
<div>{_sv('<path d="M16 6.5A4 4 0 0 0 8.5 8.5V20H17M6 13h8"/>')}<span><b>&pound;0</b><small>Call-out charge</small></span></div>
</div>'''
body = f'''<section class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <span>About</span></nav>
<h1>About us</h1><p class="lede">A family-run Cotswolds locksmith, serving homes and businesses for over 35 years.</p></div></section>
<section class="band hbw habout abpg"><div class="wrap"><div class="ab3">
<div class="ab3img"><span class="ab3ring" aria-hidden="true"></span>{img("cotswold-stone-cottages.jpg", "Honey-coloured Cotswold stone cottages beside a stream", d, "ab3ph", eager=True)}<div class="ab3badge">{ABT_IC["shield"]}<span><strong>DBS checked &amp; insured</strong><small>For your peace of mind</small></span></div></div>
<div class="ab3text"><p class="eyebrow">Who we are</p><h2>Trusted, local locksmiths <span class="acc">serving the Cotswolds</span></h2>
<p>We're a family-run locksmith serving homes and businesses across the Cotswolds. From lock repairs and replacements to safe installations, safe openings and emergency lockouts, we give honest advice with no hidden costs.</p>
<p>Our reputation is built on trust, attention to detail and customer care. All of our locksmiths are DBS checked and fully insured. When you call, you get a local expert, never a call centre or a subcontractor.</p>
<ul class="ab3ticks"><li>{TICK}Local &amp; family-run</li><li>{TICK}DBS checked &amp; insured</li><li>{TICK}Repair before replace</li><li>{TICK}No call-out charge</li></ul>
{call_btn("Call now: " + PHONE)}</div>
{STATS4}</div></div></section>
<section class="band abstory"><div class="wrap"><div class="abs2">
<div class="ab3text"><p class="eyebrow">Our story</p><h2>Honest, <span class="acc">no&#8209;nonsense</span> locksmiths</h2>
<p>We started the business to offer dependable, no-nonsense locksmith services backed by real experience. Since then we've helped countless customers with everything from snapped key extraction to key safe installation, and we treat every callout as if we were working for a neighbour.</p>
<h3>What you can expect</h3>
<p>We arrive on time, respect your property and focus on solving the problem, not upselling. You'll get a clear explanation, efficient work and a secure, tidy result. From one-off repairs to full security upgrades, we aim to get the job right first time.</p></div>
<div class="ab3img abimg2"><span class="ab3ring" aria-hidden="true"></span>{img("cls-logo-square.jpg", "Cotswolds Lock & Safe logo", d, "ab3ph logoph")}</div></div></div></section>
<section class="band hbw abhow"><div class="wrap"><div class="howbox"><p class="eyebrow ctr">Simple and straightforward</p><h2 class="ctr">How we work</h2>{how(d)}</div></div></section>
<section class="band abwhy"><div class="wrap"><div class="hs2head"><p class="eyebrow">Why choose us</p><h2>Experienced locksmiths, <span class="acc">honest value</span></h2><p>Dependable service from a local team that does the job properly.</p></div>{why(d)}</div></section>
{reviews(d)}
{cta_band("Need a locksmith?", d)}'''
page("about/index.html", "About Us | Cotswolds Lock & Safe",
     "Family-run, DBS-checked locksmiths serving homes and businesses across the Cotswolds for over 35 years. No call-out charge, no hidden costs.", body, "about", crumbs=[("Home", ""), ("About", "about")])

# Locations
tcard = lambda k: f'<a class="scard2 tcard" href="{href(TOWN_PAGES[k], d)}"><div><h3>Locksmith in {k}</h3><p>{html.escape(TOWN[TOWN_PAGES[k]]["coverage"])}</p><p class="pmeta">Postcodes: {TOWN[TOWN_PAGES[k]]["postcodes"]}</p><span class="more2">View {k} page &rarr;</span></div></a>'
tcards = "".join(f'<h2 class="cgh">{c}</h2><div class="sgrid lgrid">{"".join(tcard(k) for k in ks)}</div>' for c, ks in TOWN_COUNTY.items())
body = f'''<section class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <span>Locations</span></nav>
<h1>Areas we cover</h1><p class="lede">Local locksmith services across the Cotswolds, Gloucestershire, Wiltshire and Oxfordshire.</p></div></section>
<section class="band"><div class="wrap"><div class="bx lareas"><div><h2>All the towns we cover</h2>
<p>We cover 30+ miles around Swindon, reaching across the Cotswolds, Wiltshire, Gloucestershire and Oxfordshire. As well as our main town pages, we regularly work in these towns and the villages around them. Don't see your area? We may still be able to help, so <a href="{href("contact", d)}">get in touch</a> or call <a href="tel:{TEL}">{PHONE}</a>.</p>{areas_list(d)}</div>{coverage_map(d)}</div></div></section>
<section class="band"><div class="wrap">{tcards}</div></section>
{cta_band("Need a locksmith near you?", d)}'''
page("locations/index.html", "Areas We Cover | Cotswolds Lock & Safe",
     "Locksmith covering Swindon, Cirencester, Witney, Lechlade, Fairford, Tetbury, Burford, Highworth, Chippenham, Faringdon, Carterton and Royal Wootton Bassett.", body, "locations", crumbs=[("Home", ""), ("Locations", "locations")])

# Contact
opts = "".join(f"<option>{s[1]}</option>" for s in SERVICES) + "<option>Something else</option>"
crumbs_c = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <span>Contact</span></nav>'
chk = "".join(f"<li>{TICK}<span>{c}</span></li>" for c in CHECKS)
body = f'''<section class="shero"><div class="wrap"><div class="cbox">
<div class="cinfo">{crumbs_c}<h1>Contact your local locksmith</h1>
<p class="lede">Call or email for advice, questions or to arrange a visit, whether it's a lock problem or a security upgrade. Or send us a message and we'll get back to you as soon as possible.</p>
<a class="crow" href="tel:{TEL}"><span class="cic">{KEY}</span><span><small>Call us</small><strong>{PHONE}</strong></span></a>
<a class="crow" href="mailto:{EMAIL}"><span class="cic">{MAIL}</span><span><small>Email us</small><strong>{EMAIL}</strong></span></a>
<div class="crow"><span class="cic">{PIN}</span><span><small>Areas covered</small><strong>Cotswolds, Gloucestershire, Wiltshire &amp; Oxfordshire</strong></span></div>
<ul class="schk">{chk}</ul></div>
<div class="cform"><h2>Send us a message</h2><p class="qsub">Tell us what's happened and where you are, and we'll reply with advice or a quote.</p>{quote_form(d, card=False)}</div>
</div></div></section>
{reviews(d)}'''
page("contact/index.html", "Contact | Cotswolds Lock & Safe",
     "Contact Cotswolds Lock and Safe for emergency locksmith callouts, lock repairs, replacement locks, uPVC door repairs and security advice. Call 07403 390493.", body, "contact", crumbs=[("Home", ""), ("Contact", "contact")])
page("contact/thanks/index.html", "Thank you | Cotswolds Lock & Safe", "Thanks for getting in touch.",
     f'<section class="phead"><div class="wrap"><h1>Thank you</h1></div></section><section class="band"><div class="wrap"><div class="bx fdone fdpage">{DONE_HTML}</div></div></section>', "contact", noindex=True)

# Tips & advice
def callcard(d, title="Need some advice?", text="Call us and speak directly to the locksmith. No call-out charge."):
    return (f'<a class="scard2 scall" href="tel:{TEL}"><div><span class="scic">{KEY}</span><h3>{title}</h3>'
            f'<p>{text}</p><span class="btn call">{KEY}<span>Call {PHONE}</span></span></div></a>')

def read_mins(p):
    words = sum(len(str(v).split()) for _, v in p["blocks"])
    return max(2, round(words / 220))

items = "".join(f'''<a class="scard2" href="{href("tips-and-advice/" + p["slug"], d)}">{img(p["img"], p["title"], d)}<div>
<p class="pmeta"><time datetime="{p["date"]}">{p["date_h"]}</time> &middot; {read_mins(p)} min read</p><h2>{html.escape(p["title"])}</h2><p>{html.escape(p["meta"])}</p><span class="more2">Read article &rarr;</span></div></a>''' for p in POSTS)
page("tips-and-advice/index.html", "Home Security Tips & Advice | Cotswolds Lock & Safe",
     "Locksmith tips, home security advice and practical guides from Cotswolds Lock & Safe, covering lock repairs, uPVC door issues and emergency lockouts.",
     f'''<section class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <span>Tips &amp; advice</span></nav>
<h1>Tips &amp; advice</h1><p class="lede">Practical home security advice and locksmith guides from our team.</p></div></section>
<section class="band"><div class="wrap"><div class="sgrid pgrid">{items}</div></div></section>{cta_band("Need a hand with your locks?", d)}''',
     "tips-and-advice", crumbs=[("Home", ""), ("Tips & Advice", "tips-and-advice")])
def more_posts(cur, d):
    os_ = [o for o in POSTS if o is not cur]
    if not os_: return ""
    cards = "".join(f'''<a class="scard2" href="{href("tips-and-advice/" + o["slug"], d)}">{img(o["img"], o["title"], d)}<div>
<p class="pmeta"><time datetime="{o["date"]}">{o["date_h"]}</time> &middot; {read_mins(o)} min read</p><h3>{html.escape(o["title"])}</h3><p>{html.escape(o["meta"])}</p><span class="more2">Read article &rarr;</span></div></a>''' for o in os_)
    return (f'<section class="band moreposts"><div class="wrap"><div class="mhead"><h2>More tips &amp; advice</h2></div>'
            f'<div class="sgrid pgrid">{cards}</div><div class="hcmore"><a class="btn hcmorebtn" href="{href("tips-and-advice", d)}">View all tips <span aria-hidden="true">&rarr;</span></a></div></div></section>')

for p in POSTS:
    d = 2
    u = f"{SITE}/tips-and-advice/{p['slug']}/"
    ld = {"@type": "BlogPosting", "headline": p["title"], "datePublished": p["date"], "dateModified": p["date"],
          "mainEntityOfPage": u, "image": f"{SITE}/images/{p['img']}", "description": p["meta"],
          "author": {"@id": SITE + "/#business"}, "publisher": {"@id": SITE + "/#business"}}
    others = "".join(f'<li><a href="{href("tips-and-advice/" + o["slug"], d)}">{html.escape(o["title"])}</a></li>' for o in POSTS if o is not p)
    side = (f'<aside class="sside"><div class="scard"><p class="sct">Need a locksmith?</p><p>Local, DBS checked and fully insured.</p>'
            f'<div class="sbtns">{call_btn()}{quote_btn(d)}</div>{reviews_link()}</div>'
            + (f'<div class="moretips"><p class="sct2">Related services</p><ul>' + "".join(f'<li><a href="{href(k, d)}">{SVC[k][1]}</a></li>' for k in POST_SVC.get(p["slug"], [])) + '</ul></div>' if POST_SVC.get(p["slug"]) else "")
            + '</aside>')
    body = f'''<article><section class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <a href="{href("tips-and-advice", d)}">Tips &amp; advice</a></nav>
<h1>{html.escape(p["title"])}</h1><p class="pmeta"><time datetime="{p["date"]}">{p["date_h"]}</time> &middot; {read_mins(p)} min read</p></div></section>
<section class="band"><div class="wrap"><div class="bx sbody"><div class="prose">{img(p["img"], p["title"], d, "ph wide", eager=True)}{blocks_html(p["blocks"], d, "")}</div>{side}</div></div></section></article>{cta_band("Need a hand with your locks?", d)}{more_posts(p, d)}'''
    page(f'tips-and-advice/{p["slug"]}/index.html', p.get("seo", p["title"]) + " | Cotswolds Lock & Safe", p["meta"], body, "tips-and-advice", ld,
         [("Home", ""), ("Tips & Advice", "tips-and-advice"), (p["title"], "tips-and-advice/" + p["slug"])])

for slug, p in SERVICE_PAGES.items():
    service_like(slug, p)
for slug, p in SAFE_LOCAL.items():
    service_like(slug, p, "locations")

# Town pages
def md_html(t, d):
    # like md() but the text may already contain safe HTML entities
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{href(m.group(2), d)}">{m.group(1)}</a>', t)

def town_faq(t, d):
    town = t["town"]
    safe = f'<a href="{href(t["extra"], d)}">safe installation in {town}</a>' if t["extra"] else f'<a href="{href("safe-installations", d)}">safe installation</a>'
    qs = [
        (f"Do you charge a call-out fee in {town}?", f"No. There's no call-out charge anywhere in {town} or the surrounding area. You only pay for the work we do, and we'll give you a clear price before we start."),
        (f"Can you help if I'm locked out in {town}?", f"Yes. We handle <a href=\"{href('locked-out', d)}\">emergency lockouts</a> for homes, businesses and garages across {town}, using non-destructive entry wherever possible so your lock and door aren't damaged."),
    ] + [(q, md_html(a, d)) for q, a in t.get("faq", [])] + [
        (f"Do you fit safes and key safes in {town}?", f"Yes. We supply and fit home, business and insurance-approved safes, see {safe}, and we fit <a href=\"{href('key-safe-installation', d)}\">key safes</a> for carers, family and holiday lets."),
        (f"Are your {town} locksmiths vetted?", "Yes. All of our locksmiths are DBS checked and fully insured. We're a family-run local business, not a call centre."),
    ]
    return '<div class="faq">' + "".join(f'<details{" open" if n == 0 else ""}><summary>{html.escape(q)}</summary><p>{a}</p></details>' for n, (q, a) in enumerate(qs)) + "</div>"

JOB_IC = [_sv('<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><circle cx="12" cy="15.5" r="1.4"/>'),
          _sv('<path d="M3 11 12 4l9 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>'),
          _sv('<path d="M4 21V5a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v16M15 9h4a1 1 0 0 1 1 1v11M2 21h20M8 8h3M8 12h3M8 16h3"/>')]

TOWN_IMG = {"Witney": ("town-witney.jpg", 'The Buttercross and Town Hall in Witney Market Place'), "Wantage": ("town-wantage.jpg", 'The King Alfred statue and a flower stall on market day in Wantage Market Place'), "Tetbury": ("town-tetbury.jpg", 'Shops and Cotswold stone buildings with bunting in Tetbury town centre'), "Swindon": ("town-swindon.jpg", 'Aerial view of Swindon town centre at sunset'), "Royal Wootton Bassett": ("town-royal-wootton-bassett.jpg", 'The timber-framed Town Hall on stone pillars in Royal Wootton Bassett High Street'), "Marlborough": ("town-marlborough.jpg", "Looking down Marlborough's wide High Street from above"), "Malmesbury": ("town-malmesbury.jpg", 'Malmesbury on its hilltop at sunset, with the abbey above the rooftops'), "Lechlade": ("town-lechlade.jpg", "The River Thames at Lechlade with St Lawrence's church spire behind"), "Highworth": ("town-highworth.jpg", "Aerial view of Highworth's church and a busy market in the town centre"), "Faringdon": ("town-faringdon.jpg", 'The Old Town Hall in Faringdon Market Place'), "Fairford": ("town-fairford.jpg", 'Timber-framed and Cotswold stone buildings in the centre of Fairford'), "Cricklade": ("town-cricklade.jpg", 'Cricklade High Street lined with hanging baskets and period buildings'), "Cirencester": ("town-cirencester.jpg", "A Cirencester shopping street with bunting, looking towards the parish church tower"), "Chippenham": ("town-chippenham.jpg", "The historic Buttercross in Chippenham town centre"), "Carterton": ("town-carterton.jpg", "Shops and trees along a main street in Carterton town centre"), "Calne": ("town-calne.jpg", "Calne's parish church and a stone wall on Kingsbury Street"), "Burford": ("town-burford.jpg", "Cotswold stone houses on Burford High Street, looking down the hill to the countryside")}

def job_svc(j, x):
    a, b = j.lower(), x.lower()
    for keys, k in [(("upvc",), "upvc-lock-repair"), (("lockout",), "locked-out"), (("lost key",), "lost-keys"), (("digital",), "digital-door-locks"),
                    (("key safe",), "key-safe-installation"), (("garage", "outbuilding"), "garage-door-lock-repair"), (("safes",), "safe-installations")]:
        if any(w in a for w in keys): return k
    if "key safe" in b: return "key-safe-installation"
    if "master key" in b: return "master-keyed-systems"
    return "door-lock-replacement"

def job_link(t, j, x, d):
    k = job_svc(j, x)
    if k == "safe-installations":
        return f'<a class="tjl" href="{href("safe-installations", d)}">Safe installation in {t["town"]} &rarr;</a>'
    return f'<a class="tjl" href="{href(k, d)}">{SVC[k][1]} &rarr;</a>'

def town_text(t, d):
    town = t["town"]
    ticks = "".join(f"<li>{TICK}{x}</li>" for x in ["No call-out charge", "A price before we start", "DBS checked &amp; insured", "Family-run, not a call centre"])
    jobs = "".join(f'<li><span class="tjic">{JOB_IC[i % 3]}</span><h3>{html.escape(j)}</h3><p>{html.escape(x)}</p>{job_link(t, j, x, d)}</li>' for i, (j, x) in enumerate(t.get("jobs", [])))
    areas = "".join(f"<li>{html.escape(a)}</li>" for a in t["areas"])
    near = "".join(f'<li><a href="{href(n, d)}">{PIN}<span>{TOWN[n]["town"]}</span></a></li>' for n in t.get("near", []))
    safe = (f'<a class="tsafe" href="{href(t["extra"], d)}"><span class="tjic">{JOB_IC[0]}</span><span><b>Need a safe in {town}?</b><small>See our page on safe installation in {town} &rarr;</small></span></a>' if t["extra"] else "")
    return f"""<section class="band tloc"><div class="wrap">
<div class="tl1"><div class="ab3img"><span class="ab3ring" aria-hidden="true"></span>{img(*TOWN_IMG.get(town, ("front-door-lock-repair.jpg", "A locksmith repairing the lock on a front door")), d, "ab3ph")}</div>
<div class="tl1t"><p class="eyebrow">Your local locksmith</p><h2>{(f"Family-run locksmiths covering <span class=\"acc\">{town}</span>" if [x["town"] for x in TOWN.values()].index(town) % 2 == 0 else f"Lock problems in <span class=\"acc\">{town}</span>? We can help")}</h2>
<p>{html.escape(t["about"])}</p><p>{html.escape(t["local"])}</p>
<ul class="ab3ticks">{ticks}</ul>{call_btn("Call now: " + PHONE)}</div></div>
<div class="tl2"><div class="tl2h"><p class="eyebrow">What we do here</p><h2>Common locksmith jobs in {town}</h2></div><ul class="tjobs2">{jobs}</ul></div>
<div class="tl3"><div class="tlp"><h3>Areas we cover in and around {town}</h3><ul class="tareas">{areas}</ul></div>
<div class="tlp"><h3>Nearby towns we cover</h3><ul class="tnear">{near}</ul></div></div>
</div></section>
"""

for slug, t in TOWN.items():
    d = 1
    town = t["town"]
    h1 = f"Your local locksmith in {town}"
    extra = f'<p>Looking for a safe? See our page on <a href="{href(t["extra"], d)}">safe installation in {town}</a>.</p>' if t["extra"] else ""
    body = wide_hero(d, h1, t["sub"], bgimg="about-fitting.jpg") + ufeat()
    OLDPROSE = f'''<section class="band tprose"><div class="wrap"><div class="bx tsolo">
<div class="prose"><h2>A trusted locksmith in {town}</h2><p>{html.escape(t["about"])}</p>
<h2>Homes and businesses in {town}</h2><p>{html.escape(t["local"])}</p>
<h2>Common locksmith jobs in {town}</h2><ul class="tjobs">{"".join(f'<li><strong>{html.escape(j)}.</strong> {html.escape(x)}</li>' for j, x in t.get("jobs", []))}</ul>{extra}
<p class="tnearp">We also cover nearby towns: {", ".join(f'<a href="{href(n, d)}">locksmith in {TOWN[n]["town"]}</a>' for n in t.get("near", []))}.</p></div>
</div></div></section>
'''
    body += f'''<section class="band tsvc"><div class="wrap">
<div class="mhead"><h2>Locksmith services in {town}</h2><p>Everything from emergency lockouts to safes and security upgrades, for homes and businesses in {town}.</p></div>
{home_cards(d)}</div></section>
{mobile_quote(d)}
{town_text(t, d)}{reviews(d)}
<section class="band tfaq"><div class="wrap narrowfaq"><h2 class="ctr">{town} locksmith FAQs</h2>{town_faq(t, d)}</div></section>
{cta_band(f"Need a locksmith in {town}?", d)}'''
    page(f"{slug}/index.html", f'Locksmith in {town} | Cotswolds Lock & Safe', t["meta"], body, "locations",
         service_ld(f"Locksmith in {town}", slug, t["meta"], [town] + t["areas"]))

# Privacy & cookies
d = 1
body = f'''<section class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("", d)}">Home</a> / <span>Privacy &amp; cookies</span></nav>
<h1>Privacy &amp; cookies</h1><p class="lede">How we use your information and the cookies on this website.</p></div></section>
<section class="band"><div class="wrap"><div class="bx prose ppol">
<h2>Who we are</h2><p>This website is run by Cotswolds Lock and Safe, a locksmith serving the Cotswolds, Gloucestershire, Wiltshire and Oxfordshire. If you have any questions about this policy or your information, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{TEL}">{PHONE}</a>.</p>
<h2>Information we collect</h2><p>When you send us a message through a form on this website, we collect your name, email address, postcode and the details you give us. We use this only to reply to you, give you a quote and arrange any work you ask for. Form messages are delivered to us through our website host, Netlify.</p>
<p>When you call or email us, we keep the details you give us so we can deal with your enquiry and any work we carry out.</p>
<p>We don't sell your information or share it with anyone for their own marketing.</p>
<h2>How long we keep it</h2><p>We keep enquiries and job records only as long as we need them to deal with your enquiry, carry out the work and meet our legal and accounting obligations.</p>
<h2>Cookies</h2><p>Cookies are small files a website stores on your device. This website doesn't use any tracking, analytics or advertising cookies. If we add any in future, we'll update this page and ask for your permission first.</p>
<h2>Your rights</h2><p>You can ask us for a copy of the information we hold about you, and ask us to correct or delete it. Contact us using the details above. If you're unhappy with how we've handled your information, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>.</p>
<p class="pmeta">Last updated: December 2026</p>
</div></div></section>'''
page("privacy/index.html", "Privacy & Cookies | Cotswolds Lock & Safe", "How Cotswolds Lock and Safe uses your information and the cookies on this website.", body, "privacy", crumbs=[("Home", ""), ("Privacy & cookies", "privacy")])

# 404
page("404.html", "Page not found | Cotswolds Lock & Safe", "Page not found.",
     f'<section class="band pagehead nf"><div class="wrap"><h1>Sorry, this page doesn\'t exist</h1>'
     f'<p class="lede">The link may be old or mistyped. Head back to our homepage, or give us a call if you need a locksmith.</p>'
     f'<div class="nfbtns"><a class="btn call nfhome" href="{"index.html" if PREVIEW else "/"}">&larr; Back to the homepage</a>{call_btn(cls="btn ghost")}</div></div></section>', noindex=True)

if not PREVIEW:  # 404 is served at any depth, so make its relative links start from the site root
    _p = os.path.join(OUT, "404.html"); _h = open(_p).read()
    open(_p, "w").write(_h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><base href="/">', 1))

# sitemap, robots, netlify
urls = ["", "services/", "about/", "locations/", "contact/", "tips-and-advice/", "privacy/"] + \
       [f"tips-and-advice/{p['slug']}/" for p in POSTS] + [s + "/" for s in list(SERVICE_PAGES) + list(SAFE_LOCAL) + list(TOWN)]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-15</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(OUT, "_headers"), "w").write("/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/images/*\n  Cache-Control: public, max-age=2592000\n/assets/*\n  Cache-Control: public, max-age=2592000\n")
# Redirects for old or guessed addresses (16 Dec: Netlify showed 404s like /cirencester/, /swindon/lockouts, /chippenham/safes/).
# Netlify only applies these when no real page exists at that address, so real pages are never redirected.
SVC_ALIAS = {"lockouts": "locked-out", "lockout": "locked-out", "locked-out": "locked-out", "emergency-locksmith": "locked-out",
    "safes": None, "safe": None, "safe-installation": None, "safe-installations": None, "safe-opening": "safe-opening", "safe-openings": "safe-opening",
    "upvc": "upvc-lock-repair", "upvc-locks": "upvc-lock-repair", "upvc-lock-repair": "upvc-lock-repair", "upvc-door-repair": "upvc-lock-repair",
    "lock-replacement": "door-lock-replacement", "lock-change": "door-lock-replacement", "lock-changes": "door-lock-replacement", "door-lock-replacement": "door-lock-replacement",
    "burglary-repairs": "burglary-repairs", "burglary-repair": "burglary-repairs", "digital-door-locks": "digital-door-locks", "smart-locks": "digital-door-locks",
    "garage-door-lock-repair": "garage-door-lock-repair", "garage-locks": "garage-door-lock-repair", "garage-doors": "garage-door-lock-repair",
    "broken-key-extraction": "broken-key-extraction", "key-extraction": "broken-key-extraction", "lost-keys": "lost-keys", "lost-or-stolen-keys": "lost-keys",
    "key-safe-installation": "key-safe-installation", "key-safes": "key-safe-installation", "key-safe": "key-safe-installation",
    "master-keyed-systems": "master-keyed-systems", "master-key-systems": "master-keyed-systems", "services": None}
rd = ["/home  /  301", "/home/  /  301", "/safe-installations-cirencester  /safe-installations/  301", "/safe-installations-cirencester/  /safe-installations/  301", "/safe-installations-swindon  /safe-installations/  301", "/safe-installations-swindon/  /safe-installations/  301"]
for a, t in SVC_ALIAS.items():
    if t and a != t: rd += [f"/{a}  /{t}/  301", f"/{a}/  /{t}/  301"]
rd += ["/safes  /safe-installations/  301", "/safes/  /safe-installations/  301", "/safe  /safe-installations/  301",
       "/blog  /tips-and-advice/  301", "/blog/*  /tips-and-advice/  301", "/tips-and-advice/*  /tips-and-advice/  301",
       "/heading-off-*  /tips-and-advice/  301", "/areas  /locations/  301", "/areas/*  /locations/  301", "/locations/*  /locations/  301",
       "/services/*  /services/  301", "/contact-us  /contact/  301", "/about-us  /about/  301"]
for slug in TOWN:
    town = slug[:-len("-locksmith")]
    tp = f"/{slug}/"
    safe = f"/safe-installations-{town}/" if os.path.exists(os.path.join(OUT, f"safe-installations-{town}", "index.html")) else "/safe-installations/"
    names = {town, town.title(), town.replace("-", "")}
    for n in sorted(names):
        rd += [f"/{n}  {tp}  301", f"/{n}/  {tp}  301"]
        for pat in ("locksmith-{}", "locksmiths-{}", "locksmith-in-{}", "locksmiths-in-{}", "{}-locksmiths", "{}-locksmith", "emergency-locksmith-{}", "{}-locksmith-services"):
            u = "/" + pat.format(n)
            if u.lower() != tp.rstrip("/"): rd += [f"{u}  {tp}  301", f"{u}/  {tp}  301"]
    for a, t in SVC_ALIAS.items():
        dest = safe if t is None and a.startswith("safe") else (f"/{t}/" if t else tp)
        rd += [f"/{town}/{a}  {dest}  301", f"/{town}/{a}/  {dest}  301"]
    rd += [f"/{town}/*  {tp}  301", f"/{slug}/*  {tp}  301"]
open(os.path.join(OUT, "_redirects"), "w").write("\n".join(rd) + "\n")
print(len(urls), "pages")
