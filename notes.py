"""One rule for access notes: a blocked_note must record the obstacle.

The note has to carry the HTTP code, the host, the date and time of the browser
check, and a statement that the page rendered in a real browser (or, plainly,
that it did not). 404, 410 and every 5xx are never excused by a note at all -
the callers keep that whitelist themselves.
"""
import datetime
import json
import os
import re
import urllib.parse

CODE = re.compile(r"\b(?:0|403|406|429|999)\b")
HOST = re.compile(r"[a-z0-9][a-z0-9-]*(?:\.[a-z0-9-]+)*\.[a-z]{2,}", re.I)
DATE = re.compile(r"20\d{2}-\d{2}-\d{2}")
TIME = re.compile(r"\d{1,2}:\d{2}")
RENDER = re.compile(r"عُرض|عرض|لم تُعرض|لم تعرض")


def note_records_obstacle(note):
    n = str(note or "")
    return all((CODE.search(n), HOST.search(n), DATE.search(n), TIME.search(n), RENDER.search(n)))


def missing(note):
    n = str(note or "")
    out = []
    if not CODE.search(n): out.append("code")
    if not HOST.search(n): out.append("host")
    if not DATE.search(n): out.append("check date")
    if not TIME.search(n): out.append("check time")
    if not RENDER.search(n): out.append("rendering statement")
    return out


# --- publisher outage exceptions -------------------------------------------------
# A host that is down site-wide (503 Backend is unhealthy, connection refused) is not
# a dead link of ours. An entry here excuses 5xx/code 0 for that host only, until
# review_by: after that date the gate fails again, so a temporary state cannot become
# permanent by silence. Evidence must name the browser check that proved the outage.
OUTAGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'publisher-outages.json')


def _outage_host(u):
    h = (urllib.parse.urlparse(str(u or '')).netloc or '').lower()
    return h[4:] if h.startswith('www.') else h


def publisher_outage(url, code):
    """The outage entry covering this URL and code, or None."""
    try:
        code = int(code)
    except Exception:
        return None
    if not (code == 0 or 500 <= code <= 599):
        return None
    try:
        entries = json.load(open(OUTAGES, encoding='utf-8'))
    except Exception:
        return None
    host = _outage_host(url)
    if not host:
        return None
    today = datetime.date.today().isoformat()
    for e in entries or []:
        want = str((e or {}).get('host') or '').lower()
        if not want:
            continue
        if host == want or host.endswith('.' + want):
            e = dict(e)
            e['expired'] = today > str(e.get('review_by') or '')
            return e
    return None
