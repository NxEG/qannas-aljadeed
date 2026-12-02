# -*- coding: utf-8 -*-
"""Edition 1, batch 5: two foreign albums, the Toyota launch, Omaima Talib's O3.

Captures are the pipeline agent's from here: every item records the exact page to
capture and what the shot should show, in evidence.pending_shots, and carries no
capture of ours yet.
"""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
have = {i["slug"] for i in items}
D = "2026-12-02"


def pending(url, caption):
    return [{"source_url": url, "credit": "لقطة شاشة: قناص الجديد", "caption": caption,
             "status": "pending", "requested_by": "content", "requested_at": D}]


def ev(url, caption):
    return {"checked_at": D, "shots": [], "pending_shots": pending(url, caption)}


def cover(slug, page, name, alt, kind="source"):
    if kind == "source":
        return {"kind": "source", "src_url": page, "referer": page, "source_page": page,
                "source_name": name, "credit": f"صورة: {name}",
                "license": "صورة المصدر، مستخدمة مع الإسناد", "alt": alt,
                "crop": "cover", "file": f"assets/img/{slug}.jpg"}
    return {"kind": "screenshot", "src_url": page, "referer": page, "source_page": page,
            "source_name": name, "credit": "لقطة شاشة: قناص الجديد من الصفحة المصدر",
            "license": "لقطة شاشة لصفحة المصدر", "captured": D, "alt": alt,
            "crop": "cover", "file": f"assets/img/{slug}.jpg"}


new = []

U2 = "https://www.rollingstone.com/music/music-album-reviews/u2-carnaval-de-luz-album-review-1235645569/"
new.append({
    "id": "music-u2-carnaval-de-luz", "slug": "music-u2-carnaval-de-luz", "kind": "ألبوم",
    "title": "U2 تعود بألبومها السادس عشر «Carnaval de Luz»: أول موسيقى أصلية في نحو عشر سنوات",
    "seo_title": "U2 وألبوم Carnaval de Luz: أول ألبوم أصلي في عشر سنوات | قناص الجديد",
    "seo_desc": "U2 طرحت ألبومها السادس عشر Carnaval de Luz، أول ألبوم موسيقى أصلية لها في نحو عشر سنوات، ومراجعة رولينج ستون تصفه بعودة الروح إلى الفرقة.",
    "excerpt": "المراجعة تضع الألبوم في مواجهة سؤال عمره عقود: هل وصلت الفرقة إلى خط النهاية؟ وتجيب بأن ألبومها السادس عشر يقول إن الوقت لم يفت.",
    "category": "foreign-music", "subcategory": "ألبومات", "date": D, "event_date": "2026-11-08",
    "body": [
        {"h": "الألبوم", "p": [
            "Carnaval de Luz هو الألبوم السادس عشر لفرقة U2، وأول ألبوم موسيقى أصلية لها في نحو عشر سنوات، بحسب مراجعة رولينج ستون المنشورة في 8 نوفمبر 2026."]},
        {"h": "الفكرة", "p": [
            "المراجعة تقول إن الفكرة المركزية للألبوم هي «لم يفت الوقت»: لم يفت وقت الحفلة، ولم يفت وقت المحاولة. وهي فكرة تُقرأ في سياق فرقة تعمل منذ عقود وتواجه سؤال العمر نفسه."]},
        {"h": "لماذا تقرأ المراجعة", "p": [
            "المراجعة تفتح بمشهد من فيلم Rattle and Hum عام 1988 حيث يتحدث بي بي كينغ مع بونو عن العمر والموقع في الحياة، ثم تعيد السؤال على أعضاء الفرقة اليوم. هذا السياق هو ما يجعل حكمها على الألبوم أكثر من تقييم موسيقي."]},
    ],
    "facts": [
        {"k": "الألبوم", "v": "Carnaval de Luz"},
        {"k": "الترتيب", "v": "السادس عشر في مسيرة الفرقة"},
        {"k": "الأولوية", "v": "أول موسيقى أصلية في نحو 10 سنوات"},
        {"k": "الفكرة المركزية", "v": "«لم يفت الوقت»"},
        {"k": "تاريخ المراجعة", "v": "8 نوفمبر 2026"}],
    "links": [{"label": "المراجعة — Rolling Stone", "url": U2, "checked": D}],
    "sources": [{"name": "Rolling Stone — مراجعة Carnaval de Luz، 8 نوفمبر 2026", "url": U2}],
    "tags": ["U2", "ألبوم", "موسيقى أجنبية"],
    "verified": True, "notes": "الوصف مبني على المراجعة؛ لم نستمع للألبوم ولا ننشر تقييماً من عندنا.",
    "cover": ["ألبوم"], "published": D, "status": "موثق",
    "image": cover("music-u2-carnaval-de-luz", U2, "Rolling Stone",
                   "غلاف ألبوم U2 الجديد Carnaval de Luz كما نشرته مراجعة رولينج ستون"),
    "evidence": ev(U2, "صفحة مراجعة ألبوم U2 في رولينج ستون بعنوانها وتاريخ نشرها")})

