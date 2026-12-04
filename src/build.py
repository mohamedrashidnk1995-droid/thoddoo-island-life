#!/usr/bin/env python3
"""Builds the Thoddoo Island Life pages.

Every page shares one header, footer and SEO block. Page content lives in
src/parts/*.html. Edit those, then run:  python3 src/build.py
The finished pages, sitemap.xml and robots.txt are written to the repo root.
"""
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "src" / "parts"

# ---- Change this when the site gets its own domain (keep the trailing slash) ----
SITE_URL = "https://mohamedrashidnk1995-droid.github.io/thoddoo-island-life/"

# ---- Google Search Console: paste the code from the "HTML tag" verification method ----
#      (only the content="..." value), then rebuild. Leave empty if you verify by DNS.
GOOGLE_SITE_VERIFICATION = ""
# ---- Google Analytics 4 measurement ID, e.g. "G-ABC123XYZ". Loads only after cookie consent. ----
GA4_ID = ""

NAME = "Thoddoo Island Life"
BOOKING_URL = "https://www.booking.com/hotel/mv/thoddoo-island-life.html"
TRIPADVISOR_URL = "https://www.tripadvisor.com/Hotel_Review-g6487172-d23182671-Reviews-Thoddoo_Island_Life-Thoddoo.html"
ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": "Sabudheleemage, Dhilbahaaru Magu",
    "addressLocality": "Thoddoo",
    "addressRegion": "Alif Alif Atoll",
    "postalCode": "09010",
    "addressCountry": "MV",
}

NAV = [
    ("index.html", "Home"),
    ("rooms.html", "Rooms"),
    ("dining.html", "Dining"),
    ("beach-dinner.html", "Beach dinner"),
    ("thoddoo.html", "Thoddoo"),
    ("plan.html", "Plan your trip"),
    ("gallery.html", "Gallery"),
    ("contact.html", "Contact"),
]

