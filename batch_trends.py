#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rework batch: trend items (6) - primary = the video itself."""
import json

P = "data/items.json"
D = "2026-12-02"
items = json.load(open(P, encoding="utf-8"))

TT = "https://www.tiktok.com/"
VIRLO = "https://virlo.ai/trends/"

UPD = {
 "reels-color-candy-game": {
   "primary": [
     {"label": "الفيديو الأعلى مشاهدة — @anaisha.torres على تيك توك (4.4M)", "url": TT + "@anaisha.torres/video/7711130699729816846", "checked": D},
     {"label": "مثال ثانٍ — @camilla على تيك توك (675K)", "url": TT + "@camilla/video/7710026361401937165", "checked": D},
     {"label": "صفحة التريند — Virlo", "url": VIRLO + "go-to-color-candy-game", "checked": D},
   ],
   "value": [
     {"k": "الرقم", "v": "41.7 مليون مشاهدة في مسح Virlo لـ43 فيديو على تيك توك وإنستجرام"},
     {"k": "الصانعون", "v": "10 صانعين في آخر 7 أيام، نزولاً من 15 الأسبوع السابق"},
     {"k": "الحالة", "v": "في القمة (Peaking) — أول ظهور 9 نوفمبر 2026"},
     {"k": "الصوت", "v": "صوت أصلي لـ sierra2r على تيك توك"},
     {"k": "ما يصلح نقله", "v": "لعبة «روح للون» بين شخصين وحاجز وحلوى — تنفع لمحتوى عربي بلا كلام"},
   ],
   "notes": "أرقام المشاهدات من صفحة التريند على Virlo بتاريخ 2 ديسمبر 2026؛ والفيديوهان مفتوحان على تيك توك.",
 },
 "reels-partying-btw": {
   "primary": [
     {"label": "فيديو من التريند — @pinkcat677 على تيك توك", "url": TT + "@pinkcat677/video/7712262967739288863", "checked": D},
     {"label": "فيديو ثانٍ — @lacy على تيك توك", "url": TT + "@lacy/video/7709527233437650190", "checked": D},
     {"label": "صفحة التريند — Virlo", "url": VIRLO + "while-theyre-out-partying-btw", "checked": D},
   ],
   "value": [
     {"k": "الرقم", "v": "326.5 مليون مشاهدة في مسح Virlo لـ1,359 فيديو"},
     {"k": "الصانعون", "v": "167 صانعاً في آخر 7 أيام، صعوداً من 119"},
     {"k": "الحالة", "v": "صاعد (Rising) +40% عن الأسبوع السابق — أول ظهور 11 أكتوبر 2026"},
     {"k": "الصوت", "v": "صوت أصلي لـ blk.films على تيك توك"},
     {"k": "ما يصلح نقله", "v": "لقطة واحدة متكررة لمهارة أو شغل مع جملة «وهم خارج السهرة» — أرخص صيغة تنفيذاً"},
   ],
   "notes": "الأرقام من صفحة Virlo في 2 ديسمبر 2026؛ الفيديوهان مفتوحان على تيك توك.",
 },
 "faceless-fanatic-hook": {
   "primary": [
     {"label": "فيديو من التريند — @cloud.rest7 على تيك توك", "url": TT + "@cloud.rest7/video/7709658804681526559", "checked": D},
     {"label": "فيديو ثانٍ — @pivotxofficial على تيك توك", "url": TT + "@pivotxofficial/video/7710238631511821599", "checked": D},
     {"label": "صفحة التريند — Virlo", "url": VIRLO + "dont-let-a-fanatic-see-this", "checked": D},
   ],
   "value": [
     {"k": "الرقم", "v": "171.2 مليون مشاهدة في مسح Virlo لـ548 فيديو"},
     {"k": "الصانعون", "v": "47 صانعاً في آخر 7 أيام، نزولاً من 70"},
     {"k": "الحالة", "v": "أول ظهور 21 سبتمبر 2026 — التريند يتراجع لكنه كبير"},
     {"k": "الصيغة", "v": "خطاف نصي «لا تدع فلاناً يرى هذا» ثم المنتج في لقطة واحدة، بلا وجه"},
     {"k": "ما يصلح نقله", "v": "أقرب صيغة لبيع منتج بدون ظهور: الخطاف يحمل الفضول، والفيديو يحمل المنتج"},
   ],
   "notes": "الأرقام من صفحة Virlo في 2 ديسمبر 2026؛ الفيديوهان مفتوحان على تيك توك.",
 },
 "faceless-meow-cat": {
   "primary": [
     {"label": "منشور من التريند — @bodieprints على تيك توك", "url": TT + "@bodieprints/photo/7712497908184059149", "checked": D},
     {"label": "منشور ثانٍ — @sleepy.eepy على تيك توك", "url": TT + "@sleepy.eepy/photo/7712526193987194151", "checked": D},
     {"label": "صفحة التريند — Virlo", "url": VIRLO + "my-moon-my-meow-cat", "checked": D},
   ],
   "value": [
     {"k": "الرقم", "v": "37.1 مليون مشاهدة في مسح Virlo لـ327 منشوراً"},
     {"k": "الصانعون", "v": "321 صانعاً في آخر 7 أيام — الانتشار أفقي وسريع"},
     {"k": "الحالة", "v": "أول ظهور 14 نوفمبر 2026"},
     {"k": "الصيغة", "v": "صور لا فيديو: قطة وصوت، والنص على الصورة"},
     {"k": "ما يصلح نقله", "v": "أسهل صيغة لمن لا يريد التصوير: صورة واحدة وصوت، والنص هو المحتوى"},
   ],
   "notes": "الصيغة منشورات صور (photo posts) لا فيديو، وروابط oEmbed لا تغطيها؛ الروابط من صفحة التريند على Virlo، والصفحتان على تيك توك.",
 },
 "faceless-text-hook-ai-idea": {
   "primary": [
     {"label": "فيديو من التريند — @pivotxofficial على تيك توك", "url": TT + "@pivotxofficial/video/7710238631511821599", "checked": D},
     {"label": "فيديو ثانٍ — @cloud.rest7 على تيك توك", "url": TT + "@cloud.rest7/video/7709658804681526559", "checked": D},
     {"label": "صفحة التريند — Virlo", "url": VIRLO + "dont-let-a-fanatic-see-this", "checked": D},
   ],
   "value": [
     {"k": "الفكرة", "v": "خطاف نصي في المركز الثاني هذا الأسبوع + مشاهد مولدة بالذكاء الاصطناعي"},
     {"k": "الرقم", "v": "171.2 مليون مشاهدة للتريند الحاضن (Don't let a fanatic see this)"},
     {"k": "الصانعون", "v": "47 صانعاً في آخر 7 أيام"},
     {"k": "لماذا يهم", "v": "لا يحتاج وجهاً ولا موقع تصوير: الخطاف والمشاهد المولدة يكفيان"},
   ],
   "notes": "الأرقام من صفحة Virlo في 2 ديسمبر 2026؛ الفيديوهان مفتوحان على تيك توك.",
 },
 "reels-text-hook-trend-week": {
   "primary": [
     {"label": "فيديو من تريند «While they're out partying btw» — @evtheskater", "url": TT + "@evtheskater/video/7709731859885755679", "checked": D},
     {"label": "لوحة تريندات إنستجرام هذا الأسبوع — Virlo", "url": "https://virlo.ai/instagram-trends", "checked": D},
   ],
   "value": [
     {"k": "أكبر تريند بالأرقام", "v": "While they're out partying btw — 326.5 مليون مشاهدة، 167 صانعاً، صاعد +40%"},
     {"k": "أسرع انتشار", "v": "My moon my meow cat — 321 صانعاً في أسبوع من 327 منشوراً فقط"},
     {"k": "الأكثر تكراراً", "v": "Closing the door prank — 14 ريل من 4 صانعين"},
     {"k": "الأنسب للنقل العربي", "v": "الخطاف النصي وصيغة القطة: لا تحتاج وجهاً ولا موقعاً"},
     {"k": "ما نتحقق منه", "v": "كل تريند هنا له فيديو أو منشور مفتوح على المنصة، لا مقال عنه"},
   ],
   "notes": "الأرقام من صفحات Virlo في 2 ديسمبر 2026؛ الأمثلة المذكورة في الأدلة روابط فيديو على تيك توك وإنستجرام.",
 },
}

for it in items:
    u = UPD.get(it["slug"])
    if not u:
        continue
    it["primary"] = u["primary"]
    it["value"] = u["value"]
    it["notes"] = u["notes"]

json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("reworked", len(UPD))