SNOH = "https://pitchfork.com/reviews/albums/snoh-aalegra-legendary-love/"
new.append({
    "id": "music-snoh-aalegra-legendary-love", "slug": "music-snoh-aalegra-legendary-love", "kind": "ألبوم",
    "title": "Snoh Aalegra في «Legendary Love»: فانك مينيابوليس وألبوم عن حالة الوله",
    "seo_title": "Snoh Aalegra وألبوم Legendary Love: مراجعة Pitchfork | قناص الجديد",
    "seo_desc": "المغنية السويدية الإيرانية Snoh Aalegra تطرح Legendary Love بأصوات فانك مينيابوليس، وألبوم تصفه بأنه عن الوله العميق: ماذا لو؟ مراجعة Pitchfork في 17 نوفمبر 2026.",
    "excerpt": "المراجعة تقول إنها على ألبومها الجديد تسحب من صوت مينيابوليس مباشرة أكثر من أي وقت، وتصف الألبوم بأنه عن علاقة شديدة لا تصل إلى شيء مستقر.",
    "category": "foreign-music", "subcategory": "ألبومات", "date": D, "event_date": "2026-11-17",
    "body": [
        {"h": "من هي", "p": [
            "Snoh Aalegra مغنية R&B سويدية إيرانية تعمل بعيداً عن قمة البوب السائد، وقد بنت جمهورها بألبومات تعتمد على الفانك والروح أكثر من اللحن الجاهز."]},
        {"h": "الصوت", "p": [
            "المراجعة تقول إن موسيقاها حملت دائماً عناصر فانك، لكنها في Legendary Love تسحب من صوت مينيابوليس والطبقة الفانكية الكثيفة بشكل مباشر أكثر من قبل."]},
        {"h": "الموضوع", "p": [
            "الألبوم يوثّق علاقة عاطفية شديدة لا تزهر إلى شيء ثابت، وتنقل المراجعة عنها وصفها له بأنه ألبوم عن الوله العميق: «ماذا لو؟». هذا السؤال هو محور الألبوم لا مجرد عنوان."]},
    ],
    "facts": [
        {"k": "الألبوم", "v": "Legendary Love"},
        {"k": "الفنانة", "v": "Snoh Aalegra"},
        {"k": "الأصل", "v": "سويدية إيرانية"},
        {"k": "الصوت", "v": "فانك مينيابوليس وR&B"},
        {"k": "الموضوع", "v": "الوله وحالة «ماذا لو»"},
        {"k": "تاريخ المراجعة", "v": "17 نوفمبر 2026"}],
    "links": [{"label": "المراجعة — Pitchfork", "url": SNOH, "checked": D}],
    "sources": [{"name": "Pitchfork — مراجعة Legendary Love، 17 نوفمبر 2026", "url": SNOH}],
    "tags": ["R&B", "ألبوم", "موسيقى أجنبية"],
    "verified": True, "notes": "الوصف من المراجعة؛ لم نضع تقييماً رقمياً لأن النص الذي قرأناه لم يظهر فيه.",
    "cover": ["ألبوم"], "published": D, "status": "موثق",
    "image": cover("music-snoh-aalegra-legendary-love", SNOH, "Pitchfork",
                   "غلاف ألبوم Snoh Aalegra الجديد Legendary Love كما نشرته مراجعة Pitchfork"),
    "evidence": ev(SNOH, "صفحة مراجعة ألبوم Snoh Aalegra في Pitchfork بعنوانها وتاريخها")})