PAGES = [
    {
        "file": "index.html",
        "title": "Thoddoo Island Life | Guesthouse on Thoddoo Island, Maldives",
        "description": "Thoddoo Island Life is a locally run guesthouse on Thoddoo island, Maldives: garden and balcony rooms, fresh-fruit breakfasts, harbour pick-up and island trips, a 6-minute walk from the beach.",
        "keywords": "Thoddoo Island Life, Thoddoo guesthouse, guesthouse Thoddoo Maldives, where to stay in Thoddoo, Thoddoo hotel, Alif Alif Atoll guesthouse, budget Maldives local island, Thoddoo bikini beach",
        "image": "assets/il15.jpg",
        "parts": ["hero", "welcome", "hosts", "three-reasons", "rooms-teaser", "island-banner", "exp-teaser", "reviews", "cta"],
    },
    {
        "file": "rooms.html",
        "title": "Rooms | Thoddoo Island Life Guesthouse, Maldives",
        "description": "Three room types at Thoddoo Island Life: Deluxe Double Room with garden terrace, Double or Twin Room with Balcony, and a family room with queen and twin beds. Air conditioning, private bathroom, free Wi-Fi.",
        "keywords": "Thoddoo rooms, Thoddoo Island Life rooms, deluxe double room Thoddoo, room with balcony Thoddoo, family room Thoddoo Maldives",
        "image": "assets/il05.jpg",
        "hero": {"slides": [('assets/il13.jpg', 'center 60%', 'Garden rooms at Thoddoo Island Life'), ('assets/il63.jpg', 'center 55%', 'Balcony room'), ('assets/unsplash/beach-aerial.jpg', 'center 50%', 'Bikini beach, 6 minutes away'), ('assets/unsplash/palm-road.jpg', 'center 60%', 'Palm lanes through the farms')], "h1": "Our <em>rooms</em>", "lead": "Spacious, spotless rooms around a tropical garden, each with its own terrace or balcony."},
        "parts": ["rooms", "house-rules", "contact-cta"],
    },
    {
        "file": "dining.html",
        "title": "Dining & Beach Dinners | Thoddoo Island Life, Maldives",
        "description": "Breakfast with fresh island fruit, home-style Maldivian lunches, seafood barbecues and candle-lit dinners on the beach at Thoddoo Island Life guesthouse.",
        "keywords": "Thoddoo restaurant, breakfast Thoddoo, romantic beach dinner Maldives, seafood barbecue Thoddoo, Maldivian food Thoddoo",
        "image": "assets/il75.jpg",
        "hero": {"slides": [('assets/il70.jpg', 'center 50%', 'Seafood platter from our kitchen'), ('assets/il33.jpg', 'center 55%', 'Our dining hall'), ('assets/il38.jpg', 'center 55%', 'Sunset on Thoddoo beach'), ('assets/il19.jpg', 'center 55%', 'Sunset on the west coast')], "h1": "Island <em>flavours</em>", "lead": "Fresh fruit from Thoddoo's farms, reef fish from the morning catch, and dinner on the sand."},
        "parts": ["dining", "contact-cta"],
    },
    {
        "file": "beach-dinner.html",
        "title": "Romantic Beach Dinner on Thoddoo | Honeymoon, Birthday, Proposal",
        "description": "Private candle-lit beach dinners on Thoddoo island, Maldives, styled for honeymoons, birthdays, anniversaries, proposals and family celebrations. Arranged by Thoddoo Island Life.",
        "keywords": "romantic beach dinner Thoddoo, Maldives beach dinner, honeymoon dinner Maldives, birthday beach dinner Thoddoo, proposal dinner Maldives, anniversary dinner Thoddoo",
        "image": "assets/beach-dinner/sunset-canopy.jpg",
        "hero": {"slides": [('assets/beach-dinner/sunset-canopy.jpg', 'center 62%', 'Sunset canopy dinner'), ('assets/beach-dinner/night-canopy.jpg', 'center 55%', 'Candle-lit dinner under the stars'), ('assets/il20.jpg', 'center 55%', 'Evening sky over Thoddoo')], "h1": "Beach dinner <em>under the stars</em>", "lead": "A private table on the sand for honeymoons, birthdays, anniversaries and proposals."},
        "parts": ["beach-dinner", "contact-cta"],
        "faq_schema": True,
    },
    {
        "file": "thoddoo.html",
        "title": "Thoddoo Island & Things to Do | Thoddoo Island Life",
        "description": "Thoddoo, the green side of the Maldives: Vaau Magu (the Wow Road), Masjidhul Aisha, two bikini beaches, turtles on the house reef, fruit farms and sandbank trips, arranged by Thoddoo Island Life.",
        "keywords": "Thoddoo island, things to do in Thoddoo, Vaau Magu, Wow Road Thoddoo, Masjidhul Aisha, Thoddoo bikini beach, Thoddoo snorkelling, Thoddoo turtles, Thoddoo sandbank, Thoddoo farms, North Ari Atoll excursions",
        "image": "assets/island/vaau-magu.jpg",
        "hero": {"slides": [('assets/island/vaau-magu.jpg', 'center 55%', 'Vaau Magu, the Wow Road'), ('assets/island/aisha-mosque.jpg', 'center 45%', 'Masjidhul Aisha, Valhu Magu'), ('assets/unsplash/clear-beach.jpg', 'center 55%', 'Thoddoo bikini beach'), ('assets/il12.jpg', 'center 50%', 'The mosque dome from our rooftop'), ('assets/unsplash/farm-road-aerial.jpg', 'center 50%', 'Fruit farms in the heart of the island')], "h1": "Thoddoo, <em>the green side</em>", "lead": "The Wow Road of palms, fruit farms, two bikini beaches and turtles on the reef."},
        "parts": ["island-intro", "experiences", "contact-cta"],
    },
    {
        "file": "plan.html",
        "title": "Plan Your Trip: How to Get to Thoddoo | Thoddoo Island Life",
        "description": "How to get from Malé airport to Thoddoo: the new 20-minute seaplane, daily shared speedboats or the public ferry, check-in times and answers to common questions about staying at Thoddoo Island Life.",
        "keywords": "how to get to Thoddoo, Male to Thoddoo speedboat, Thoddoo seaplane, Thoddoo ferry, Thoddoo transfer, Thoddoo FAQ",
        "image": "assets/commons/old-boat.jpg",
        "hero": {"slides": [('assets/island/seaplane.jpg', 'center 55%', 'Seaplane to Thoddoo, about 20 minutes'), ('assets/unsplash/speedboat-wake.jpg', 'center 60%', 'Shared speedboat from Malé airport'), ('assets/il47.jpg', 'center 60%', 'Arrive at Thoddoo Island Life'), ('assets/unsplash/island-aerial.jpg', 'center 50%', 'Thoddoo from the air')], "h1": "Plan <em>your trip</em>", "lead": "20 minutes by seaplane or about an hour by speedboat from Malé airport. Send us your flight time and we'll arrange it."},
        "parts": ["travel", "faq", "cta"],
        "faq_schema": True,
    },
    {
        "file": "gallery.html",
        "title": "Photo Gallery | Thoddoo Island Life Guesthouse, Maldives",
        "description": "Photos of Thoddoo Island Life: rooms, garden, food, beach dinners and the beaches, reefs and farms of Thoddoo island.",
        "keywords": "Thoddoo Island Life photos, Thoddoo guesthouse pictures, Thoddoo beach photos",
        "image": "assets/il13.jpg",
        "hero": {"slides": [('assets/il15.jpg', '62% 50%', 'Our entrance'), ('assets/il14.jpg', 'center 55%', 'Garden terrace rooms'), ('assets/il44.jpg', 'center 55%', 'Thoddoo beach'), ('assets/island/aisha-mosque.jpg', 'center 45%', 'Masjidhul Aisha')], "h1": "Gallery", "lead": "Rooms, garden, food and island, as our guests see them."},
        "parts": ["gallery", "cta"],
    },
    {
        "file": "contact.html",
        "title": "Contact & Book Direct | Thoddoo Island Life, Maldives",
        "description": "Contact Thoddoo Island Life on WhatsApp to check availability and book direct. Address: Sabudheleemage, Dhilbahaaru Magu, Thoddoo 09010, Maldives.",
        "keywords": "book Thoddoo guesthouse, Thoddoo Island Life contact, Thoddoo Island Life WhatsApp, Thoddoo Island Life address",
        "image": "assets/il15.jpg",
        "hero": {"slides": [('assets/il15.jpg', '62% 50%', 'Sabudheleemage, Dhilbahaaru Magu'), ('assets/il02.jpg', 'center 55%', 'Our garden'), ('assets/island/aisha-mosque.jpg', 'center 45%', "Masjidhul Aisha, in the village centre"), ('assets/il44.jpg', 'center 55%', "Thoddoo beach, 6 minutes' walk")], "h1": "Contact &amp; <em>book direct</em>", "lead": "Send your dates and we'll reply personally on WhatsApp."},
        "parts": ["about"],
    },
]


