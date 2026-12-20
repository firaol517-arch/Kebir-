# Kebir Noble Menswear — 3D collection

A drag-to-explore 3D collection of suits: tap a look to see the jacket, trousers, shirt, tie and accessories with prices, and add items to a bag. One static page, no server.

## Publish on GitHub Pages
1. Create an empty repo on GitHub (for example `kebir-3d-store`).
2. In this folder run:
   ```
   git remote add origin https://github.com/<your-user>/kebir-3d-store.git
   git push -u origin main
   ```
3. GitHub: Settings → Pages → Source "Deploy from a branch" → `main` / root. The site appears at `https://<your-user>.github.io/kebir-3d-store/`.

## Edit products
Edit `products.json` (look names, items, prices; `spot` = where a price tag sits on the photo, fractions from the left and from the bottom), put cutout photos in `images/`, then rebuild:
```
pip install pillow
python3 tools/build_site.py products.json --out index.html
```
New photos: `tools/cutout.py` (needs `pip install "rembg[cpu]"`) then `tools/clean_cutouts.py`.

## Before you go public
- **Prices are placeholders** (all looks use the same demo prices). Replace them with Kebir's real prices.
- Look and item names were written from the photos; check them.
- Add a real contact (phone / Telegram / TikTok) for ordering; the bag is a demo and does not send orders.
- three.js loads from cdnjs and fonts from Google Fonts, so visitors need internet access.

## Update: shop-the-look interactions
- Numbered pins; tap a pin to see the piece, tap again to add/remove it from the bag.
- "In this look" side list with a crop thumbnail per piece.
- Rack focus: other figures blur and fade when a look is open.
- Mouse / phone-tilt parallax (off when reduced motion is set).
- Edit `assets/template.html`, then run `python3 tools/build_site.py products.json --out index.html`.
- Prices are still placeholders.
- Timeline bar with one segment per look, prev/next arrows and ← → keys.
- Receipt shows the struck-through subtotal next to the bundle total.
- Four layouts: RING, LINE (front figure large, blurred neighbours, morph while moving), QUEUE (even row), GRID. Phones start in LINE; swipe to change look.
- Visual style: clean white stage, light sans type, white pins with soft shadow, rounded white label pills, thin solid lines (accent in `products.json` is now black; change `accent` / `background_edge` to restyle).
