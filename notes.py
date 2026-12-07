"""One rule for access notes: a blocked_note must record the obstacle.

The note has to carry the HTTP code, the host, the date and time of the browser
check, and a statement that the page rendered in a real browser (or, plainly,
that it did not). 404, 410 and every 5xx are never excused by a note at all -
the callers keep that whitelist themselves.
"""
import re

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