EXTRA_PAGES = [
    {
        "file": "privacy.html",
        "title": "Privacy & Cookie Policy | Thoddoo Island Life",
        "description": "How Thoddoo Island Life's website uses cookies, local storage and external content such as Google Maps.",
        "keywords": "Thoddoo Island Life privacy policy",
        "image": "assets/il15.jpg",
        "label": "Privacy",
        "hero": {"slides": [('assets/il02.jpg', 'center 55%', 'Our garden'), ('assets/unsplash/palm-road.jpg', 'center 60%', 'Palm avenue')], "h1": "Privacy &amp; <em>cookies</em>", "lead": "Short and simple: what this website stores and why."},
        "parts": ["privacy"],
    },
    {
        "file": "credits.html",
        "title": "Photo Credits | Thoddoo Island Life",
        "description": "Credits and licences for the Thoddoo island photos used on the Thoddoo Island Life website.",
        "keywords": "Thoddoo photos credits",
        "image": "assets/commons/boat-lagoon.jpg",
        "label": "Photo credits",
        "hero": {"slides": [('assets/unsplash/island-aerial.jpg', 'center 50%', 'Thoddoo from the air'), ('assets/commons/palms-sky.jpg', 'center 50%', 'Coconut palms')], "h1": "Photo <em>credits</em>", "lead": "Thank you to the photographers who share their Thoddoo photos under free licences."},
        "parts": ["credits"],
    },
    {
        "file": "404.html",
        "title": "Page not found | Thoddoo Island Life",
        "description": "This page could not be found.",
        "keywords": "",
        "image": "assets/il15.jpg",
        "label": "Not found",
        "noindex": True,
        "hero": {"slides": [('assets/il19.jpg', 'center 55%', 'Sunset over Thoddoo'), ('assets/island/hero-sandbank.jpg', 'center 50%', 'A sandbank near Thoddoo')], "h1": "Lost <em>at sea?</em>", "lead": "This page doesn't exist. Let's get you back to the island."},
        "parts": ["notfound"],
    },
]


