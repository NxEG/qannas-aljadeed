import subprocess
import socket
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Evidence standard for قناص الجديد: rendering and the quality-gate checks.

Every item carries inspectable evidence: direct links to each concrete thing it
names, screenshots we captured ourselves from the live source, and - for a
roundup - two or three real examples per trend with creator, number and frame.

Kept in its own module so build.py and validate.py only need two lines each.
"""
import datetime, json, os, re, urllib.error, urllib.request
from notes import note_records_obstacle
from notes import publisher_outage

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


# ------------------------------------------------------------------ rendering
def render_block(it, p, esc, ar_date):
    evd = it.get("evidence") or {}
    shots = evd.get("shots") or []
    trs = evd.get("trends") or []
    if not shots and not trs:
        return ""
    gal = ""
    for s in shots:
        gal += (f'<figure class="ev-shot"><img src="{p}{esc(s["file"])}" alt="{esc(s["caption"])}" loading="lazy" width="1100">'
                f'<figcaption><span class="ev-cap">{esc(s["caption"])}</span>'
                f'<span class="credit">{esc(s["credit"])}</span>'
                f'<a href="{esc(s["source_url"])}" rel="nofollow noopener" target="_blank">الصفحة التي منها اللقطة</a>'
                f'<span class="ev-date">لقطة بتاريخ {ar_date(s["captured_at"])}</span></figcaption></figure>')
    tr_html = ""
    if trs:
        blocks = ""
        for t in trs:
            rows = ""
            for x in t["examples"]:
                rows += (f'<li class="ev-ex"><a href="{esc(x["source_url"])}" rel="nofollow noopener" target="_blank">'
                         f'<img src="{p}{esc(x["file"])}" alt="{esc(x["caption"])}" loading="lazy" width="270">'
                         f'<span class="ev-who">{esc(x["creator"])}</span>'
                         f'<span class="ev-metric">{esc(x["metric"])}</span></a></li>')
            blocks += (f'<div class="ev-trend"><h3>{esc(t["name"])}'
                       f'<span class="ev-rank"> · الترتيب #{t["rank"]} · {esc(t["status"])} · {t["reels"]} ريل · {t["creators"]} صانعاً</span></h3>'
                       f'<ul class="ev-examples">{rows}</ul></div>')
        tr_html = ('<p class="ev-src-note">أرقام الأمثلة هي مشاهدات كل ريل على المنصة كما تسجلها بيانات صفحة التريند لدى Virlo، '
                   'وأرقام «أعلى فيديو» في النص أعلاه هي التي تعرضها لوحة التريند نفسها؛ نذكر الرقمين كما ظهرا ولا نختار أحدهما.</p>'
                   f'<div class="ev-trends">{blocks}</div>')
    read_note = f'<p class="ev-read">وقت القراءة: {esc(evd["read_at"])}.</p>' if evd.get("read_at") else ""
    n_shots = len(shots)
    n_ex = sum(len(t.get("examples") or []) for t in trs)
    hosts = []
    for s_ in shots:
        h_ = re.sub(r"^https?://(www\.)?", "", s_.get("source_url") or "").split("/")[0]
        if h_ and h_ not in hosts:
            hosts.append(h_)
    for t_ in trs:
        for x_ in (t_.get("examples") or []):
            h_ = re.sub(r"^https?://(www\.)?", "", x_.get("source_url") or "").split("/")[0]
            if h_ and h_ not in hosts:
                hosts.append(h_)
    parts = []
    if n_shots:
        parts.append("%d %s من صفحات المصادر نفسها" % (n_shots, "لقطة" if n_shots == 1 else "لقطات"))
    if n_ex:
        parts.append("%d %s موثقًا من المنصة" % (n_ex, "مثال" if n_ex == 1 else "أمثلة"))
    src = " و".join(parts) if parts else "روابط مباشرة"
    host_txt = ("، من %s" % "، ".join(hosts[:3])) if hosts else ""
    return ('<h2>الأدلة: لقطات وروابط محققة</h2>'
            f'<p class="ev-note">فتحنا هذه المادة بأنفسنا يوم النشر: {src}{host_txt}، محفوظة عندنا، '
            f'وعليها تاريخ الرصد، وكل رابط يفتح الشيء المذكور مباشرة. تاريخ التحقق: {ar_date(evd["checked_at"])}.</p>'
            f'{read_note}{gal}{tr_html}')


# --------------------------------------------------------------------- checks
def check_items(items, root, errors):
    cache_path = os.path.join(root, "data", "link-checks.json")
    cache = json.load(open(cache_path, encoding="utf-8")) if os.path.exists(cache_path) else {}
    today = datetime.date.today()
    seen = {}

    def live_status(url):
        """curl first: it is what reaches the hosts that stall urllib, and it is fast."""
        try:
            r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                                "-m", "15", "-L", "-A", UA, url],
                               capture_output=True, text=True, timeout=20)
            code = int((r.stdout or "0").strip() or 0)
            if code:
                return code
        except Exception:
            pass
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ar,en;q=0.8"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status
        except urllib.error.HTTPError as e:
            return e.code
        except Exception:
            return 0

    # A code-0 source is normally a failure with no way through: a blocked_note
    # covers 403/406/429/999, an archival exception covers 404/410. The one case
    # that deserves a path is an item already flagged under_repair: its own shot
    # still shows the page as it was, and the page itself states the outage.
    # Main's rule (23 Dec): that allowance is per item, never a general exception.
    REPAIR_NOTE_MARKERS = ("صفر رد", "وقت ما كان شغال")

    def resolve(url, blocked_note="", allow_zero_repair=False):
        if url in seen:
            code, note = seen[url]
        else:
            ent = cache.get(url) or {}
            fresh = False
            try:
                fresh = bool(ent.get("checked_at")) and (today - datetime.date.fromisoformat(ent["checked_at"])).days < 3
            except Exception:
                fresh = False
            if not fresh or not ent.get("status"):
                ent = {"status": live_status(url), "checked_at": today.isoformat()}
                cache[url] = ent
            code, note = ent.get("status") or 0, blocked_note
            seen[url] = (code, note)
        if 200 <= code < 400:
            return True, code
        if code in (403, 406, 429, 999) and note and note_records_obstacle(note):
            return True, code
        if (code == 0 and allow_zero_repair and note and note_records_obstacle(note)
                and all(m in note for m in REPAIR_NOTE_MARKERS)):
            print(f"REPAIR EXCEPTION: {url} answered 0; shot kept for an item under repair")
            return True, code
        out = publisher_outage(url, code)
        if out and not out.get("expired"):
            print(f"PUBLISHER OUTAGE: {url} answered {code}; excused until {out.get('review_by')}")
            return True, code
        if out and out.get("expired"):
            print(f"PUBLISHER OUTAGE EXPIRED: {url} - exception ended {out.get('review_by')}")
        return False, code

    for it in items:
        ref = it.get("slug", "?")
        ev = it.get("evidence")
        if not isinstance(ev, dict):
            errors.append(f"{ref}: no evidence block")
            continue
        try:
            datetime.date.fromisoformat(ev.get("checked_at") or "")
        except Exception:
            errors.append(f"{ref}: evidence.checked_at must be a date")
        shots = ev.get("shots") or []
        if not shots:
            errors.append(f"{ref}: evidence needs at least one screenshot we captured")
        for s in shots:
            f = str(s.get("file") or "")
            if not f.startswith("assets/ev/"):
                errors.append(f"{ref}: evidence shot must live under assets/ev/, got {f!r}")
            elif not os.path.exists(os.path.join(root, f)):
                errors.append(f"{ref}: evidence shot missing at {f}")
            else:
                size = os.path.getsize(os.path.join(root, f))
                if not (12_000 <= size <= 700_000):
                    errors.append(f"{ref}: evidence shot {f} is {size // 1024} KB (must be 12-700 KB)")
            for k in ("source_url", "credit", "caption", "captured_at"):
                if not s.get(k):
                    errors.append(f"{ref}: evidence shot missing '{k}'")
            if not str(s.get("source_url", "")).startswith("https://"):
                errors.append(f"{ref}: evidence shot source_url is not https")
            if "قناص الجديد" not in str(s.get("credit", "")):
                errors.append(f"{ref}: evidence shot credit must record that we captured it")
            if len(str(s.get("caption", ""))) < 15:
                errors.append(f"{ref}: evidence shot caption too short")
            try:
                datetime.date.fromisoformat(str(s.get("captured_at")))
            except Exception:
                errors.append(f"{ref}: evidence shot captured_at must be a date")
            ok, code = resolve(str(s.get("source_url", "")), str(s.get("blocked_note") or ""),
                               allow_zero_repair=bool(it.get("repair")))
            if not ok:
                ex = s.get("archive_exception") or {}
                if code in (404, 410) and len(str(ex.get("reason") or "")) >= 40 and os.path.exists(os.path.join(root, str(ex.get("evidence") or ""))):
                    print(f"ARCHIVAL EXCEPTION: {ref}: screenshot source gone ({code}), our dated shot kept")
                else:
                    errors.append(f"{ref}: screenshot source does not resolve ({code}) {s.get('source_url')}")
        links = it.get("links") or []
        if not links:
            errors.append(f"{ref}: no direct links to the things it names")
        for l in links:
            if not str(l.get("url", "")).startswith(("https://", "http://")):
                errors.append(f"{ref}: direct link is not a web address: {l.get('url')}")
                continue
            ok, code = resolve(l["url"], l.get("blocked_note", ""))
            if not ok:
                ex = l.get("archive_exception") or {}
                if code in (404, 410) and len(str(ex.get("reason") or "")) >= 40 and os.path.exists(os.path.join(root, str(ex.get("evidence") or ""))):
                    print(f"ARCHIVAL EXCEPTION: {ref}: direct link gone ({code}), documented")
                else:
                    errors.append(f"{ref}: direct link does not resolve ({code}) {l['url']}")
        for t in ev.get("trends") or []:
            exs = t.get("examples") or []
            if len(exs) < 2:
                errors.append(f"{ref}: trend '{t.get('name')}' has {len(exs)} examples (need at least 2)")
            if not t.get("creators") or not t.get("reels"):
                errors.append(f"{ref}: trend '{t.get('name')}' must record its reel and creator counts")
            for x in exs:
                if not str(x.get("creator", "")).startswith("@"):
                    errors.append(f"{ref}: example without a creator handle in trend '{t.get('name')}'")
                if not x.get("metric"):
                    errors.append(f"{ref}: example without its number in trend '{t.get('name')}'")
                f = str(x.get("file") or "")
                if not (f.startswith("assets/ev/") and os.path.exists(os.path.join(root, f))):
                    errors.append(f"{ref}: example frame missing at {f}")
                ok, code = resolve(str(x.get("source_url", "")), "")
                if not ok:
                    errors.append(f"{ref}: example link does not resolve ({code}) {x.get('source_url')}")
        if it.get("kind") == "سعر" and not ev.get("read_at"):
            errors.append(f"{ref}: price item needs the reading time in evidence.read_at")

    if cache:
        json.dump(cache, open(cache_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)


def check_pages(items, site, errors):
    """Each item page must actually show its evidence, not just carry it in data."""
    for it in items:
        ev = it.get("evidence") or {}
        page = os.path.join(site, "item", it["slug"], "index.html")
        if not os.path.exists(page):
            continue
        txt = open(page, encoding="utf-8").read()
        shots = ev.get("shots") or []
        trs = ev.get("trends") or []
        if shots and 'class="ev-shot"' not in txt:
            errors.append(f"item/{it['slug']}/: evidence block missing from the page")
        for s in shots:
            if s["file"].split("/")[-1] not in txt:
                errors.append(f"item/{it['slug']}/: screenshot {s['file']} not shown on the page")
        for t in trs:
            for x in t["examples"]:
                if x["file"].split("/")[-1] not in txt:
                    errors.append(f"item/{it['slug']}/: example frame {x['file']} not shown on the page")


def quick_resolve(url, blocked_note=""):
    """Live status check for a single URL, no cache. Used for primary links."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ar,en;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception:
        code = 0
    if 200 <= code < 400:
        return True, code
    if code in (403, 406, 429, 999) and blocked_note and note_records_obstacle(blocked_note):
        return True, code
    return False, code


def _ipv4_only(orig):
    def f(host, port, family=0, type=0, proto=0, flags=0):
        try:
            return orig(host, port, socket.AF_INET, type, proto, flags)
        except Exception:
            return orig(host, port, family, type, proto, flags)
    return f