TOY = "https://www.egypttelegraph.com/article/300374/%D8%A8%D9%8A%D9%86%D9%87%D8%A7-%D9%87%D8%A7%D9%8A%D9%84%D9%83%D8%B3-%D9%88%D9%84%D8%A7%D9%86%D8%AF-%D9%83%D8%B1%D9%88%D8%B2%D8%B1-FJ-%D8%AA%D9%88%D9%8A%D9%88%D8%AA%D8%A7-%D8%A5%D9%8A%D8%AC%D9%8A%D8%A8%D8%AA"
new.append({
    "id": "car-toyota-egypt-5", "slug": "car-toyota-egypt-5", "kind": "إطلاق",
    "title": "تويوتا إيجيبت تطرح خمسة طرازات SUV و4x4 في مصر: هايلكس ولاند كروزر FJ جديدان كلياً",
    "seo_title": "تويوتا تطرح 5 طرازات في مصر بينها هايلكس ولاند كروزر FJ | قناص الجديد",
    "seo_desc": "تويوتا إيجيبت أعلنت خمسة طرازات في فئتي SUV والدفع الرباعي، بينها هايلكس الجديدة كلياً ولاند كروزر FJ الجديد كلياً، في حدث بكايرو فستيفال سيتي.",
    "excerpt": "الحدث حمل شعار «خمس أيقونات.. روح مغامرة واحدة»، وشهد الظهور الأول في مصر لطرازي هايلكس ولاند كروزر FJ الجديدين كلياً.",
    "category": "cars", "subcategory": "جديد السوق المصري", "date": D, "event_date": "2026-11-30",
    "body": [
        {"h": "ما أُعلن", "p": [
            "عززت تويوتا إيجيبت حضورها في فئتي السيارات الرياضية متعددة الاستخدامات SUV والدفع الرباعي AWD بمجموعة من خمسة طرازات، بينها هايلكس الجديدة كلياً ولاند كروزر FJ الجديد كلياً."]},
        {"h": "الحدث", "p": [
            "الإعلان جاء في حدث أقامته مجموعة شركات تويوتا إيجيبت في معرضها بكايرو فستيفال سيتي تحت شعار «خمس أيقونات.. روح مغامرة واحدة»، وشهد الظهور الأول في مصر للطرازين الجديدين."]},
        {"h": "سياق العلامة", "p": [
            "الحدث يتزامن مع مرور 75 عاماً على انطلاق سلسلة لاند كروزر مع طراز تويوتا BJ عام 1951، وهو السياق الذي يفسر اختيار الطرازات في هذا التوقيت."]},
    ],
    "facts": [
        {"k": "عدد الطرازات", "v": "خمسة"},
        {"k": "الأبرز", "v": "هايلكس ولاند كروزر FJ جديدان كلياً"},
        {"k": "الفئات", "v": "SUV و4x4"},
        {"k": "المكان", "v": "كايرو فستيفال سيتي"},
        {"k": "الشعار", "v": "«خمس أيقونات.. روح مغامرة واحدة»"},
        {"k": "مناسبة", "v": "75 عاماً على لاند كروزر"}],
    "links": [{"label": "الخبر — تليجراف مصر", "url": TOY, "checked": D}],
    "sources": [{"name": "تليجراف مصر — تويوتا تطرح 5 طرازات، 30 نوفمبر 2026", "url": TOY}],
    "tags": ["تويوتا", "سيارات", "هايلكس", "لاند كروزر"],
    "verified": True, "notes": "الخبر ينشر الطرازات والحدث؛ الأسعار لم تكن في النص الذي قرأناه فلم نضعها.",
    "cover": ["سيارة"], "published": D, "status": "موثق",
    "image": cover("car-toyota-egypt-5", TOY, "تليجراف مصر",
                   "سيارات تويوتا الجديدة خلال حدث الإطلاق في كايرو فستيفال سيتي"),
    "evidence": ev(TOY, "صفحة خبر إطلاق تويوتا خمسة طرازات في مصر بعنوانه وتاريخه")})