LANGS = ["en", "ru"]
RU_DICT = json.loads((ROOT / "src" / "i18n" / "ru.json").read_text())
RU_META = json.loads((ROOT / "src" / "i18n" / "ru-meta.json").read_text())
MISSING = set()


def url(file, lang="en"):
    base = SITE_URL if lang == "en" else SITE_URL + "ru/"
    return base if file == "index.html" else base + file


def translate(markup, lang):
    """Swap English text nodes and text attributes for their translation."""
    if lang == "en":
        return markup
    table = RU_DICT

    def tr(text):
        key = " ".join(text.split())
        if not key or not re.search(r"[A-Za-z]", key):
            return None
        if key in table:
            return table[key]
        MISSING.add(key)
        return None

    def text_node(m):
        raw = m.group(1)
        new = tr(raw)
        if new is None:
            return m.group(0)
        lead = raw[: len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return ">" + lead + new + trail + "<"

    def attr(m):
        new = tr(m.group(2))
        return m.group(0) if new is None else f'{m.group(1)}="{new}"'

    parts = re.split(r"(<script.*?</script>)", markup, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<]+)<", text_node, parts[i])
        parts[i] = re.sub(r'\b(alt|placeholder|aria-label|title|data-wa-text)="([^"]+)"', attr, parts[i])
    return "".join(parts)


def localise_paths(markup, lang):
    if lang == "en":
        return markup
    for a in ('src="assets/', 'href="assets/', "url('assets/", 'href="css/', 'src="js/',
              'href="site.webmanifest"', 'poster="assets/'):
        markup = markup.replace(a, a.replace("assets/", "../assets/").replace("css/", "../css/")
                                .replace("js/", "../js/").replace("site.webmanifest", "../site.webmanifest"))
    return markup


def hotel_schema():
    amen = ["Free Wi-Fi", "Air conditioning", "Airport shuttle", "Breakfast", "Room service", "Free parking",
            "Garden", "24-hour front desk", "Tour desk", "Bicycle rental", "Snorkelling", "Non-smoking rooms"]
    return {
        "@context": "https://schema.org",
        "@type": "Hotel",
        "@id": SITE_URL + "#hotel",
        "name": NAME,
        "description": "Locally run guesthouse on Thoddoo island, Alif Alif Atoll, Maldives, a 6-minute walk from Thoddoo Beach.",
        "url": SITE_URL,
        "logo": SITE_URL + "assets/logo.png",
        "image": [SITE_URL + "assets/il15.jpg", SITE_URL + "assets/il13.jpg", SITE_URL + "assets/il05.jpg"],
        "address": ADDRESS,
        "checkinTime": "12:00",
        "checkoutTime": "10:30",
        "petsAllowed": False,
        "paymentAccepted": "Cash",
        "availableLanguage": "English",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amen],
        "sameAs": [BOOKING_URL, TRIPADVISOR_URL],
    }


