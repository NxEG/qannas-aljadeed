# -*- coding: utf-8 -*-
"""Rework batch: apps (2) and games (3). Store or repo page as primary."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
D = "2026-12-02"

UPD = {
 "app-luxmeter": {
   "primary": [
     {"label": "التطبيق على F-Droid", "url": "https://f-droid.org/en/packages/com.nsheremet.luxmeter/", "checked": D},
     {"label": "الكود المصدري على GitHub", "url": "https://github.com/gdwrd/LuxMeter", "checked": D},
   ],
   "value": [
     {"k": "السعر", "v": "مجاني"},
     {"k": "الإصدار", "v": "1.0.6 (23) — أضيف إلى F-Droid في 23 نوفمبر 2026"},
     {"k": "الحجم", "v": "2.4 ميجابايت"},
     {"k": "الترخيص", "v": "Apache 2.0"},
     {"k": "ما يميزه", "v": "ليس مقياس ضوء فقط: يقيس المشهد بكاميرا الهاتف أو حساس الضوء، ويخطط تعريض الفيلم، ويحفظ اللقطات في رولات، ويضم قاعدة Sunny 16"},
     {"k": "المنصة", "v": "أندرويد عبر F-Droid وGitHub — لم نجد نسخة على Google Play"},
   ],
   "notes": "الإصدار والحجم من صفحة F-Droid؛ لم نجرّب التطبيق على جهاز.",
 },
 "omnitext-android-app": {
   "primary": [
     {"label": "التطبيق على Google Play", "url": "https://play.google.com/store/apps/details?id=app.omnitext", "checked": D},
     {"label": "التطبيق على F-Droid", "url": "https://f-droid.org/en/packages/app.omnitext/", "checked": D},
     {"label": "الكود المصدري على GitHub", "url": "https://github.com/hikashop-nicolas/omnitext", "checked": D},
   ],
   "value": [
     {"k": "السعر", "v": "مجاني"},
     {"k": "الإصدار", "v": "2.4 على F-Droid (أضيف 23 نوفمبر 2026) — وآخر تحديث على Google Play 26 نوفمبر 2026"},
     {"k": "الحجم", "v": "52 ميجابايت"},
     {"k": "الترخيص", "v": "MIT — 31 نجمة على GitHub"},
     {"k": "ما يميزه", "v": "يفتح ويعدّل PDF وWord والعروض والجداول والكود والترجمة والخرائط في تطبيق واحد، بلا حساب ولا إعلانات، وكل شيء على الجهاز"},
     {"k": "المنصات", "v": "أندرويد (Google Play وF-Droid) ونسخة متصفح/PWA"},
   ],
   "notes": "الحجم والإصدار من صفحة F-Droid؛ تاريخ التحديث من Google Play.",
 },
 "escape-academy-2-back-2-school": {
   "primary": [
     {"label": "اللعبة على Steam", "url": "https://store.steampowered.com/app/3296060/Escape_Academy_2_Back_2_School/", "checked": D},
   ],
   "value": [
     {"k": "السعر", "v": "9.99 دولاراً على متجر مصر في Steam"},
     {"k": "المنصة", "v": "ويندوز على Steam (لاعب واحد أو تعاوني)"},
     {"k": "تاريخ الإصدار", "v": "5 نوفمبر 2026"},
     {"k": "التقييم", "v": "95% إيجابي من 268 مراجعة"},
     {"k": "المطور والناشر", "v": "Coin Crew Games — iam8bit Presents"},
     {"k": "Game Pass وPS Plus", "v": "لم نجد ما يؤكد وجودها على أي من الخدمتين"},
   ],
   "notes": "السعر والتقييم من صفحة Steam بمتجر مصر في 2 ديسمبر 2026.",
 },
 "game-aeterna-lucis": {
   "primary": [
     {"label": "اللعبة على Steam", "url": "https://store.steampowered.com/app/2710920/Aeterna_Lucis/", "checked": D},
     {"label": "صفحة اللعبة على موقع المطور", "url": "https://aeternathegame.com/en/games/aeterna-lucis/", "checked": D},
   ],
   "value": [
     {"k": "السعر", "v": "غير معلن على Steam بعد — الصفحة بلا سعر حتى 2 ديسمبر"},
     {"k": "المنصة", "v": "ويندوز على Steam"},
     {"k": "تاريخ الإصدار", "v": "3 ديسمبر 2026"},
     {"k": "المطور والناشر", "v": "Aeternum Game Studios"},
     {"k": "التقييم", "v": "لا مراجعات بعد — اللعبة لم تصدر وقت النشر"},
     {"k": "Game Pass وPS Plus", "v": "لا شيء يؤكد وجودها عليهما"},
   ],
   "notes": "الصفحة الرسمية على Steam بلا سعر، والصفحة الرسمية للمطور تؤكد الإصدار.",
 },
 "game-hela-mice-magic": {
   "primary": [
     {"label": "اللعبة على Steam", "url": "https://store.steampowered.com/app/3161310/Hela_of_Mice_Magic/", "checked": D},
     {"label": "الموقع الرسمي للعبة", "url": "https://helagame.com/", "checked": D},
   ],
   "value": [
     {"k": "السعر", "v": "15.29 دولاراً بدل 17.99 — خصم 15% على Steam بمتجر مصر"},
     {"k": "المنصة", "v": "ويندوز على Steam، والموقع الرسمي يذكر Nintendo Switch 2 وPS5 وXbox Series X|S"},
     {"k": "تاريخ الإصدار", "v": "1 ديسمبر 2026"},
     {"k": "التقييم", "v": "73% إيجابي من 114 مراجعة"},
     {"k": "المطور والناشر", "v": "Windup — Knights Peak وBoltray Games وShochiku"},
     {"k": "Game Pass وPS Plus", "v": "لم نجد ما يؤكد وجودها على أي منهما"},
   ],
   "notes": "السعر والخصم والتقييم من صفحة Steam بمتجر مصر في 2 ديسمبر 2026؛ المنصات الأخرى من عنوان الصفحة الرسمية.",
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
