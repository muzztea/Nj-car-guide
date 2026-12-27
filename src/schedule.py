"""Publish dates. A post goes live on the first daily build on or after its date.

The launch set went out Dec 20, 2026. Queued posts publish three times a week.
To add a post: write it in queue_guides.py or queue_cars.py, then append its slug
to QUEUE below. See src/WRITING.md.
"""
import datetime as dt

LAUNCH = dt.date(2026, 12, 20)
LAUNCH_SET = [
    "bad-credit-car-loans-nj",
    "nj-car-sales-tax-title-registration-fees",
    "used-car-inspection-checklist",
    "best-used-cars-under-10000-nj",
    "toyota-camry-2007-2011",
    "honda-civic-2012-2015",
]
# Publishing order. Each queued post takes the next Monday, Wednesday or Friday
# slot, starting Monday Dec 21, 2026. To add a post, append its slug at the end.
# Target: 150 posts in total by the end of 2027 (TARGET_TOTAL).
QUEUE = [
    "nj-used-car-lemon-law",
    "winter-car-care-new-jersey",
    "nissan-altima-2013-2018",
    "how-much-car-can-i-afford",
    "jeep-wrangler-unlimited-jk",
    "car-loan-terms-glossary",
    "tax-refund-car-buying-tips",
    "toyota-corolla-2014-2019",
    "extended-warranty-used-car-worth-it",
    "trading-in-your-car-nj",
    "bmw-x5-f15-2014-2018",
    "how-to-negotiate-used-car-price",
    "first-car-no-credit-history",
    "honda-accord-2013-2017",
    "how-to-read-a-vehicle-history-report",
    "gap-insurance-explained",
    "lincoln-mkz-2013-2016",
    "private-seller-vs-dealer-nj",
    "nj-car-inspection-guide",
    "honda-cr-v-2012-2016",
    "after-you-buy-registration-temp-tags-nj",
    "buying-a-used-hybrid",
    "bmw-3-series-f30-2012-2018",
    "how-to-spot-a-flood-damaged-car",
    "first-car-for-a-teen-driver-nj",
    "ford-ecosport-2018-2022",
    "suzuki-sx4-2007-2013",
    "nj-car-insurance-requirements",
    "pontiac-solstice-2006-2009",
    "ftc-buyers-guide-window-sticker",
    "toyota-rav4-2013-2018",
    "salvage-rebuilt-title-cars-nj",
]
TARGET_TOTAL = 150
FIRST_SLOT = dt.date(2026, 12, 21)
SLOT_DAYS = (0, 2, 4)  # Monday, Wednesday, Friday


def slots(start):
    d = start
    while True:
        if d.weekday() in SLOT_DAYS:
            yield d
        d += dt.timedelta(days=1)


DATES = {s: LAUNCH for s in LAUNCH_SET}
for s, d in zip(QUEUE, slots(FIRST_SLOT)):
    DATES[s] = d


def extra_posts():
    try:
        from queue_posts import POSTS
    except ImportError:
        return []
    return POSTS