def rooms_schema():
    rooms = [
        ("Deluxe Double Room", "1 king bed or 2 twin beds, private terrace, garden view.", 2, "assets/il80.jpg"),
        ("Deluxe Double or Twin Room with Balcony", "1 queen bed or 2 twin beds, private balcony.", 2, "assets/il63.jpg"),
        ("Deluxe Double or Twin Room", "1 queen bed and 2 twin beds, garden view.", 4, "assets/il09.jpg"),
    ]
    return {
        "@context": "https://schema.org",
        "@graph": [{
            "@type": "HotelRoom",
            "name": n,
            "description": d,
            "image": SITE_URL + img,
            "occupancy": {"@type": "QuantitativeValue", "maxValue": occ},
            "containedInPlace": {"@id": SITE_URL + "#hotel"},
        } for n, d, occ, img in rooms],
    }


def faq_schema(faq_html):
    items = re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", faq_html, re.S)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": html.unescape(q),
            "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub("<.*?>", "", a))},
        } for q, a in items],
    }


def breadcrumb_schema(page, label, lang="en"):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная" if lang == "ru" else "Home", "item": url("index.html", lang)},
            {"@type": "ListItem", "position": 2, "name": label, "item": url(page["file"], lang)},
        ],
    }


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def head(page, lang="en"):
    e = html.escape
    img = SITE_URL + page["image"]
    meta = RU_META.get(page["file"], page) if lang == "ru" else page
    verify = f'\n<meta name="google-site-verification" content="{e(GOOGLE_SITE_VERIFICATION)}">' if GOOGLE_SITE_VERIFICATION else ""
    pre = page["hero"]["slides"][0][0] if "hero" in page else ("assets/hero-slow-poster.jpg" if page["file"] == "index.html" else "")
    preload = f'\n<link rel="preload" as="image" href="{pre}" fetchpriority="high">' if pre else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(meta['title'])}</title>
