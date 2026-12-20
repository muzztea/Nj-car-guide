# Writing new posts for NJ Car Guide

The site is a free resource for people buying used cars in New Jersey, published by
Exoticar Auto Group (exoticarag.com, 82-80 8 Essex St., Paterson, NJ 07501). Its job is
to earn search traffic with genuinely useful articles and send readers to the dealer's
site through natural links. Thin, repetitive or keyword-stuffed posts hurt rankings, so
every post must be worth reading on its own.

## Where posts live

- Guides: append a `G(...)` entry to `QUEUE_GUIDES` in `src/queue_guides.py`.
- Car reviews: append a `C(...)` entry to `QUEUE_CARS` in `src/queue_cars.py`.
- Then append the slug to the end of `QUEUE` in `src/schedule.py`. It takes the next
  Monday/Wednesday/Friday slot automatically. Never reorder or remove slugs that are
  already live (dated today or earlier); that would change published dates.
- Copy the fields of an existing entry exactly. Guides need `icon` (credit, receipt,
  checklist, shield, tag, wrench, calc); car reviews need `kind` (sedan, suv, jeep, coupe),
  `specs`, `good` and `bad`. Pick `bg` from: #1d3a6e #0f6b5c #7a3e9d #9c2a1a #c2410c
  #334155 #3f6212, and vary it from the previous post.

## Content rules

- 450 to 900 words of real substance. Plain English, short paragraphs, `<h2>` sections.
- New Jersey angle where it fits: MVC, NJ law, Paterson, North Jersey roads and weather.
- Favor models and topics that match what a budget used car dealer sells: cars roughly
  $3,000 to $20,000, financing for all credit types, warranties, trade-ins.
- Facts that can change (fees, laws, rates) must be checked against an official source
  on the day you write, and hedged when unsure. Never invent statistics, quotes,
  reviews, prices or testimonials. Do not claim specific inventory is in stock.
- Each post: 1 to 3 internal links to related live or queued posts
  (`../guides/<slug>.html` or `../cars/<slug>.html`), the `{dealer}` placeholder once near
  the end, and a `dealer=(heading, text, [(label, key), ...])` box. Link keys are in
  `layout.D` (inv, u10, u15, u20, o20, reduced, featured, finder, finance, warranty,
  contact, directions). Links to posts not yet live render as plain text until they are.
- Do not repeat a topic that already exists; check every slug and title first.

## Photos

Marawan (the owner) wants photos of cars from the dealer's own site used from time to
time. For a car review, check https://www.exoticarag.com/cars-for-sale-in-Paterson-NJ/used_cars
for a listing of that model; listing photos are on images.autofunds.net and the `alt` text
names the car. Download one main photo, re-save it as JPEG (quality ~82) to
`assets/photos/<slug>.jpg`, and add `"<slug>": ("<slug>.jpg", "<year> <make> <model>")` to
`src/photos.py`. Use only that dealer's own photos, never stock or other sites' images.
Captions must not claim the car is still for sale.

## Before you push

1. `python3 src/check.py` must pass (no broken links, every queued slug written).
2. `python3 src/build.py` to rebuild the live pages for today.
3. Commit to `main` and push. The daily GitHub Action publishes posts on their dates.
