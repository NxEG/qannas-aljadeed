# -*- coding: utf-8 -*-
"""Rework batch: music (arabic-music + foreign-music). Primary links to the albums
themselves, plus an added-value block with track lists and Egypt availability."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
D = "2026-12-02"

SP = "سبوتيفاي"
AM = "آبل ميوزك"

UPD = {
 "elissa-alissar-album": {
   "primary": [
     {"label": "الألبوم على سبوتيفاي", "url": "https://open.spotify.com/album/57L8zq0yxYJYgocJX7Y3kh", "checked": D},
     {"label": "الألبوم على آبل ميوزك (مصر)", "url": "https://music.apple.com/eg/album/elissar/6825518480", "checked": D},
   ],
   "value": [
     {"k": "قائمة الأغاني", "v": "ليل يا ليل · هبّيت أحب · بدي ياك · كشف الحساب · شتا الرياض · مطارات · ما تلعنبش · سهلة العزية · يبليك بالحب · احتمال · وشي نوار · أعطيني غمرة · وعدني · العودة الدالما"},
     {"k": "العدد والمدة", "v": "14 أغنية — 52 دقيقة (آبل ميوزك)"},
     {"k": "تاريخ الطرح", "v": "5 نوفمبر 2026"},
     {"k": "الناشر", "v": "E-Records"},
     {"k": "المتاح في مصر", "v": "آبل ميوزك (متجر مصر) وسبوتيفاي — الصفحتان مفتوحتان في مصر"},
     {"k": "أنغامي ويوتيوب", "v": "لم نجد صفحة ألبوم على أنغامي، ويوتيوب لا يفتح لنا للتحقق من قائمة تشغيل رسمية — لا نضع رابطاً لم نتحقق منه"},
   ],
   "notes": "قائمة الأغاني والمدة من صفحة آبل ميوزك بمتجر مصر. صفحات سبوتيفاي وآبل ميوزك فُتحت في 2 ديسمبر 2026.",
 },
 "music-samira-matha-walaw": {
   "primary": [
     {"label": "الجزء الأول على آبل ميوزك (مصر)", "url": "https://music.apple.com/eg/album/maza-w-law/6834822183", "checked": D},
   ],
   "value": [
     {"k": "قائمة أغاني الجزء الأول", "v": "طبان · كبرت وخبت · ترارة · ريما · جدّد · شارعنا · ناري نار · ماذا ولو"},
     {"k": "العدد والمدة", "v": "8 أغانٍ — 26 دقيقة في الجزء الأول (آبل ميوزك)"},
     {"k": "الإجمالي المعلن", "v": "14 أغنية على مرحلتين، بحسب الخبر"},
     {"k": "تاريخ الجزء الأول", "v": "15 نوفمبر 2026"},
     {"k": "المتاح في مصر", "v": "آبل ميوزك (متجر مصر)"},
     {"k": "سبوتيفاي وأنغامي", "v": "لم نجد صفحة ألبوم على سبوتيفاي ولا على أنغامي وقت النشر — لا نضع رابطاً لم نتحقق منه"},
   ],
   "notes": "آبل ميوزك يعرض 8 أغانٍ فقط لهذا الإصدار، والمراجعات تقول إن الألبوم 14 أغنية على مرحلتين؛ نذكر الرقمين كما هما.",
 },
 "music-omaima-talib-o3": {
   "primary": [
     {"label": "الجزء الأول على سبوتيفاي", "url": "https://open.spotify.com/album/4JAa6OvP2dKM93qyZ1W7Ag", "checked": D},
     {"label": "أغنية «أمل من البشر» — الفيديو الرسمي على يوتيوب", "url": "https://www.youtube.com/watch?v=8MB6-VXFYR4", "checked": D},
   ],
   "value": [
     {"k": "شكل الإصدار", "v": "20 أغنية على ثلاث مراحل، مع 12 كليباً"},
     {"k": "المرحلة الأولى", "v": "6 أغنيات في 15 نوفمبر، منها «أمل من البشر» و«ما نسيت» و«خذت مني»"},
     {"k": "الألحان", "v": "ياسر بوعلي — 14 من 20 أغنية، والإشراف الموسيقي للمشروع"},
     {"k": "المتاح في مصر", "v": "الجزء الأول على سبوتيفاي، والفيديو الرسمي على يوتيوب"},
     {"k": "آبل ميوزك", "v": "لا توجد صفحة ألبوم على متجر مصر؛ الموجود صفحة الفنانة فقط، فلا نضعها كرابط للألبوم"},
   ],
   "notes": "روابط الجزء الأول فقط؛ الأجزاء التالية لم تكن قد صدرت وقت النشر.",
 },
 "gta-vi-original-score-album": {
   "primary": [
     {"label": "صفحة الألبوم على موقع Justice الرسمي", "url": "https://justice.church/pages/gtavi", "checked": D},
     {"label": "الألبوم على سبوتيفاي", "url": "https://open.spotify.com/album/3G4n0KMaVN3qVpUpk5Ln9B", "checked": D},
     {"label": "الألبوم على آبل ميوزك (مصر)", "url": "https://music.apple.com/eg/album/grand-theft-auto-vi-original-score/6827656134", "checked": D},
   ],
   "value": [
     {"k": "المقطوعات", "v": "50 مقطوعة (آبل ميوزك) — ونسخة حصرية بـ52"},
     {"k": "تاريخ الإصدار على المنصات", "v": "11 ديسمبر 2026 (آبل ميوزك)"},
     {"k": "الأغنية الأولى في الريلز", "v": "Flower In A Hurricane — 109 ريلز في 7 أيام حتى 2 ديسمبر"},
     {"k": "الجهات", "v": "Because Music · Ed Banger · Rockstar Games"},
     {"k": "المتاح في مصر", "v": "آبل ميوزك (متجر مصر) وسبوتيفاي"},
   ],
   "notes": "آبل ميوزك يعرض 11 ديسمبر 2026 تاريخاً لإصدار الألبوم، بينما الخبر يربطه بإطلاق اللعبة في 19 نوفمبر؛ نذكر التاريخين ولا نختار أحدهما.",
 },
 "music-snoh-aalegra-legendary-love": {
   "primary": [
     {"label": "الألبوم على سبوتيفاي", "url": "https://open.spotify.com/album/74ExA1UleSA3kSC0TyNObv", "checked": D},
     {"label": "الألبوم على آبل ميوزك (مصر)", "url": "https://music.apple.com/eg/album/legendary-love/6819862096", "checked": D},
   ],
   "value": [
     {"k": "قائمة الأغاني", "v": "Run Free · I Love You · Karma · Danger · This That · Repair · Just Friends · Warmest Shade Of Blue · Timeless · Nothing Compares · Supernova · Legendary Love · Greatest Of All Time"},
     {"k": "العدد والمدة", "v": "13 أغنية — 43 دقيقة (آبل ميوزك)"},
     {"k": "تاريخ الطرح", "v": "13 نوفمبر 2026"},
     {"k": "الناشر", "v": "Feels Run Free — توزيع Stem"},
     {"k": "المتاح في مصر", "v": "آبل ميوزك (متجر مصر) وسبوتيفاي"},
     {"k": "فيديوهات", "v": "Supernova وI Love You لهما فيديو موسيقي على آبل ميوزك"},
   ],
   "notes": "قائمة الأغاني والمدة من صفحة آبل ميوزك بمتجر مصر.",
 },
 "music-u2-carnaval-de-luz": {
   "primary": [
     {"label": "الموقع الرسمي للألبوم", "url": "https://carnavaldeluz.u2.com/", "checked": D},
     {"label": "الألبوم على سبوتيفاي", "url": "https://open.spotify.com/album/07Q9bUJarYrFjhxofoenM0", "checked": D},
     {"label": "الألبوم على آبل ميوزك (مصر)", "url": "https://music.apple.com/eg/album/carnaval-de-luz/6812412381", "checked": D},
   ],
   "value": [
     {"k": "قائمة الأغاني", "v": "Go (Carnaval De Luz) · La Reina · Street Of Dreams · The Mirror Maker (Rosalía) · Superficiality · If The World Is At War We Better Not Be · Silencio · The Greatest Show On Earth · Glorify · Midnight Sunshine · Can't Stop Us Now · Torn (feat. Dolly Parton)"},
     {"k": "العدد والمدة", "v": "12 أغنية — 47 دقيقة، والنسخة الكاملة 24 أغنية (آبل ميوزك)"},
     {"k": "تاريخ الطرح", "v": "13 نوفمبر 2026"},
     {"k": "الناشر", "v": "Island Records"},
     {"k": "المتاح في مصر", "v": "آبل ميوزك (متجر مصر) وسبوتيفاي"},
     {"k": "ضيوف الألبوم", "v": "روزاليا في The Mirror Maker ودوللي بارتون في Torn"},
   ],
   "notes": "قائمة الأغاني والمدة من صفحة آبل ميوزك بمتجر مصر؛ النسخة الموسعة 24 أغنية ولم نسردها.",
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