<meta name="description" content="{e(meta['description'])}">
<meta name="keywords" content="{e(meta['keywords'])}">
<meta name="robots" content="{'noindex,follow' if page.get('noindex') else 'index,follow,max-image-preview:large'}">
<meta name="author" content="{NAME}">
<link rel="canonical" href="{url(page['file'], lang)}">
<link rel="alternate" hreflang="en" href="{url(page['file'])}">
<link rel="alternate" hreflang="ru" href="{url(page['file'], 'ru')}">
<link rel="alternate" hreflang="x-default" href="{url(page['file'])}">{verify}{preload}
<meta name="theme-color" content="#143a27">
<meta name="geo.region" content="MV-02">
<meta name="geo.placename" content="Thoddoo, Alif Alif Atoll, Maldives">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_GB'}">
<meta property="og:locale:alternate" content="{'en_GB' if lang == 'ru' else 'ru_RU'}">
<meta property="og:title" content="{e(meta['title'])}">
<meta property="og:description" content="{e(meta['description'])}">
<meta property="og:url" content="{url(page['file'], lang)}">
<meta property="og:image" content="{img}">
<meta property="og:image:alt" content="{NAME}, guesthouse on Thoddoo island, Maldives">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(meta['title'])}">
<meta name="twitter:description" content="{e(meta['description'])}">
<meta name="twitter:image" content="{img}">
<link rel="icon" href="assets/logo-180.png">
<link rel="apple-touch-icon" href="assets/logo-180.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
"""


def header(page, lang="en"):
    ru_nav = {"thoddoo.html": "Тодду", "beach-dinner.html": "Ужины на пляже", "plan.html": "Как добраться"}
    links = "\n".join(
        f'      <li><a href="{f}"{" class=\"active\" aria-current=\"page\"" if f == page["file"] else ""}>{ru_nav.get(f, label) if lang == "ru" else label}</a></li>'
        for f, label in NAV
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header" id="top">
  <div class="topbar">
    <span><i class="ic ic-clock"></i><span class="long">Maldives time</span><span class="short">Maldives</span> <b data-mvt>--:--</b> MVT</span>
    <span class="sep"></span>
    <span><i class="ic ic-wave"></i><span class="long">6-minute walk to the bikini beach</span><span class="short">6 min to the beach</span></span>
    <span class="sep hide-sm"></span>
    <span class="hide-sm"><i class="ic ic-boat"></i>Harbour pick-up arranged</span>
    <span class="sep hide-md"></span>
    <span class="hide-md"><i class="ic ic-tag"></i>Rated 9.0 on Booking.com</span>
  </div>
  <div class="nav-wrap">
  <nav class="nav" aria-label="Main">
    <a class="brand" href="index.html" aria-label="{NAME}, home">
      <img class="brand-mark" src="assets/logo-180.png" alt="" width="52" height="52">
      <span class="brand-text"><small>Thoddoo</small>Island Life</span>
    </a>
    <ul class="nav-links" id="navLinks">
{links}
    </ul>
    <div class="lang-switch" aria-label="Language">
      <a href="{'../' if lang == 'ru' else ''}{page['file']}" hreflang="en" lang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a>
      <a href="{'' if lang == 'ru' else 'ru/'}{page['file']}" hreflang="ru" lang="ru"{' aria-current="true"' if lang == 'ru' else ''}>RU</a>
    </div>
    <a class="btn btn-dark nav-cta" href="contact.html#book">Book direct</a>
    <button class="menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks">
      <span></span><span></span><span></span>
    </button>
  </nav>
  </div>
</header>
"""


def page_hero(page, label):
    """Banner with breadcrumb and a slow cross-fading slideshow (guesthouse + island photos)."""
    h = page["hero"]
    slides = "".join(
        f'<div class="ph-slide{" on" if i == 0 else ""}" style="background-image:url(\'{img}\');background-position:{pos}" data-cap="{html.escape(cap)}"></div>'
        for i, (img, pos, cap) in enumerate(h["slides"]))
    on = ' class="on"'
    dots = "".join(f'<button type="button"{on if i == 0 else ""} aria-label="Photo {i + 1}"></button>' for i in range(len(h["slides"])))
    return f"""<section class="page-hero">
  <div class="ph-slides" aria-hidden="true">{slides}</div>
  <div class="container">
    <div>
      <ol class="crumbs" aria-label="Breadcrumb"><li><a href="index.html">Home</a></li><li aria-current="page">{label}</li></ol>
      <h1>{h['h1']}</h1>
      <p>{h['lead']}</p>
    </div>
    <div class="ph-meta"><span class="ph-cap">{html.escape(h['slides'][0][2])}</span><div class="ph-dots">{dots}</div></div>
  </div>
</section>
"""


