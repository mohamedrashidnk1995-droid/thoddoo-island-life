# Thoddoo Island Life

Website for Thoddoo Island Life guesthouse, Thoddoo, Maldives.

A single-page site (plain HTML, CSS and JavaScript, no build step) that works on desktop and phones.

## Files

- `index.html`: the page content
- `css/style.css`: the design (colours taken from the logo are at the top)
- `js/main.js`: menu, photo galleries, reviews slider and the WhatsApp booking form
- `assets/`: logo, photos and videos

## Before going live

1. Open `js/main.js` and set `WHATSAPP_NUMBER` to the guesthouse number, digits only with country code (for example `9607771234`). Until then, the booking buttons open the Booking.com page.
2. Check that the room photos are in the right rooms (the `ROOM_SETS` list in `js/main.js`).

## Preview locally

Open `index.html` in a browser, or run `python3 -m http.server` in this folder and visit http://localhost:8000.

## Publishing

The site can go on any static host. For GitHub Pages: Settings → Pages → deploy from the `main` branch, root folder.
