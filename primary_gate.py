#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Primary-link gate: the link must open the thing itself, not coverage of it.

Wired into validate.py. Two failure modes are checked per link:
  * the host is a news, review, deals or analytics domain;
  * the host is fine but the URL resolves into an article on it.
And the added-value block must carry at least two real pairs and must not
restate the excerpt.
"""
import json, os, re, socket, time, subprocess, urllib.error, urllib.parse, urllib.request
from notes import note_records_obstacle, missing as note_missing, publisher_outage

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

# Domains that publish coverage, reviews, deal write-ups or dashboards: a
# primary link may never point here, because the object is the album, app,
# product, file or page itself.
NEWS_DOMAINS = {
    # Egyptian press
    "almasryalyoum.com", "youm7.com", "cairo24.com", "masrawy.com",
    "egypttelegraph.com", "almasraf.news", "arqam.news", "en.arqam.news",
    # regional and international press
    "arabic.euronews.com", "euronews.com", "ajel.sa", "alsaudiday.com",
    "arageek.com", "ictbusiness.org", "enterpriseam.com", "fintechgate.net",
    "aistackcrunch.com", "androidauthority.com", "windowscentral.com",
    # review magazines
    "rollingstone.com", "pitchfork.com", "musiques.live",
    # deals and coupon blogs
    "wowdeals.me",
    # trend dashboards: a source for the numbers, not the object
    "virlo.ai",
}

# An official publisher of the object itself (a rate table, a price bulletin,
# a regulator notice) is the object, not coverage of it.
OBJECT_HOST_ALLOW = {
    "cbe.org.eg", "sfda.gov.sa", "agriprice.gov.eg", "capmas.gov.eg",
    # scholarly publishers: the paper is the object, and its URL says /articles/
    "nature.com", "science.org", "nejm.org", "thelancet.com", "arxiv.org",
    "pubmed.ncbi.nlm.nih.gov", "ncbi.nlm.nih.gov",
    # vendor help centres: the help article is the object
    "support.claude.com", "support.microsoft.com", "support.apple.com",
    "help.openai.com", "docs.github.com",
}

# Pages on an otherwise-news host that publish the object itself: a live price
# table or a catalog, not coverage.
OBJECT_PATHS = {
    "almasraf.news": (r"^/(gold_prices|currency_prices)/",),
    "wowdeals.me": (r"^/[a-z]{2}/[^/]+/(catalogs?|offers?)/",),
}

# Article shapes caught even on an allowed host, so a clean domain cannot hide
# a redirect into coverage. Bare numeric ids are not matched: object pages use
# them too (album and package ids).
ARTICLE_PATH = re.compile(
    r"(/news/|/news-|/story/|/stories/|/article/|/articles/|/blog/|/reviews?/|"
    r"/press-release|/press-releases/|/media-center/|/media-centre/|"
    r"/newsroom/|/20\d\d/\d\d/\d)", re.I)

# A blocked_note must name the obstacle, not say that no link was found.
WEAK_NOTE = re.compile(
    r"(لم أجد|لا يوجد|لم يتم العثور|تعذر العثور|not found|no link|no url|n/a)", re.I)

_CACHE = {}


def host(u):
    try:
        h = urllib.parse.urlparse(u).netloc.lower()
    except Exception:
        return ""
    return h[4:] if h.startswith("www.") else h


def _matches(h, domains):
    return bool(h) and (h in domains or any(h.endswith("." + d) for d in domains))


def _object_path(u):
    h = host(u)
    path = urllib.parse.urlparse(u).path or ""
    for dom, pats in OBJECT_PATHS.items():
        if h == dom or h.endswith("." + dom):
            if any(re.search(p, path, re.I) for p in pats):
                return True
    return False


def is_news(u):
    h = host(u)
    if _matches(h, OBJECT_HOST_ALLOW) or _object_path(u):
        return False
    return _matches(h, NEWS_DOMAINS)


_IPV4_ONLY = [False]


def _force_ipv4():
    """Some hosts here blackhole IPv6: the first attempt stalls until timeout while
    the IPv4 address answers in under a second. Retry once over IPv4 only."""
    if _IPV4_ONLY[0]:
        return
    _IPV4_ONLY[0] = True
    orig = socket.getaddrinfo

    def ipv4(host, port, family=0, type=0, proto=0, flags=0):
        try:
            return orig(host, port, socket.AF_INET, type, proto, flags)
        except Exception:
            return orig(host, port, family, type, proto, flags)

    socket.getaddrinfo = ipv4


def _curl(u):
    """Second client for hosts that refuse urllib: same rule, different transport."""
    try:
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{url_effective}",
                            "-m", "20", "-L", "-A", UA, u],
                           capture_output=True, text=True, timeout=30)
        parts = r.stdout.strip().split(" ", 1)
        code = int(parts[0]) if parts and parts[0].isdigit() else 0
        final = parts[1] if len(parts) > 1 else u
        return (200 <= code < 400, code, final)
    except Exception:
        return (False, 0, u)


RETRY_CODES = (429,)


def _resolve(u):
    if u in _CACHE:
        return _CACHE[u]
    out = (False, 0, u)
    for attempt in (0, 1):
        req = urllib.request.Request(u, headers={"User-Agent": UA,
                                                 "Accept-Language": "ar,en;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                out = (True, r.status, r.geturl())
                break
        except urllib.error.HTTPError as e:
            out = (False, e.code, u)
            break
        except Exception:
            out = (False, 0, u)
            if attempt == 0:
                _force_ipv4()
    if not out[0] and out[1] == 0:
        out = _curl(u)
    tries = 0
    while not out[0] and out[1] in RETRY_CODES and tries < 3:
        tries += 1
        time.sleep(2 * tries)
        out = _curl(u)
    _CACHE[u] = out
    return out


ARCHIVE_EXCEPTION = 'archive_exception'


def _archival_exception(entry):
    """An old item whose source vanished: accepted only with a recorded reason and our own
    dated screenshot of the page taken while it was live."""
    ex = (entry or {}).get(ARCHIVE_EXCEPTION)
    if not isinstance(ex, dict):
        return None
    reason = str(ex.get('reason') or '').strip()
    ev = str(ex.get('evidence') or '').strip()
    if len(reason) < 40 or not ev or not os.path.exists(ev):
        return None
    return reason


def check_link(url, entry, ref):
    """Errors for one primary entry. The https rule stays in validate.py."""
    errs = []
    if is_news(url):
        errs.append(f"{ref}: primary points at a news domain ({host(url)}) {url}")
        return errs
    ok, code, final = _resolve(url)
    note = str((entry or {}).get("blocked_note") or "").strip()
    if not ok:
        # a publisher that is down site-wide is not a dead link of ours; the exception
        # is per host, carries a browser check, and expires on review_by
        out = publisher_outage(url, code)
        if out and not out.get("expired"):
            print(f"PUBLISHER OUTAGE: {ref}: {host(url)} answered {code}; excused until {out.get('review_by')}")
            return errs
        if out and out.get("expired"):
            errs.append(f"{ref}: publisher outage exception for {host(url)} expired on {out.get('review_by')}: {url}")
            return errs
        if code in (403, 406, 429, 999) or code == 0:
            if not note:
                errs.append(f"{ref}: primary does not resolve ({code}) and has no blocked_note: {url}")
            elif len(note) < 15 or WEAK_NOTE.search(note):
                errs.append(f"{ref}: blocked_note does not name the obstacle: {note!r}")
            elif not note_records_obstacle(note):
                errs.append(f"{ref}: blocked_note missing {', '.join(note_missing(note))}: {note!r}")
        else:
            arch = _archival_exception(entry) if code in (404, 410) else None
            if arch:
                print(f"ARCHIVAL EXCEPTION: {ref}: source gone ({code}), evidence kept: {arch[:80]}")
            else:
                errs.append(f"{ref}: primary does not resolve ({code}) {url}")
        return errs
    if is_news(final):
        errs.append(f"{ref}: primary redirects to a news domain ({host(final)}) {final}")
    elif ARTICLE_PATH.search(urllib.parse.urlparse(final).path or "") and not _matches(host(final), OBJECT_HOST_ALLOW) and not _object_path(final):
        errs.append(f"{ref}: primary lands on an article page ({final})")
    return errs


def check_news(it, ref):
    """News section: real entries or an honest note, credited images, and no
    outlet that also sits in primary."""
    errs = []
    nl = it.get("news") or []
    note = str(it.get("news_note") or "").strip()
    if not isinstance(nl, list):
        return [f"{ref}: news must be a list"]
    if not nl:
        if len(note) < 20:
            errs.append(f"{ref}: empty news section without an explanatory news_note")
        return errs
    if note:
        errs.append(f"{ref}: has both news items and a news_note")
    def norm_url(u):
        u = str(u or "").split("#")[0].rstrip("/")
        return u[4:] if u.startswith("www.") else u
    prim_urls = {norm_url(e.get("url")) for e in (it.get("primary") or [])}
    for i, n in enumerate(nl):
        n = n or {}
        for k in ("outlet", "headline", "url", "date", "summary"):
            if not str(n.get(k) or "").strip():
                errs.append(f"{ref}: news[{i}] missing {k}")
        if len(str(n.get("summary") or "").strip()) < 40:
            errs.append(f"{ref}: news[{i}] summary too short")
        # The same page may not sit in primary and in the news section at once.
        # The same publisher on a different page is allowed: a vendor's own
        # product page is the object, and its own announcement is coverage.
        nu = norm_url(n.get("url"))
        if nu and any(nu == pu or nu.split("?")[0] == pu.split("?")[0] for pu in prim_urls if pu):
            errs.append(f"{ref}: news[{i}] is the same page as a primary link ({nu})")
        im = n.get("image") or {}
        if im:
            for k in ("file", "source_url", "credit", "alt"):
                if not str(im.get(k) or "").strip():
                    errs.append(f"{ref}: news[{i}] image missing {k}")
            credit = _norm(im.get("credit"))
            outlet_tokens = [t for t in _norm(n.get("outlet")).split() if len(t) >= 4]
            if credit and outlet_tokens and not any(t in credit for t in outlet_tokens):
                errs.append(f"{ref}: news[{i}] image credit does not name the card's outlet "
                            f"({n.get('outlet')}): {im.get('credit')!r}")
    return errs


def _norm(s):
    s = re.sub(r"[\u064B-\u0652]", "", str(s or ""))
    s = re.sub(r"[^\w\u0600-\u06FF ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def check_value(it, ref):
    errs = []
    val = it.get("value") or []
    if len(val) < 2:
        errs.append(f"{ref}: added-value block has fewer than 2 pairs")
    ex = _norm(it.get("excerpt"))
    for v in val:
        nv = _norm((v or {}).get("v"))
        if not nv or not ex:
            continue
        if nv == ex:
            errs.append(f"{ref}: added-value row restates the excerpt")
            continue
        a, b = set(nv.split()), set(ex.split())
        if a and len(a & b) / len(a) > 0.8:
            errs.append(f"{ref}: added-value row restates the excerpt ({nv[:40]}…)")
    return errs