FOOTER = f"""<footer class="footer">
  <div class="container foot-grid">
    <div>
      <a class="brand light" href="index.html"><img class="brand-mark" src="assets/logo-180.png" alt="" width="64" height="64"><span class="brand-text"><small>Thoddoo</small>Island Life</span></a>
      <p>Experience the local life. A locally run guesthouse on the garden island of Thoddoo, Maldives.</p>
    </div>
    <div>
      <h4>Explore</h4>
      <a href="rooms.html">Rooms</a><a href="dining.html">Dining</a><a href="thoddoo.html">Thoddoo island</a><a href="gallery.html">Gallery</a>
    </div>
    <div>
      <h4>Plan</h4>
      <a href="plan.html">Getting here</a><a href="plan.html#faq">FAQ</a><a href="rooms.html#house-rules">House rules</a><a href="contact.html#book">Book direct</a>
    </div>
    <div>
      <h4>Contact</h4>
      <p>Sabudheleemage, Dhilbahaaru Magu<br>Thoddoo 09010, Maldives</p>
      <a href="#" data-wa>WhatsApp</a>
      <a href="{BOOKING_URL}" target="_blank" rel="noopener">Booking.com</a>
      <a href="{TRIPADVISOR_URL}" target="_blank" rel="noopener">Tripadvisor</a>
    </div>
  </div>
  <p class="copy container">© <span id="year"></span> {NAME} · Thoddoo, Alif Alif Atoll, Maldives · Island photos: Velaa Getaways, Unsplash and Wikimedia Commons photographers, <a href="credits.html">photo credits</a> · <a href="privacy.html">Privacy</a></p>
</footer>

<a class="wa-float" href="#" data-wa aria-label="Chat with us on WhatsApp"><i class="ic ic-wa"></i></a>
<div class="mobile-bar">
  <a href="#" data-wa class="mb-wa"><i class="ic ic-wa"></i>WhatsApp</a>
  <a href="contact.html#book" class="mb-book">Book direct</a>
</div>

<div class="lightbox" id="lightbox" hidden>
  <button class="lb-close" aria-label="Close">×</button>
  <button class="lb-prev" aria-label="Previous photo">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" aria-label="Next photo">›</button>
</div>

<div class="popup" id="popup" hidden role="dialog" aria-modal="true" aria-labelledby="popupTitle">
  <div class="popup-card">
    <button class="lb-close dark" aria-label="Close">×</button>
    <img src="assets/il04.jpg" alt="Bright deluxe room with a king bed and garden window" loading="lazy">
    <div>
      <p class="eyebrow">Best rate guaranteed</p>
      <h3 id="popupTitle">Book direct <em>&amp; save</em></h3>
      <p>Book with us directly on WhatsApp and get a better price than on booking websites. Same room, better rate, and we plan your transfer for free.</p>
      <a class="btn btn-dark" href="#" data-wa data-wa-text="Hello Thoddoo Island Life! I would like to book direct and get your best rate.">Book on WhatsApp</a>
      <button class="btn-link later">Maybe later</button>
    </div>
  </div>
</div>

<div class="cookies" id="cookies" hidden role="dialog" aria-labelledby="cookieTitle">
  <h4 id="cookieTitle">Cookies &amp; privacy</h4>
  <p>We use your browser's storage to remember your choices, and load Google Maps and Google Fonts. Accepting lets us show the island map. Declining keeps external content off.</p>
  <div class="cookie-actions">
    <button class="btn btn-dark" data-consent="all">Accept</button>
    <button class="btn btn-outline" data-consent="essential">Decline</button>
  </div>
  <a href="privacy.html">Privacy &amp; cookie policy</a>
</div>

<script src="js/main.js"></script>
</body>
</html>
"""


def write_credits_part():
    credits = json.loads((ROOT / "assets" / "unsplash" / "credits.json").read_text()) + \
        json.loads((ROOT / "assets" / "commons" / "credits.json").read_text())
    lic_url = {"CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
               "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
               "Unsplash License": "https://unsplash.com/license"}
    rows = "\n".join(
        f'      <li><img src="{c["file"]}" alt="" loading="lazy"><div><strong>{html.escape(c["title"].rsplit(".", 1)[0])}</strong>'
        f'<span>Photo: {html.escape(c["artist"])} · <a href="{lic_url.get(c["license"], "https://creativecommons.org/licenses/")}" target="_blank" rel="noopener license">{c["license"]}</a>'
        f' · <a href="{c["source"]}" target="_blank" rel="noopener">Source</a></span><small>Resized and cropped for this website.</small></div></li>'
        for c in credits)
    (PARTS / "credits.html").write_text(f"""<section class="section">
  <div class="container narrow reveal">
    <p>All photos of the guesthouse, its rooms and its food belong to {NAME}. Photos of Masjidhul Aisha, Vaau Magu, the reef, the farms and the seaplane are courtesy of our partner
    <a href="https://www.velaagetaways.com/" target="_blank" rel="noopener">Velaa Getaways</a>, Thoddoo. The photos listed below come from <a href="https://unsplash.com/" target="_blank" rel="noopener">Unsplash</a> (free to use) and
    <a href="https://commons.wikimedia.org/" target="_blank" rel="noopener">Wikimedia Commons</a> (Creative Commons licences, which allow use with credit to the photographer).</p>
    <ul class="credits">
{rows}
    </ul>
  </div>
</section>
""")


