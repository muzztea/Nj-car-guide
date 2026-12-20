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
    "nj-used-car-lemon-law",
    "nissan-altima-2013-2018",
    "extended-warranty-used-car-worth-it",
    "jeep-wrangler-unlimited-jk",
    "bmw-x5-f15-2014-2018",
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