OM = "https://www.almasryalyoum.com/news/details/4414327"
new.append({
    "id": "music-omaima-talib-o3", "slug": "music-omaima-talib-o3", "kind": "ألبوم",
    "title": "أميمة طالب تطرح «O3.. أمل من البشر» على ثلاث مراحل: 20 أغنية و12 كليباً",
    "seo_title": "أميمة طالب وألبوم O3: 20 أغنية و12 كليباً على 3 مراحل | قناص الجديد",
    "seo_desc": "المطربة التونسية أميمة طالب تطرح ألبومها «O3.. أمل من البشر» بـ20 أغنية و12 كليباً على ثلاث مراحل، بدأت أولها في 15 نوفمبر بست أغنيات دفعة واحدة.",
    "excerpt": "المرحلة الأولى صدرت في 15 نوفمبر بست أغنيات دفعة واحدة وتصدرت الترند في السعودية، والملحن ياسر بوعلي يشرف على المشروع ولحّن 14 من عشرين أغنية.",
    "category": "arabic-music", "subcategory": "ألبومات جديدة", "date": D, "event_date": "2026-11-19",
    "body": [
        {"h": "شكل الإصدار", "p": [
            "تخوض أميمة طالب تجربة موسيقية جديدة بألبوم «O3.. أمل من البشر» الذي يضم 20 أغنية، وتقرر طرحه على ثلاث مراحل، مع 12 كليباً."]},
        {"h": "المرحلة الأولى", "p": [
            "بدأت أولى المراحل يوم 15 نوفمبر بطرح ست أغنيات دفعة واحدة، منها «أمل من البشر» و«ما نسيت» و«خذت مني» و«لا تعذربني» و«آمنت بالله»، وتصدرت الأغنيات الترند في المملكة العربية السعودية بحسب الخبر."]},
        {"h": "من يقف خلف المشروع", "p": [
            "يحمل الألبوم بصمة الملحن ياسر بوعلي الذي يتولى الإشراف الموسيقي على المشروع كاملاً، ووضع ألحان 14 أغنية من إجمالي العشرين، في تجربة تستهدف هوية موسيقية متماسكة لا مجموعة أغانٍ منفصلة."]},
    ],
    "facts": [
        {"k": "الألبوم", "v": "O3.. أمل من البشر"},
        {"k": "عدد الأغاني", "v": "20 أغنية"},
        {"k": "الكليبات", "v": "12 كليباً"},
        {"k": "مراحل الطرح", "v": "ثلاث مراحل"},
        {"k": "المرحلة الأولى", "v": "6 أغنيات في 15 نوفمبر"},
        {"k": "ألحان ياسر بوعلي", "v": "14 من 20"}],
    "links": [{"label": "الخبر — المصري اليوم", "url": OM, "checked": D}],
    "sources": [{"name": "المصري اليوم — ألبوم أميمة طالب O3، 19 نوفمبر 2026", "url": OM}],
    "tags": ["أميمة طالب", "ألبوم", "موسيقى عربية", "تونس"],
    "verified": True, "notes": "الترند كما نقله الخبر؛ لم نتحقق منه بأنفسنا.",
    "cover": ["ألبوم"], "published": D, "status": "موثق",
    "image": cover("music-omaima-talib-o3", OM, "المصري اليوم",
                   "المطربة التونسية أميمة طالب كما نشرتها صفحة الخبر عن ألبومها O3"),
    "evidence": ev(OM, "صفحة خبر ألبوم أميمة طالب O3 بعنوانها وتاريخ نشرها")})

added = 0
for it in new:
    if it["slug"] not in have:
        items.append(it)
        added += 1
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("added", added, "total", len(items))
print("capture-pending:", [i["slug"] for i in items if (i.get("evidence") or {}).get("pending_shots")])
