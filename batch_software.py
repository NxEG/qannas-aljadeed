# -*- coding: utf-8 -*-
"""Rework batch: desktop software (3). Product pages as primary."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
D = "2026-12-02"

UPD = {
 "docker-vmm": {
   "primary": [
     {"label": "Docker Desktop — صفحة المنتج والتنزيل", "url": "https://www.docker.com/products/docker-desktop/", "checked": D},
   ],
   "value": [
     {"k": "ما تغيّر", "v": "Docker Desktop صار يعمل على Docker VMM، محرك بنته دوكر بدل تقنيات آلة افتراضية من طرف ثالث"},
     {"k": "الحالة", "v": "متاح عاماً (GA) بعد مرحلة بيتا"},
     {"k": "المنصات", "v": "ماك وويندوز عبر Docker Desktop"},
     {"k": "الطرح", "v": "تدريجي — يبدأ بالتثبيتات الجديدة، ولا تغيير إجباري للمستخدم الحالي"},
     {"k": "الأداء", "v": "الإعلان يقول أسرع وأقل استهلاكاً للذاكرة، لكنه لا ينشر أرقام قياس — فلا نضع رقماً"},
   ],
   "notes": "الصفحة الرسمية للمنتج لا تذكر Docker VMM بالاسم؛ تفاصيل المحرك من إعلان دوكر نفسه، وهو في المراجع.",
 },
 "metasynth-windows": {
   "primary": [
     {"label": "صفحة MetaSynth على موقع U&I Software", "url": "https://uisoftware.com/metasynth/", "checked": D},
     {"label": "إعلان نسخة ويندوز على مدونة المطوّر", "url": "https://uisoftware.com/it/2026/05/06/windows-native/", "checked": D},
   ],
   "value": [
     {"k": "الإصدار", "v": "2.0.5 لويندوز — مطابق لنسخة ماك ميزة بميزة"},
     {"k": "السعر", "v": "299 دولاراً"},
     {"k": "التجربة", "v": "21 يوماً بكامل المزايا"},
     {"k": "النظام", "v": "ويندوز 10 أو 11"},
     {"k": "الصوت", "v": "WASAPI الآن، وASIO في إصدار لاحق"},
     {"k": "ما يفعله", "v": "يحوّل الصور إلى صوت والصوت إلى صور قابلة للتحرير، فتصير الرسم جزءاً من التلحين"},
   ],
   "notes": "الصفحة الرسمية للمنتج كانت تقول «قريباً على ويندوز» حتى 2 ديسمبر، بينما الخبر يعلن الإصدار؛ نذكر الأمرين ولا نختار أحدهما.",
 },
 "win11-kb5132057": {
   "primary": [
     {"label": "صفحة التحديث على دعم مايكروسوفت", "url": "https://support.microsoft.com/en-us/servicing/os/windows-11/2026/11/kb5132057-windows-11-25h2-26h2-update", "checked": D},
     {"label": "التحديث في كتالوج مايكروسوفت", "url": "https://www.catalog.update.microsoft.com/search.aspx?q=kb5132057", "checked": D},
   ],
   "value": [
     {"k": "رقم التحديث", "v": "KB5132057 — معاينة بتاريخ 19 نوفمبر 2026"},
     {"k": "البنية", "v": "26300.10075 و26200.10075"},
     {"k": "الإصدارات", "v": "ويندوز 11 25H2 و26H2، كل الإصدارات"},
     {"k": "الأبرز", "v": "بحث مُعاد تصميمه بإجراءات مباشرة، وتحديث لنافذة Run، وتحسينات في الألعاب ومستكشف الملفات والوصول"},
     {"k": "ملاحظة من الصفحة", "v": "لن يكون هناك تحديث معاينة غير أمني في النصف الثاني من ديسمبر 2026"},
   ],
   "notes": "الأرقام والتواريخ من صفحة الدعم الرسمية؛ وصف التغييرات من شرح ويندوز سنترال الموجود في المراجع.",
 },
}

for it in items:
    u = UPD.get(it["slug"])
    if u:
        it["primary"] = u["primary"]
        it["value"] = u["value"]
        it["notes"] = u["notes"]
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("reworked", len(UPD))
