# -*- coding: utf-8 -*-
"""28 December 2026 edition: Retroid Pocket Flip 3, Cloud Town, Hasina's return."""
import json, os
from PIL import Image

REPO = "/tmp/d6"
P = os.path.join(REPO, "data/items.json")
items = json.load(open(P, encoding="utf-8"))
D = "2026-12-28"
S = "/downloads/"

RETROID = "https://www.goretroid.com/products/retroid-pocket-flip-3-handheld"
GIZMO = "https://www.gizmochina.com/2026/12/27/retroid-pocket-flip-3-gaming-handheld-launched-specs-price/"
STEAM = "https://store.steampowered.com/app/5704650/"
AP = "https://apnews.com/article/bangladesh-sheikh-hasina-return-india-0792fda17e9416a24e32b97669751553"
AFP = "https://www.afp.com/en/ousted-pm-hasina-faces-arrest-if-she-returns-bangladesh-prosecutor-says"
DS = "https://www.thedailystar.net/news/crime-justice/news/law-enforcers-act-court-orders-if-hasina-returns-4371351"


def cover(slug, src):
    im = Image.open(src).convert("RGB")
    k = max(1200 / im.width, 630 / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    left = max(0, (im.width - 1200) // 2)
    top = max(0, (im.height - 630) // 2)
    im = im.crop((left, top, left + 1200, top + 630))
    rel = f"assets/img/{slug}.jpg"
    im.save(os.path.join(REPO, rel), "JPEG", quality=86, optimize=True)
    return rel


def shot(slug, src, source_url, source_name, credit, caption):
    im = Image.open(src).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    rel = f"assets/ev/{slug}-obj.jpg"
    im.save(os.path.join(REPO, rel), "JPEG", quality=84, optimize=True)
    return {"file": rel, "source_url": source_url, "source_name": source_name,
            "credit": credit, "caption": caption, "captured_at": D}


retroid = {
 "id": "products-retroid-pocket-flip-3-2026-12-27",
 "slug": "products-retroid-pocket-flip-3-2026-12-27",
 "kind": "منتج",
 "title": "Retroid Pocket Flip 3: كونسول أندرويد قابل للطى بشاشة AMOLED 1080p بمعدل 120 هرتز",
 "seo_title": "Retroid Pocket Flip 3 كونسول أندرويد قابل للطى | قناص الجديد",
 "seo_desc": "Retroid أعلنت Pocket Flip 3 بشاشة 6 بوصة AMOLED 1080p بمعدل 120 هرتز ومعالج QCS8550 و12 جيجابايت رام، بسعر 289 دولاراً والشحن من أواخر يناير.",
 "excerpt": "Retroid أعلنت Pocket Flip 3: كونسول أندرويد بتصميم قابل للطى، شاشة 6 بوصة AMOLED بدقة 1080p ومعدل 120 هرتز، معالج QCS8550 وذاكرة 12 جيجابايت، وسعر يبدأ من 289 دولاراً. صفحة المتجر تقول إن الطلب المسبق لم يُفتح بعد والشحن من أواخر يناير.",
 "category": "products", "subcategory": "إلكترونيات", "date": D, "event_date": "2026-12-27",
 "body": [
  {"h": "ما أعلنته الشركة", "p": [
   "صفحة المنتج على متجر Retroid الرسمي تحمل اسم Retroid Pocket Flip 3 بسعر 289 دولاراً للنسخة الأساسية، وحالتها الآن «SOLD OUT» أي أن الطلب لم يُفتح بعد.",
   "ثلاث نسخ بحسب الصفحة: Base بذاكرة 128 جيجابايت، وPro بـ256، وMax بـ512، وكلها بذاكرة عشوائية 12 جيجابايت. والألوان خمسة: أسود وGC و16Bit وClear Purple وPKM Yellow.",
   "الصفحة تقول إن الشحن يبدأ من أواخر يناير، وإن كود «FLIP3SAVE$10» يخصم عشرة دولارات من أي نسخة."]},
  {"h": "المواصفات كما كتبتها الصفحة", "p": [
   "المعالج QCS8550 بتكوين CPU من نواة GoldPlus بتردد 3.2 جيجاهرتز وأربع نواحٍ Gold بتردد 2.8 وثلاث Silver بتردد 2.0، وكرت رسوميات Adreno 740 بتردد 680 ميجاهرتز.",
   "الشاشة 6 بوصة AMOLED بدقة 1080p ومعدل تحديث 120 هرتز، والتبريد نشط، والبطارية 5500 مللي أمبير.",
   "التخزين UFS 3.1 مع منفذ كارت ذاكرة، ونظام التشغيل أندرويد 13، وواي فاي 7 وبلوتوث 5.3، وعصا تحكم بمستشعرات هول، وأزرار L2 وR2 تناظرية."]},
  {"h": "ما أضافه الخبر", "p": [
   "موقع Gizmochina نشر في 27 ديسمبر 2026 أن الجهاز يزن 345 جراماً مقابل 302 جراماً للنسخة السابقة، وأن الشاشة كبرت من 5.5 بوصة بمعدل 60 هرتز في Pocket Flip 2 إلى 6 بوصات بمعدل 120 هرتز.",
   "الموقع ذكر أن الطلب المسبق يفتح في 28 ديسمبر الساعة 8:30 مساءً بتوقيت الساحل الشرقي الأمريكي، وأن الشحنات تبدأ في أواخر يناير 2027."]},
  {"h": "ما لم يُثبت بعد", "p": [
   "لا توجد مراجعة مستقلة للجهاز ولا أرقام أداء منشورة، وكل ما ورد أعلاه من الشركة نفسها أو من خبر صحفي عنها.",
   "لم نُجرِّب الجهاز، ولا نعرف أداء المحاكيات عليه ولا حرارة الجسم تحت حمل ثقيل.",
   "توقيت فتح الطلب المسبق من الخبر لا من صفحة المتجر، ولم نتأكد من تنفيذه."]}],
 "facts": [
  {"k": "الشركة", "v": "Retroid"},
  {"k": "السعر", "v": "289 دولاراً للنسخة الأساسية"},
  {"k": "الشاشة", "v": "6 بوصة AMOLED، 1080p، 120 هرتز"},
  {"k": "المعالج", "v": "Qualcomm QCS8550"},
  {"k": "الذاكرة", "v": "12 جيجابايت LPDDR5x"},
  {"k": "التخزين", "v": "UFS 3.1 بسعة 128 أو 256 أو 512 جيجابايت"},
  {"k": "النظام", "v": "أندرويد 13"},
  {"k": "الشحن", "v": "من أواخر يناير 2027"}],
 "links": [
  {"label": "صفحة Retroid Pocket Flip 3 على متجر الشركة", "url": RETROID, "checked_at": D},
  {"label": "خبر Gizmochina عن الإعلان — 27 ديسمبر 2026", "url": GIZMO, "checked_at": D}],
 "sources": [
  {"name": "Retroid — صفحة منتج Pocket Flip 3، المواصفات والسعر", "url": RETROID},
  {"name": "Gizmochina — Retroid launches Pocket Flip 3، 27 ديسمبر 2026", "url": GIZMO}],
 "tags": ["كونسول", "أندرويد", "ريترو", "أجهزة"],
 "verified": True, "status": "موثق",
 "image": {"kind": "screenshot", "src_url": RETROID, "referer": RETROID, "source_page": RETROID,
           "source_name": "Retroid", "credit": "لقطة شاشة: قناص الجديد — Retroid",
           "license": "لقطة من صفحة منتج منشورة، مستخدمة مع الإسناد",
           "alt": "صفحة Retroid Pocket Flip 3 وفيها السعر 289 دولاراً وحالة SOLD OUT وقائمة المواصفات",
           "crop": "cover", "file": None},
 "shots": [shot("products-retroid-pocket-flip-3-2026-12-27", S + "cloud-browser-20261228-050809.png",
                RETROID, "Retroid",
                "لقطة شاشة: قناص الجديد — Retroid",
                "صفحة Pocket Flip 3 على متجر Retroid: السعر 289 دولاراً والحالة SOLD OUT")],
}

cloud = {
 "id": "games-cloud-town-ai-datacenter-2026-12-28",
 "slug": "games-cloud-town-ai-datacenter-2026-12-28",
 "kind": "لعبة",
 "title": "Cloud Town: لعبة إدارة تبني فيها مركز بيانات ذكاء اصطناعي وسط بلدة لا تريده",
 "seo_title": "Cloud Town لعبة إدارة مركز بيانات ذكاء اصطناعي | قناص الجديد",
 "seo_desc": "لعبة Cloud Town: AI Data Center Tycoon صدرت على Steam في 28 ديسمبر 2026 بسعر 6.99 دولاراً بعد خصم 30%، وفيها تدير قاعات خوادم وتبريد وكهرباء وسط بلدة غاضبة.",
 "excerpt": "Cloud Town: AI Data Center Tycoon لعبة إدارة ساخرة صدرت على Steam بتاريخ 28 ديسمبر 2026: تبني قاعات ذكاء اصطناعي وتسحب الكابلات وتحافظ على تبريد الرفوف والكهرباء، وتحاول في الوقت نفسه أن تُبقي البلدة فى صفك. سعرها 6.99 دولاراً بخصم 30%، والمطوّر Owner Games.",
 "category": "games", "subcategory": "كمبيوتر وكونسول", "date": D, "event_date": "2026-12-28",
 "body": [
  {"h": "ما تقوله صفحة المتجر", "p": [
   "صفحة اللعبة على Steam تحمل عنوان Cloud Town: AI Data Center Tycoon وتاريخ إصدار 28 ديسمبر 2026، والمطوّر والناشر Owner Games.",
   "الوصف الرسمي: «الكل يريد الذكاء الاصطناعي، ولا أحد يريد المبنى المجاور. أدر ذلك المبنى: رتّب قاعات الذكاء الاصطناعي، واسحب الكابلات، وحافظ على برودة الرفوف والكهرباء، وأبقِ البلدة فى صفك ما دامت الطفرة مستمرة. لعبة إدارة ساخرة لمركز بيانات ذكاء اصطناعي تبدأ من جراج مستأجر».",
   "السعر 9.99 دولارات وعليها خصم 30% فيصبح 6.99 دولارات، والصفحة تقول إن اللعبة لم تحصل على تقييمات مستخدمين بعد، وإنها للاعب واحد وتدعم إنجازات Steam والحفظ السحابي."]},
  {"h": "لماذا تهم", "p": [
   "مراكز البيانات صارت الموضوع الأكثر جدلاً في 2026: الكهرباء والمياه وضوضاء المولدات وأسعار الأراضي، وكلها تُطرح في اللعبة كمشكلة إدارة لا كخبر.",
   "الألعاب التي تحوّل موضوعاً تقنياً ساخناً إلى نظام لعب قليلة، وهذه واحدة من أول ما ظهر بعد موجة مراكز البيانات نفسها.",
   "السعر منخفض (6.99 دولارات) والحجم صغير، فالمخاطرة في التجربة قليلة."]},
  {"h": "ما لم يُثبت بعد", "p": [
   "لا مراجعات ولا تقييمات مستخدمين على الصفحة وقت النشر، ولم نلعبها، فلا نعرف عمق نظام الإدارة ولا جودة التوازن.",
   "صفحة المتجر لا تذكر مدة اللعب ولا المحتوى بعد الإصدار.",
   "تاريخ الإصدار المعلن على الصفحة هو 28 ديسمبر 2026، ولم نتأكد من لحظة فتح التحميل فعلياً."]}],
 "facts": [
  {"k": "الاسم", "v": "Cloud Town: AI Data Center Tycoon"},
  {"k": "المطوّر والناشر", "v": "Owner Games"},
  {"k": "تاريخ الإصدار", "v": "28 ديسمبر 2026"},
  {"k": "السعر", "v": "9.99 دولارات، بخصم 30% = 6.99 دولارات"},
  {"k": "المنصة", "v": "Steam — ويندوز"},
  {"k": "النمط", "v": "لاعب واحد، إدارة وبناء"},
  {"k": "التقييمات", "v": "لا يوجد بعد"}],
 "links": [
  {"label": "صفحة Cloud Town على Steam", "url": STEAM, "checked_at": D}],
 "sources": [
  {"name": "Steam — Cloud Town: AI Data Center Tycoon، صفحة المتجر", "url": STEAM}],
 "tags": ["ألعاب", "إدارة", "ذكاء اصطناعي", "Steam"],
 "verified": True, "status": "موثق",
 "image": {"kind": "screenshot", "src_url": STEAM, "referer": STEAM, "source_page": STEAM,
           "source_name": "Steam", "credit": "لقطة شاشة: قناص الجديد — Steam",
           "license": "لقطة من صفحة متجر منشورة، مستخدمة مع الإسناد",
           "alt": "صفحة Cloud Town على Steam وفيها تاريخ الإصدار 28 Dec 2026 والمطوّر Owner Games",
           "crop": "cover", "file": None},
 "shots": [shot("games-cloud-town-ai-datacenter-2026-12-28", S + "cloud-browser-20261228-050847.png",
                STEAM, "Steam", "لقطة شاشة: قناص الجديد — Steam",
                "صفحة Cloud Town على Steam: تاريخ الإصدار 28 ديسمبر 2026")],
}

hasina = {
 "id": "world-hasina-return-bangladesh-2026-12-28",
 "slug": "world-hasina-return-bangladesh-2026-12-28",
 "kind": "خبر",
 "title": "بنغلاديش في حالة استنفار قبل عودة الشيخة حسينة الموعودة والنيابة تحذّر من القبض عليها فور وصولها",
 "seo_title": "الشيخة حسينة تعلن عودتها وبنغلاديش تستنفر | قناص الجديد",
 "seo_desc": "الشيخة حسينة أعلنت عودتها إلى بنغلاديش يوم 28 ديسمبر 2026 رغم حكم الإعدام الصادر عليها غيابياً، والنيابة قالت إنها ستُقبض عليها فور وصولها، والحدود في حالة استنفار.",
 "excerpt": "الشيخة حسينة أعلنت أنها ستعود إلى بنغلاديش يوم الاثنين 28 ديسمبر 2026 رغم حكم الإعدام الصادر عليها غيابياً في crimes ضد الإنسانية، والنيابة العامة قالت إنها ستُقبض عليها فور وصولها. الحدود مع الهند عند معبر بيترابول-بينابول في حالة استنفار، وحزبها دعا أنصاره للاحتشاد.",
 "category": "news-trends", "subcategory": "العالم", "date": D, "event_date": "2026-12-28",
 "body": [
  {"h": "ما أعلنه حزبها", "p": [
   "أسوشيتد برس نقلت في 28 ديسمبر 2026 أن الشيخة حسينة أعلنت عزمها العودة إلى بنغلاديش يوم الاثنين، حيث صدر عليها حكم بالإعدام.",
   "حزب رابطة عوامي قال على الشبكات الاجتماعية إن حسينة ستتوجه إلى معبر بيترابول-بينابول الحدودي بين الهند وبنغلاديش، ودعا أنصارها إلى الاحتشاد لاستقبالها.",
   "الصحفيون المرافقون للوكالة شاهدوا تشديدات أمنية كثيفة على الجانب البنغلاديشي، ووسائل إعلام هندية تحدثت عن حضور كثيف لقوات الحدود الهندية."]},
  {"h": "خلفية الحكم", "p": [
   "حسينة تبلغ 79 عاماً، وتعيش في المنفى في الهند منذ أكثر من عامين بعد الإطاحة بها في انتفاضة شعبية في أغسطس 2024.",
   "محكمة خاصة نظرت قضيتها غيابياً وأصدرت حكماً بالإعدام بتهمة الجرائم ضد الإنسانية في مئات الوفيات خلال الانتفاضة، وهي تنفي التهم وتصف المحكمة بأنها محكمة صورية.",
   "بنغلاديش تطالب الهند بتسليمها، وحسينة قالت مراراً إنها ستعود طوعاً رغم خطر الاعتقال والإعدام."]},
  {"h": "ما قالته السلطات", "p": [
   "وكالة فرانس برس نقلت في 27 ديسمبر عن المدعي العام البنغلاديشي محمد أمين الإسلام تحذيره من أن حسينة ستُقبض عليها فور عودتها، وذلك قبل يوم من الموعد المعلن، مع تشديد أمني على الحدود.",
   "صحيفة ذا ديلي ستار نقلت في 28 ديسمبر عن مفوّض هيئة مكافحة الفساد سجاد حسين بهويان أن أجهزة إنفاذ القانون ستتصرف وفق أحكام المحاكم، وأن الهيئة لا تحتاج إلى تعليمات جديدة لأن الأحكام صادرة بالفعل في قضاياها.",
   "المفوض قال إن المسؤولين في الدوائر المعنية في حالة تأهب وتنسيق مستمر مع أجهزة إنفاذ القانون، وإن أي محكوم عليه يمكنه الاستئناف."]},
  {"h": "ما لم يُثبت بعد", "p": [
   "لم تكن حسينة قد عبرت الحدود وقت كتابة الخبر، ولا نعرف إن كانت ستنفّذ العبور فعلاً أم تتراجع في اللحظة الأخيرة.",
   "لا معلومات مؤكدة عن توقيت العبور ولا عن المسار، وكل ما نُشر عنه مصدره تصريحات الحزب أو وسائل إعلام.",
   "لم يصدر تعليق رسمي من الحكومة الهندية على العبور المحتمل وقت النشر."]}],
 "facts": [
  {"k": "الحدث", "v": "عودة معلنة للشيخة حسينة إلى بنغلاديش"},
  {"k": "التاريخ المعلن", "v": "28 ديسمبر 2026"},
  {"k": "العمر", "v": "79 عاماً"},
  {"k": "الحكم", "v": "إعدام غيابي بجرائم ضد الإنسانية"},
  {"k": "المعبر", "v": "بيترابول-بينابول بين الهند وبنغلاديش"},
  {"k": "المنفى", "v": "الهند منذ أغسطس 2024"}],
 "links": [
  {"label": "خبر أسوشيتد برس عن إعلان العودة — 28 ديسمبر 2026", "url": AP, "checked_at": D},
  {"label": "خبر فرانس برس عن تحذير النيابة — 27 ديسمبر 2026", "url": AFP, "checked_at": D},
  {"label": "ذا ديلي ستار: إنفاذ القانون سيتصرف بأحكام المحاكم — 28 ديسمبر 2026", "url": DS, "checked_at": D}],
 "sources": [
  {"name": "AP — Bangladesh's ousted PM Hasina vows return despite death sentence، 28 ديسمبر 2026", "url": AP},
  {"name": "AFP — Ousted PM Hasina faces arrest if she returns، 27 ديسمبر 2026", "url": AFP},
  {"name": "The Daily Star — Law enforcers to act on court orders if Hasina returns، 28 ديسمبر 2026", "url": DS}],
 "tags": ["بنغلاديش", "الشيخة حسينة", "العالم"],
 "verified": True, "status": "موثق",
 "image": {"kind": "screenshot", "src_url": AP, "referer": AP, "source_page": AP,
           "source_name": "AP News", "credit": "لقطة شاشة: قناص الجديد — AP News",
           "license": "لقطة من صفحة خبر منشورة، مستخدمة مع الإسناد",
           "alt": "صفحة أسوشيتد برس وفيها عنوان خبر عودة الشيخة حسينة وصورة لقوات حرس الحدود البنغلاديشية",
           "crop": "cover", "file": None},
 "shots": [shot("world-hasina-return-bangladesh-2026-12-28", S + "cloud-browser-20261228-050740.png",
                AP, "AP News", "لقطة شاشة: قناص الجديد — AP News",
                "صفحة AP News: عنوان الخبر وصورة لقوات حرس الحدود عند معبر بيترابول-بينابول")],
}

new = [retroid, cloud, hasina]
for it in new:
    it["image"]["file"] = cover(it["slug"], it["shots"][0]["file"] and os.path.join(REPO, it["shots"][0]["file"]))
    assert it["slug"] not in {x["slug"] for x in items}, it["slug"]
items.extend(new)
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("items now:", len(items))
for it in new:
    print(it["slug"], "|", it["category"], "|", it["status"], "|", it["image"]["file"],
          "| seo_title", len(it["seo_title"]), "| seo_desc", len(it["seo_desc"]))
