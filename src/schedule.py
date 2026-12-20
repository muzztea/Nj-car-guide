"""Publish dates. A post goes live on the first build on or after its date.

Launch set goes out now; the rest publish every two weeks (Sundays) through 2027.
To add a post: write it in queue.py (or guides.py / cars.py) and add its slug here.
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
# In publishing order, one every 14 days starting Jan 3, 2027.
QUEUE = [
    "nj-used-car-lemon-law",                    # Jan 3, 2027
    "nissan-altima-2013-2018",
    "tax-refund-car-buying-tips",               # tax refund season
    "extended-warranty-used-car-worth-it",
    "trading-in-your-car-nj",
    "jeep-wrangler-unlimited-jk",               # spring, top-off season
    "how-to-negotiate-used-car-price",
    "bmw-x5-f15-2014-2018",
    "how-to-read-a-vehicle-history-report",
    "toyota-corolla-2014-2019",
    "how-much-car-can-i-afford",
    "lincoln-mkz-2013-2016",
    "private-seller-vs-dealer-nj",
    "honda-accord-2013-2017",
    "gap-insurance-explained",
    "honda-cr-v-2012-2016",
    "first-car-no-credit-history",
    "how-to-spot-a-flood-damaged-car",          # hurricane season
    "bmw-3-series-f30-2012-2018",
    "nj-car-inspection-guide",
    "ford-ecosport-2018-2022",
    "after-you-buy-registration-temp-tags-nj",
    "winter-car-care-new-jersey",               # November
    "buying-a-used-hybrid",
    "car-loan-terms-glossary",
    "first-car-for-a-teen-driver-nj",           # Dec 19, 2027
]
FIRST_QUEUED = dt.date(2027, 1, 3)

DATES = {s: LAUNCH for s in LAUNCH_SET}
for i, s in enumerate(QUEUE):
    DATES[s] = FIRST_QUEUED + dt.timedelta(days=14 * i)


def extra_posts():
    try:
        from queue_posts import POSTS
    except ImportError:
        return []
    return POSTS
