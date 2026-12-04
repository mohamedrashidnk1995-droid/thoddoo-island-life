# Thoddoo Island Life

Website for Thoddoo Island Life guesthouse, Thoddoo, Maldives. Plain HTML, CSS and JavaScript; works on desktop and phones.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| Rooms (3 room types, house rules) | `rooms.html` |
| Dining and beach dinners | `dining.html` |
| Thoddoo island and things to do | `thoddoo.html` |
| Plan your trip (transfers, FAQ) | `plan.html` |
| Gallery | `gallery.html` |
| Contact and booking form | `contact.html` |
| Privacy and cookies | `privacy.html` |
| Not found | `404.html` |

## How to edit

The pages are generated. Don't edit the root `.html` files directly:

1. Change the content in `src/parts/*.html` (one file per section), or page titles and descriptions in `src/build.py`.
2. Run `python3 src/build.py`. It rewrites all pages plus `sitemap.xml`, `robots.txt` and `site.webmanifest`.

Design is in `css/style.css`; behaviour (galleries, booking form, cookie notice, popup) is in `js/main.js`.

## Settings to fill in before going live

| Setting | Where | What |
| --- | --- | --- |
| `WHATSAPP_NUMBER` | `js/main.js` | Digits with country code, e.g. `9607771234`. Until set, booking buttons open Booking.com. |
| `SITE_URL` | `src/build.py` | The live address, with trailing slash. Used for SEO links and the sitemap. Rebuild after changing. |
| `GOOGLE_SITE_VERIFICATION` | `src/build.py` | Code from Google Search Console's "HTML tag" method. Rebuild after changing. |
| `GA4_ID` | `src/build.py` | Optional Google Analytics 4 ID (`G-...`). Loads only after cookie consent. Rebuild after changing. |
| `POPUP_DELAY_MS` | `js/main.js` | How long before the "book direct" popup appears (default 6 seconds). |

## Search engine setup (Google Search Console)

1. Publish the site (GitHub Pages: Settings → Pages → deploy from `main`, root folder), or point a domain at it.
2. In Search Console, add the site, verify it (HTML tag above, or DNS for a domain), then submit `sitemap.xml`.
3. Use "URL inspection" → "Request indexing" for the home page and rooms page.

Already built in: unique title and description per page, canonical links, Open Graph and Twitter previews, Hotel / HotelRoom / FAQPage / BreadcrumbList structured data, an image sitemap, robots.txt, descriptive image alt text, lazy-loaded images, a preloaded hero image and a mobile-first layout.

Biggest wins outside the website:

- **Google Business Profile**: create or claim the guesthouse listing and add this website as the link. This drives most "guesthouse in Thoddoo" map searches.
- **Google Hotel Center "free booking links"**: lets the official website appear next to Booking.com in Google hotel prices.
- Link the website from the Instagram and Facebook profiles and the Booking.com / Tripadvisor listings where allowed.
- Ask happy guests for Google reviews.

## Booking tracking

With `GA4_ID` set, these events are sent: `whatsapp_click`, `generate_lead` (booking form sent), `check_availability` (home page form) and `view_promotion` (popup shown). Mark `generate_lead` as a key event in GA4.

## Preview locally

Run `python3 -m http.server` in this folder and open http://localhost:8000.

## Russian version (`/ru/`)

Every page is also built in Russian under `ru/`, with an EN | RU switch in the header, `hreflang` links on both versions and both languages in `sitemap.xml`.

- Translations: `src/i18n/ru.json` (English text → Russian). Page titles and descriptions: `src/i18n/ru-meta.json`.
- After editing any English text in `src/parts/`, run `python3 src/build.py`. Any new text without a Russian translation is listed in `src/i18n/missing-ru.txt`. Add it to `ru.json` and build again. Names such as "Thoddoo Island Life", "WhatsApp" and the photo credits are left in English on purpose.
- WhatsApp booking messages from the Russian pages stay in English (so the staff can read them) and end with "Guest language: Russian".