def build():
    write_credits_part()
    labels = dict(NAV)
    (ROOT / "ru").mkdir(exist_ok=True)
    for lang in LANGS:
        for page in PAGES + EXTRA_PAGES:
            label = page.get("label") or labels[page["file"]]
            body = "\n\n".join((PARTS / f"{p}.html").read_text().strip() for p in page["parts"])
            chrome = header(page) + '\n<main id="main">\n' + (page_hero(page, label) + "\n" if "hero" in page else "")
            html_body = translate(header(page, lang), lang) + translate('\n<main id="main">\n' + (page_hero(page, label) + "\n" if "hero" in page else "") + body + "\n</main>\n\n" + FOOTER, lang)
            if lang == "ru":
                label = translate(f">{label}<", lang)[1:-1]
            schemas = [hotel_schema()]
            if page["file"] not in ("index.html", "404.html"):
                schemas.append(breadcrumb_schema(page, label, lang))
            if page["file"] == "rooms.html":
                schemas.append(rooms_schema())
            if page.get("faq_schema"):
                schemas.append(faq_schema(translate(body, lang)))
            out = head(page, lang) + "\n".join(ld(x) for x in schemas) + "\n</head>\n<body" + (f' data-ga="{GA4_ID}"' if GA4_ID else "") + ">\n" + html_body
            out = localise_paths(out, lang)
            dest = ROOT / page["file"] if lang == "en" else ROOT / "ru" / page["file"]
            dest.write_text(out)
        print("wrote", lang, "pages")
    if MISSING:
        (ROOT / "src" / "i18n" / "missing-ru.txt").write_text("\n".join(sorted(MISSING)) + "\n")
        print("untranslated:", len(MISSING), "-> src/i18n/missing-ru.txt")

    today = date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES + [p for p in EXTRA_PAGES if not p.get("noindex")]:
        pri = "1.0" if page["file"] == "index.html" else "0.8"
        text = (ROOT / page["file"]).read_text()
        imgs = list(dict.fromkeys(re.findall(r'src="(assets/[^"]+\.jpg)"', text)))[:20]
        img_xml = "".join(f"<image:image><image:loc>{SITE_URL}{i}</image:loc></image:image>" for i in imgs)
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(page["file"], l)}"/>' for l in LANGS)
        for l in LANGS:
            sm.append(f"  <url><loc>{url(page['file'], l)}</loc>{alts}<lastmod>{today}</lastmod><priority>{pri}</priority>{img_xml}</url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    (ROOT / "site.webmanifest").write_text(json.dumps({
        "name": NAME, "short_name": "Island Life", "start_url": "index.html", "display": "standalone",
        "background_color": "#f8f5ec", "theme_color": "#1f4d2b",
        "icons": [{"src": "assets/logo-180.png", "sizes": "180x180", "type": "image/png"},
                  {"src": "assets/logo.png", "sizes": "393x393", "type": "image/png"}],
    }, indent=2) + "\n")
    print("wrote sitemap.xml, robots.txt, site.webmanifest")


if __name__ == "__main__":
    build()
