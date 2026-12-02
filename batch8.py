# -*- coding: utf-8 -*-
"""Edition 1, batch 8: two Reels trend items and one faceless format, with real examples."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
have = {i["slug"] for i in items}
D = "2026-12-02"
CR = "لقطة شاشة: قناص الجديد"


def ev(page, caption, trends):
    return {"checked_at": D, "shots": [],
            "pending_shots": [{"source_url": page, "credit": CR, "caption": caption,
                               "status": "pending", "requested_by": "content",
                               "requested_at": D}],
            "trends": trends}


def cover(slug, page, name, alt):
    return {"kind": "source", "src_url": page, "referer": page, "source_page": page,
            "source_name": name, "credit": f"صورة: {name}",
            "license": "صورة المصدر، مستخدمة مع الإسناد", "alt": alt,
            "crop": "cover", "file": f"assets/img/{slug}.jpg"}


CANDY = "https://virlo.ai/trends/go-to-color-candy-game"
PARTY = "https://virlo.ai/trends/while-theyre-out-partying-btw"
FAN = "https://virlo.ai/trends/dont-let-a-fanatic-see-this"
IDX = "https://virlo.ai/instagram-trends"

new = [
    {
        "id": "reels-color-candy-game", "slug": "reels-color-candy-game", "kind": "تريند",
        "title": "«Go to color candy»: لعبة الحلوى الملوّنة تجمع 38.9 مليون مشاهدة",
        "seo_title": "تحدي Go to color candy على ريلز: كيف تنفذه | قناص الجديد",
        "seo_desc": "لعبة الحلوى الملوّنة تجمع شخصين خلف حاجز وأمامهما صف من الحلوى الملوّنة، وأعلى ريل فيها سجّل 10.8 مليون مشاهدة هذا الأسبوع.",
        "excerpt": "شخصان يجلسان متقابلين وحاجز بينهما وصف من الحلوى الملوّنة، ويقول أحدهما «اذهب إلى اللون كذا». الفكرة كلها في التوتر البسيط أمام الكاميرا، وأعلى ريل فيها وصل إلى 10.8 مليون مشاهدة.",
        "category": "reels-trends", "subcategory": "تحديات", "date": D, "event_date": "2026-11-30",
        "body": [
            {"h": "كيف تُنفَّذ", "p": [
                "الفكرة: شخصان يجلسان متقابلين، بينهما حاجز، وأمامهما صف من الحلوى الملوّنة. أحدهما يقول «اذهب إلى اللون كذا» والآخر ينفّذ. الصوت المستخدم في أكثر النسخ «original sound - sierra2r»."]},
            {"h": "الأرقام", "p": [
                "في رصد Virlo لصفحة ريلز هذا الأسبوع، 5 ريلات تتبع التريند من 10 صنّاع، وأعلى ريل فيها سجّل 10.8 مليون مشاهدة. وعلى صفحة التريند نفسها: 41 فيديو بين تيك توك وريلز، و13 صانعاً نشروا النسخة في آخر 7 أيام، بإجمالي 38.9 مليون مشاهدة، والتريند في القمة حتى 30 نوفمبر 2026."]},
            {"h": "لماذا ينتشر", "p": [
                "التحدي لا يحتاج مهارة ولا معدات: حاجز وحلوى وهاتف. النتيجة تعتمد على رد فعل الشخص الآخر، وهو ما يجعل كل نسخة مختلفة عن غيرها."]},
            {"h": "لمن يناسب", "p": [
                "يناسب حسابات الترفيه والأزواج والأصدقاء، ويمكن تصويره في البيت في دقيقة. الأفضل تصويره الآن، فالصفحة تصفه بأنه في القمة وليس صاعداً."]},
        ],
        "facts": [
            {"k": "أعلى ريل", "v": "10.8 مليون مشاهدة"},
            {"k": "ريلز هذا الأسبوع", "v": "5 ريلات من 10 صنّاع"},
            {"k": "إجمالي الرصد", "v": "41 فيديو — 13 صانعاً في 7 أيام"},
            {"k": "إجمالي المشاهدات", "v": "38.9 مليون"},
            {"k": "الحالة", "v": "في القمة حتى 30 نوفمبر 2026"}],
        "links": [{"label": "صفحة التريند — Virlo", "url": CANDY, "checked": D},
                  {"label": "ترتيب تريندات ريلز هذا الأسبوع — Virlo", "url": IDX, "checked": D}],
        "sources": [{"name": "Virlo — Go to Color Candy Game، محدث 30 نوفمبر 2026", "url": CANDY}],
        "tags": ["ريلز", "تريند", "تحديات", "حلوى"],
        "verified": True, "notes": "الأمثلة المذكورة في الأدلة منشورة على تيك توك؛ الأرقام كما تسجلها Virlo في 30 نوفمبر 2026.",
        "cover": ["تريند"], "published": D, "status": "موثق",
        "image": cover("reels-color-candy-game", CANDY, "Virlo", "إطار من أعلى ريل لتريند لعبة الحلوى الملوّنة كما تعرضه صفحة Virlo"),
        "evidence": ev(CANDY, "صفحة تريند لعبة الحلوى الملوّنة على Virlo بأرقامها",
                       [{"name": "Go to Color Candy Game", "rank": 3, "status": "في القمة",
                         "reels": 5, "creators": 10,
                         "examples": [
                             {"creator": "@anaisha.torres", "metric": "4.4 مليون مشاهدة",
                              "caption": "نسخة أنايشا توريس من تحدي الحلوى الملوّنة",
                              "file": "assets/ev/reels-candy-anaisha.jpg", "source_url": CANDY},
                             {"creator": "@camilla", "metric": "675 ألف مشاهدة",
                              "caption": "نسخة كاميلا من تحدي الحلوى الملوّنة",
                              "file": "assets/ev/reels-candy-camilla.jpg", "source_url": CANDY},
                             {"creator": "@nainoa.ig", "metric": "526 ألف مشاهدة",
                              "caption": "نسخة ناينوا من تحدي الحلوى الملوّنة",
                              "file": "assets/ev/reels-candy-nainoa.jpg", "source_url": CANDY}]}])},
    {
        "id": "reels-partying-btw", "slug": "reels-partying-btw", "kind": "تريند",
        "title": "«While they're out partying btw»: صيغة الانشغال الهادئ تتصدر ريلز",
        "seo_title": "تريند While they're out partying btw على ريلز | قناص الجديد",
        "seo_desc": "صيغة تيك توك وريلز تجمع نصاً واحداً على الفيديو: بينما هم خارج الحفلة، أنت تشتغل على شيء يتقنه. 312.6 مليون مشاهدة في الرصد الأخير.",
        "excerpt": "نص واحد على الشاشة وشيء متكرر تفعله: تشتغل، تلعب، تتمرن. الجملة تقول إنك تحسّنت في هذا بينما الآخرون في الحفلة، والصوت تنفّس منتظم.",
        "category": "reels-trends", "subcategory": "صيغ وأفكار منتشرة", "date": D, "event_date": "2026-11-30",
        "body": [
            {"h": "الفكرة في سطر", "p": [
                "تصوّر نفسك تعمل أو تلعب أو تكرر مهمة، وتكتب على الشاشة «While they're out partying btw» أي «بينما هم خارج الحفلة بالمناسبة». الصوت تنفّس منتظم، والصيغة كلها مبنية على السخرية اللطيفة من «الالتزام»."]},
            {"h": "الأرقام", "p": [
                "في رصد Virlo لصفحة ريلز هذا الأسبوع: 7 ريلات من 167 صانعاً. وعلى صفحة التريند نفسها: 1,300 فيديو بين تيك توك وريلز، و162 صانعاً نشروا النسخة في آخر 7 أيام مقابل 185 الأسبوع السابق، بإجمالي 312.6 مليون مشاهدة. أول ظهور في 11 أكتوبر، والحالة «في القمة» حتى 30 نوفمبر 2026."]},
            {"h": "كيف تنفّذها", "p": [
                "اختر مهمة تتكرر بصرياً: كتابة، تعديل، تدريب، ترتيب. ثبّت الكاميرا، أضف النص في أول ثانية، واقطع على إيقاع الصوت. لا تحتاج أن تظهر وجهك كاملاً، والنسخ الناجحة تعتمد على تكرار الفعل أكثر من التمثيل."]},
            {"h": "تحذير من الوقت", "p": [
                "الصفحة تسجل تراجعاً بنسبة 12% عن الأسبوع السابق، وهو ما يعني أن الصيغة في قمتها الآن وقد تنكسر قريباً. من يريد اللحاق بها يفعل ذلك هذا الأسبوع."]},
        ],
        "facts": [
            {"k": "ريلز هذا الأسبوع", "v": "7 ريلات من 167 صانعاً"},
            {"k": "إجمالي الرصد", "v": "1,300 فيديو — 162 صانعاً في 7 أيام"},
            {"k": "إجمالي المشاهدات", "v": "312.6 مليون"},
            {"k": "التغير", "v": "−12% عن الأسبوع السابق"},
            {"k": "أول ظهور", "v": "11 أكتوبر 2026"}],
        "links": [{"label": "صفحة التريند — Virlo", "url": PARTY, "checked": D},
                  {"label": "ترتيب تريندات ريلز هذا الأسبوع — Virlo", "url": IDX, "checked": D}],
        "sources": [{"name": "Virlo — While They're Out Partying Btw، محدث 30 نوفمبر 2026", "url": PARTY}],
        "tags": ["ريلز", "تريند", "تيك توك", "صيغ"],
        "verified": True, "notes": "الأرقام من صفحة التريند ومن بطاقة الترتيب الأسبوعية، وكلتاهما بتاريخ 30 نوفمبر إلى 2 ديسمبر 2026.",
        "cover": ["تريند"], "published": D, "status": "موثق",
        "image": cover("reels-partying-btw", PARTY, "Virlo", "إطار من نسخة تريند الانشغال الهادئ كما تعرضه صفحة Virlo"),
        "evidence": ev(PARTY, "صفحة تريند While they're out partying btw على Virlo بأرقامها",
                       [{"name": "While They're Out Partying Btw", "rank": 1, "status": "في القمة",
                         "reels": 7, "creators": 167,
                         "examples": [
                             {"creator": "@pinkcat677", "metric": "2.3 مليون مشاهدة",
                              "caption": "نسخة بينك كات من صيغة الانشغال الهادئ",
                              "file": "assets/ev/reels-partying-pinkcat677.jpg", "source_url": PARTY},
                             {"creator": "@jacksondean", "metric": "236 ألف مشاهدة",
                              "caption": "نسخة جاكسون دين من صيغة الانشغال الهادئ",
                              "file": "assets/ev/reels-partying-jacksondean.jpg", "source_url": PARTY},
                             {"creator": "@verycoldworld", "metric": "222 ألف مشاهدة",
                              "caption": "نسخة فيري كولد ورلد من صيغة الانشغال الهادئ",
                              "file": "assets/ev/reels-partying-verycoldworld.jpg", "source_url": PARTY}]}])},
    {
        "id": "faceless-fanatic-hook", "slug": "faceless-fanatic-hook", "kind": "تريند",
        "title": "«لا تدع فلاناً يرى هذا»: خطاف بيع المنتج بدون ظهور وجه",
        "seo_title": "صيغة Do NOT let a fanatic see this بدون ظهور | قناص الجديد",
        "seo_desc": "صيغة تعرض منتجاً واحداً مع نص تحذيري على الشاشة، وتصلح لمن لا يريد الظهور: 169 مليون مشاهدة و55 صانعاً في آخر أسبوع.",
        "excerpt": "منتج واحد في اليد، ونص على الشاشة يقول «لا تدع… يرى هذا»، والوعد الضمني أن من تراه سيشتريه فوراً. لا وجه ولا كلام، فقط المنتج والخطاف.",
        "category": "faceless-trends", "subcategory": "صيغ قابلة للتنفيذ بدون ظهور", "date": D, "event_date": "2026-11-30",
        "body": [
            {"h": "الصيغة", "p": [
                "الفيديو يعرض منتجاً محدداً أو فكرة هدية، وفوقه نص يبدأ بـ «Do NOT let a…» أو «Don't show this to…»، ثم يذكر نوعاً من الناس يُفترض أنهم سيريدون شراءه فوراً. ما يتغير بين نسخة وأخرى هو المنتج والجمهور المذكور في النص."]},
            {"h": "الأرقام", "p": [
                "في رصد Virlo لصفحة ريلز هذا الأسبوع: 9 ريلات من 47 صانعاً. وعلى صفحة التريند: 519 فيديو بين تيك توك وريلز، و55 صانعاً في آخر 7 أيام مقابل 52 الأسبوع السابق، بإجمالي 169 مليون مشاهدة، والحالة «صاعد» حتى 30 نوفمبر 2026."]},
            {"h": "لماذا تصلح بدون ظهور", "p": [
                "كل العمل يقوم به المنتج والنص: يد تعرض، أو سطح نظيف، أو لقطة قريبة. لا تحتاج وجهاً ولا صوتاً، لكن تحتاج منتجاً حقيقياً يمكن تصويره بوضوح، ونصاً يحدد الجمهور بدقة كافية ليضحك أو يشتري."]},
            {"h": "كيف تكتب الخطاف", "p": [
                "ابدأ بالتحذير، ثم سمِّ الجمهور، ثم اعرض المنتج. الخطأ الشائع أن يكون التحذير عاماً؛ النسخ التي جمعت ملايين المشاهدات كانت تسمي نوعاً محدداً من الناس، لا «الجميع»."]},
        ],
        "facts": [
            {"k": "ريلز هذا الأسبوع", "v": "9 ريلات من 47 صانعاً"},
            {"k": "إجمالي الرصد", "v": "519 فيديو — 55 صانعاً في 7 أيام"},
            {"k": "إجمالي المشاهدات", "v": "169 مليون"},
            {"k": "الحالة", "v": "صاعد حتى 30 نوفمبر 2026"},
            {"k": "أول ظهور", "v": "21 سبتمبر 2026"}],
        "links": [{"label": "صفحة التريند — Virlo", "url": FAN, "checked": D},
                  {"label": "ترتيب تريندات ريلز هذا الأسبوع — Virlo", "url": IDX, "checked": D}],
        "sources": [{"name": "Virlo — Don't Let a Fanatic See This، محدث 30 نوفمبر 2026", "url": FAN}],
        "tags": ["ريلز", "بدون ظهور", "خطاف", "منتجات"],
        "verified": True, "notes": "وصف الصيغة من صفحة التريند؛ أسماء المنتجات تختلف في كل نسخة ولم نذكر منتجاً بعينه.",
        "cover": ["تريند"], "published": D, "status": "موثق",
        "image": cover("faceless-fanatic-hook", FAN, "Virlo", "إطار من نسخة صيغة التحذير النصي للمنتج كما تعرضها صفحة Virlo"),
        "evidence": ev(FAN, "صفحة تريند Don't let a fanatic see this على Virlo بأرقامها",
                       [{"name": "Don't Let a Fanatic See This", "rank": 2, "status": "صاعد",
                         "reels": 9, "creators": 47,
                         "examples": [
                             {"creator": "@blingbeds.us", "metric": "1.1 مليون مشاهدة",
                              "caption": "نسخة بيع منتج بنص تحذيري على الشاشة",
                              "file": "assets/ev/faceless-fanatic-blingbeds.jpg", "source_url": FAN},
                             {"creator": "@flexiseat.us", "metric": "387 ألف مشاهدة",
                              "caption": "نسخة أخرى من خطاف التحذير بدون ظهور",
                              "file": "assets/ev/faceless-fanatic-flexiseat.jpg", "source_url": FAN},
                             {"creator": "@pip.and.puddle", "metric": "381 ألف مشاهدة",
                              "caption": "نسخة ثالثة من خطاف التحذير بدون ظهور",
                              "file": "assets/ev/faceless-fanatic-pipandpuddle.jpg", "source_url": FAN}]}])},
]

added = 0
for it in new:
    if it["slug"] not in have:
        items.append(it)
        added += 1
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("added", added, "total", len(items))
