# LAMIA ATELIER

A fictional Cairo dress house, built as a design demonstration: 56 made-to-order dresses
across eight occasions, in English and Arabic (full RTL), light and dark, no build step
and no external services.

Live: https://rosie-builds.github.io/lamia-atelier/

## What is in here

- `index.html`, `shop.html`, `collection/<occasion>.html`, `product/<slug>.html` — the store
- `cart.html`, `checkout.html`, `orders.html`, `wishlist.html` — bag and a demonstration checkout
  that issues a `LAM-XXXXXX` reference and stores it in the browser only
- `atelier.html`, `journal.html`, `journal/<slug>.html`, `appointments.html`, `contact.html`,
  `faq.html`, `size-guide.html`, `legal.html` — the house pages
- `admin.html` — a workroom board (passcode `studio-lamia`) over the same local data
- `404.html`

## Build

Content lives in Python: `catalog.py` (the 56 dresses, bilingual), `content.py` (journal,
FAQ, size chart), `layout.py` (shell, header, footer, cards), `build.py` and
`build_static.py` (pages). Regenerate every page with:

```
python3 main.py
```

`vercel.json` sets `cleanUrls`, so `/shop` serves `shop.html` in production. For local
checks use the `.html` paths, e.g. `python3 -m http.server 8765` then `/shop.html`.

## Behaviour

Vanilla JavaScript, no framework. Bag, wishlist, orders and appointments live in
`localStorage`; the studio reads the same keys. Filters, sorting and search run client
side over the rendered cards. Theme and language persist per browser.

## Photography

56 photographs, licensed from Pexels and used under the Pexels License. They live in
`assets/img/products/` as 900 px and 450 px webp (cropped 4:5), not hotlinked. Every
photographer and source is listed on `/credits` and in `stock/credits.json`; the footer
and `/legal` link to that page. No AI-generated imagery is used.

## Notes on the fiction

LAMIA ATELIER is not a real brand. Prices, addresses, telephone numbers and policies are
illustrative, nothing can be purchased, and the footer and `/legal` say so on every page.
