# -*- coding: utf-8 -*-
"""Edition 1, batch 4: two games, one car launch, one Arabic album. Four items."""
import json
import shutil

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
have = {i["slug"] for i in items}
D = "2026-12-02"

# Hela had no usable og:image on the page, so the cover is our own capture.
shutil.copy("assets/ev/game-hela-mice-magic-1.jpg", "assets/img/game-hela-mice-magic.jpg")

new = []

new.append({
    "id": "game-hela-mice-magic", "slug": "game-hela-mice-magic", "kind": "لعبة",
    "title": "Hela: of Mice & Magic — مغامرة فأر صغير في عالم مفتوح وتتوفر على Game Pass من يومها الأول",
    "seo_title": "Hela of Mice and Magic: مغامرة فأر في عالم مفتوح على Game Pass",
    "seo_desc": "لعبة Hela: of Mice & Magic مغامرة ثلاثية الأبعاد بعالم مفتوح عن فأر صغير في أساطير إسكندنافية، تتوفر على Xbox Game Pass من يوم الإصدار، وحصلت على 8.8/10 في أولى المراجعات.",
    "excerpt": "التأرجح بين الأشجار والتعلّق بالطيور للتنقل هو ما أشادت به المراجعات الأولى: اللعبة لا تمسك يد اللاعب كثيراً وتتركه يستكشف الغابات الشمالية بنفسه.",
    "category": "games", "subcategory": "كمبيوتر وكونسول", "date": D, "event_date": "2026-12-01",
    "body": [
        {"h": "ما هي", "p": [
            "Hela: of Mice & Magic مغامرة ثلاثية الأبعاد بعالم مفتوح تدور حول التعاون والشجاعة والاستكشاف، ويتحكم اللاعب فيها بفأر صغير في عالم مستوحى من الأساطير الإسكندنافية وأساطير السامي."]},
        {"h": "الحركة هي النجم", "p": [
            "أبرز ما أشاد به النقاد هو الإحساس بالحرية في التنقل: التأرجح بين الأشجار أو التعلّق بالطيور لاستكشاف الغابات الشمالية. اللعبة لا تمسك يد اللاعب كثيراً، وهو ما يمنح إحساساً بالاكتشاف بدل التوجيه."]},
        {"h": "المراجعات والتوفر", "p": [
            "أولى المراجعات إيجابية عموماً؛ موقع What's It Like? منحها 8.8 من 10 ووصفها بأنها من التجارب التي يصعب الابتعاد عنها. واللعبة متاحة على Xbox Game Pass من يوم الإصدار الأول."]},
    ],
    "facts": [
        {"k": "النوع", "v": "مغامرة ثلاثية الأبعاد بعالم مفتوح"},
        {"k": "البطل", "v": "فأر صغير"},
        {"k": "الإلهام", "v": "الأساطير الإسكندنافية والسامي"},
        {"k": "التوفر", "v": "Xbox Game Pass من اليوم الأول"},
        {"k": "تقييم What's It Like?", "v": "8.8/10"},
        {"k": "تاريخ الخبر", "v": "1 ديسمبر 2026"}],
    "links": [
        {"label": "الخبر — Big-N (بالعربية)",
         "url": "https://big-n.fr/ar/%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3/72915-%d9%87%d9%8a%d9%84%d8%a7-%d8%a3%d9%88%d9%81-%d9%85%d8%a7%d9%8a%d8%b3-%d9%85%d8%a7%d8%ac%d9%8a%d9%83-%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3-%d8%ac%d9%8a%d9%85-%d8%a8%d8%a7%d8%b3/", "checked": D}],
    "sources": [{"name": "Big-N — Hela: of Mice & Magic، 1 ديسمبر 2026",
                 "url": "https://big-n.fr/ar/%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3/72915-%d9%87%d9%8a%d9%84%d8%a7-%d8%a3%d9%88%d9%81-%d9%85%d8%a7%d9%8a%d8%b3-%d9%85%d8%a7%d8%ac%d9%8a%d9%83-%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3-%d8%ac%d9%8a%d9%85-%d8%a8%d8%a7%d8%b3/"}],
    "tags": ["ألعاب", "Game Pass", "مغامرة"],
    "verified": True, "notes": "التقييم منقول عن موقع What's It Like? كما نقله الخبر؛ لم نقرأ المراجعة الأصلية.",
    "cover": ["لعبة"], "published": D, "status": "موثق",
    "image": {"kind": "screenshot", "src_url": "https://big-n.fr/ar/%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3/72915-%d9%87%d9%8a%d9%84%d8%a7-%d8%a3%d9%88%d9%81-%d9%85%d8%a7%d9%8a%d8%b3-%d9%85%d8%a7%d8%ac%d9%8a%d9%83-%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3-%d8%ac%d9%8a%d9%85-%d8%a8%d8%a7%d8%b3/",
              "referer": "https://big-n.fr/", "source_page": "https://big-n.fr/ar/%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3/72915-%d9%87%d9%8a%d9%84%d8%a7-%d8%a3%d9%88%d9%81-%d9%85%d8%a7%d9%8a%d8%b3-%d9%85%d8%a7%d8%ac%d9%8a%d9%83-%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3-%d8%ac%d9%8a%d9%85-%d8%a8%d8%a7%d8%b3/",
              "source_name": "Big-N", "credit": "لقطة شاشة: قناص الجديد من صفحة الخبر",
              "license": "لقطة أخذناها بأنفسنا من الصفحة المصدر بتاريخ 2 ديسمبر 2026", "captured": D,
              "alt": "لقطة من صفحة خبر لعبة Hela of Mice and Magic تظهر عنوان الخبر وصورة من عالم اللعبة",
              "crop": "cover", "file": "assets/img/game-hela-mice-magic.jpg"},
    "evidence": {"checked_at": D, "shots": [{"file": "assets/ev/game-hela-mice-magic-1.jpg",
                 "source_url": "https://big-n.fr/ar/%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3/72915-%d9%87%d9%8a%d9%84%d8%a7-%d8%a3%d9%88%d9%81-%d9%85%d8%a7%d9%8a%d8%b3-%d9%85%d8%a7%d8%ac%d9%8a%d9%83-%d8%a5%d9%83%d8%b3-%d8%a8%d9%88%d9%83%d8%b3-%d8%ac%d9%8a%d9%85-%d8%a8%d8%a7%d8%b3/",
                 "credit": "لقطة شاشة: قناص الجديد",
                 "caption": "صفحة خبر Hela: of Mice & Magic كما ظهرت في المتصفح وقت الرصد",
                 "captured_at": D}]}})

new.append({
    "id": "game-aeterna-lucis", "slug": "game-aeterna-lucis", "kind": "لعبة",
    "title": "Aeterna Lucis: الجزء الثالث من سلسلة النور والظلام ومراجعة عربية تحكي قصته",
    "seo_title": "مراجعة Aeterna Lucis: الجزء الثالث من سلسلة Aeterna | قناص الجديد",
    "seo_desc": "Aeterna Lucis هو الجزء الثالث من سلسلة Aeterna: عالم منقسم بين ملك النور وملكة الظلام، وطفل بروح رمادية هو مفتاح التوازن. مراجعة عربية منشورة 1 ديسمبر 2026.",
    "excerpt": "اللعبة تبدأ من فكرة العالم المنقسم بين النور والظلام، ثم تضع في قلبها طفلاً بروح رمادية يمثل مفتاح استعادة التوازن، وتبني عليه رحلة ملكة النور.",
    "category": "games", "subcategory": "كمبيوتر وكونسول", "date": D, "event_date": "2026-12-01",
    "body": [
        {"h": "الحكاية", "p": [
            "تدور أحداث Aeterna Lucis، الجزء الثالث من سلسلة Aeterna، في عالم منقسم بين النور والظلام يمثلهما ملك الظلام وملكة النور. بعد سنوات من الحروب يقع الملك والملكة في قصة تجمعهما، ثم يخطف الملك الطفل الذي تمثل روحه الرمادية مفتاحاً محتملاً لاستعادة التوازن."]},
        {"h": "من أين تبدأ الرحلة", "p": [
            "من هنا تبدأ رحلة ملكة النور لجمع قطع تعيد بها التوازن، وهي البنية التي تبني عليها اللعبة تقدمها. المراجعة العربية المنشورة في 1 ديسمبر 2026 تتبع هذه الرحلة بالتفصيل."]},
        {"h": "ملاحظة على التوقيت", "p": [
            "المراجعة نفسها تبدأ من نكتة على منصة X عن تأجيل لعبة أخرى بسبب صدور Silksong، وهي سياق يوضح زحام نهاية العام على الإصدارات أكثر من كونها معلومة عن اللعبة."]},
    ],
    "facts": [
        {"k": "الجزء", "v": "الثالث في سلسلة Aeterna"},
        {"k": "العالم", "v": "منقسم بين النور والظلام"},
        {"k": "المفتاح", "v": "طفل بروح رمادية"},
        {"k": "تاريخ المراجعة", "v": "1 ديسمبر 2026"}],
    "links": [
        {"label": "المراجعة — ReGameIT (بالعربية)", "url": "https://regameit.com/aeterna-lucis-review/", "checked": D}],
    "sources": [{"name": "ReGameIT — مراجعة Aeterna Lucis، 1 ديسمبر 2026",
                 "url": "https://regameit.com/aeterna-lucis-review/"}],
    "tags": ["ألعاب", "مراجعة", "Aeterna"],
    "verified": True, "notes": "الوصف من المراجعة نفسها؛ التقييم الرقمي غير مذكور في النص الذي قرأناه فلم نضعه.",
    "cover": ["لعبة"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://regameit.com/aeterna-lucis-review/",
              "referer": "https://regameit.com/", "source_page": "https://regameit.com/aeterna-lucis-review/",
              "source_name": "ReGameIT", "credit": "صورة: ReGameIT",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "صورة من لعبة Aeterna Lucis تظهر عالم النور والظلام كما نشرتها المراجعة",
              "crop": "cover", "file": "assets/img/game-aeterna-lucis.jpg"},
    "evidence": {"checked_at": D, "shots": [{"file": "assets/ev/game-aeterna-lucis-1.jpg",
                 "source_url": "https://regameit.com/aeterna-lucis-review/",
                 "credit": "لقطة شاشة: قناص الجديد",
                 "caption": "صفحة مراجعة Aeterna Lucis كما ظهرت في المتصفح وقت الرصد",
                 "captured_at": D}]}})

new.append({
    "id": "car-mg-zs-2026", "slug": "car-mg-zs-2026", "kind": "إطلاق",
    "title": "إم جي ZS الجديدة في مصر: ثلاث فئات تبدأ من مليون و50 ألف جنيه",
    "seo_title": "أسعار وفئات إم جي ZS الجديدة في مصر 2026 | قناص الجديد",
    "seo_desc": "منصور إم جي أوتوموتيف أطلقت ZS الجديدة في مصر بثلاث فئات: COM بمليون و50 ألف جنيه وLUX بمليون و165 ألف جنيه، بحسب قائمة الأسعار المعلنة من الوكيل.",
    "excerpt": "الوكيل أعلن ثلاث فئات للتجهيزات، والفئة الأولى COM تبدأ من مليون و50 ألف جنيه، والفئة الثانية LUX بمليون و165 ألف جنيه.",
    "category": "cars", "subcategory": "جديد السوق المصري", "date": D, "event_date": "2026-11-25",
    "body": [
        {"h": "الفئات والأسعار", "p": [
            "أعلنت منصور إم جي أوتوموتيف، الوكيل الحصري لعلامة MG في مصر، عن النسخة الأحدث من ZS الـSUV العائلية بثلاث فئات تجهيز.",
            "تبدأ الأسعار من مليون و50 ألف جنيه لفئة COM، ومليون و165 ألف جنيه لفئة LUX، وفق القائمة المعلنة من الوكيل."]},
        {"h": "لماذا يهم", "p": [
            "ZS من أكثر الطرازات حضوراً في فئة الـSUV العائلية في مصر، وسعر الفئة الأولى هو الرقم الذي يقارن به المشتري المنافسين في الفئة نفسها."]},
        {"h": "ما لا يقوله الخبر", "p": [
            "الخبر ينشر الأسعار والفئات كما أعلنها الوكيل، لكنه لا ينشر مواصفات المحرك أو استهلاك الوقود لكل فئة في النص الذي قرأناه، لذلك لا نضع أرقاماً من عندنا."]},
    ],
    "facts": [
        {"k": "الفئة الأولى", "v": "COM — 1,050,000 جنيه"},
        {"k": "الفئة الثانية", "v": "LUX — 1,165,000 جنيه"},
        {"k": "عدد الفئات", "v": "ثلاث فئات تجهيز"},
        {"k": "الوكيل", "v": "منصور إم جي أوتوموتيف"},
        {"k": "تاريخ الخبر", "v": "25 نوفمبر 2026"}],
    "links": [
        {"label": "الخبر — مصراوي", "url": "https://www.masrawy.com/autos/autos_news/details/2026/11/25/3084354", "checked": D}],
    "sources": [{"name": "مصراوي — إطلاق إم جي ZS الجديدة، 25 نوفمبر 2026",
                 "url": "https://www.masrawy.com/autos/autos_news/details/2026/11/25/3084354"}],
    "tags": ["سيارات", "إم جي", "أسعار", "مصر"],
    "verified": True, "notes": "سعر الفئة الثالثة لم يظهر كاملاً في النص الذي قرأناه فلم نذكره.",
    "cover": ["سيارة"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://www.masrawy.com/autos/autos_news/details/2026/11/25/3084354",
              "referer": "https://www.masrawy.com/", "source_page": "https://www.masrawy.com/autos/autos_news/details/2026/11/25/3084354",
              "source_name": "مصراوي", "credit": "صورة: مصراوي",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "سيارة إم جي ZS الجديدة كما نشرتها صفحة الخبر في مصراوي",
              "crop": "cover", "file": "assets/img/car-mg-zs-2026.jpg"},
    "evidence": {"checked_at": D, "shots": [{"file": "assets/ev/car-mg-zs-2026-1.jpg",
                 "source_url": "https://www.masrawy.com/autos/autos_news/details/2026/11/25/3084354",
                 "credit": "لقطة شاشة: قناص الجديد",
                 "caption": "صفحة خبر إطلاق إم جي ZS الجديدة كما ظهرت في المتصفح وقت الرصد",
                 "captured_at": D}]}})

new.append({
    "id": "music-samira-matha-walaw", "slug": "music-samira-matha-walaw", "kind": "ألبوم",
    "title": "سميرة سعيد تطرح «ماذا ولو»: 14 أغنية وألبوم بصري بخمسة كليبات",
    "seo_title": "ألبوم سميرة سعيد ماذا ولو: 14 أغنية وألبوم بصري | قناص الجديد",
    "seo_desc": "سميرة سعيد طرحت ألبوم «ماذا ولو» بـ14 أغنية اختارتها من 30 إلى 40، بأسلوب الألبوم البصري: هوية بصرية لكل أغنية وخمسة كليبات كاملة، بعد تحضير عامين.",
    "excerpt": "الألبوم ثمرة تحضير استمر نحو عامين، وفيه 14 أغنية اختارتها سميرة سعيد من بين 30 و40 أغنية، ويُطرح على مرحلتين.",
    "category": "arabic-music", "subcategory": "ألبومات", "date": D, "event_date": "2026-11-15",
    "body": [
        {"h": "الألبوم", "p": [
            "طرحت سميرة سعيد ألبومها الجديد «ماذا ولو» بعد تحضير استمر نحو عامين، ويضم 14 أغنية اختارتها من بين 30 إلى 40 أغنية استمعت إليها خلال مرحلة الإعداد، على أن يُطرح على مرحلتين."]},
        {"h": "فكرة الألبوم البصري", "p": [
            "الألبوم مبني على فكرة الألبوم البصري: كل أغنية لها هوية وشكل بصري مختلف بدل بوستر واحد موحّد، وقد انتهت من تصوير خمسة كليبات كاملة."]},
        {"h": "من يعمل عليه", "p": [
            "يشارك في الألبوم شعراء منهم شادي نور ونادر عبد الله وتامر حسين وبهاء الدين محمد وخالد تاج الدين، ومن الملحنين عمرو مصطفى وبلال سرور، بحسب ما نشره الخبر."]},
    ],
    "facts": [
        {"k": "الألبوم", "v": "ماذا ولو"},
        {"k": "عدد الأغاني", "v": "14 أغنية"},
        {"k": "الاختيار من", "v": "30 إلى 40 أغنية"},
        {"k": "مدة التحضير", "v": "نحو عامين"},
        {"k": "الكليبات", "v": "5 كليبات كاملة"},
        {"k": "الطرح", "v": "على مرحلتين"}],
    "links": [
        {"label": "الخبر — اليوم السابع",
         "url": "https://www.youm7.com/story/2026/11/15/%D8%B3%D9%85%D9%8A%D8%B1%D8%A9-%D8%B3%D8%B9%D9%8A%D8%AF-%D8%AA%D8%B7%D8%B1%D8%AD-%D8%A3%D9%84%D8%A8%D9%88%D9%85%D9%87%D8%A7-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF-%C2%AB%D9%85%D8%A7%D8%B0%D8%A7-%D9%88%D9%84%D9%88%C2%BB/7619638", "checked": D}],
    "sources": [{"name": "اليوم السابع — ألبوم سميرة سعيد «ماذا ولو»، 15 نوفمبر 2026",
                 "url": "https://www.youm7.com/story/2026/11/15/%D8%B3%D9%85%D9%8A%D8%B1%D8%A9-%D8%B3%D8%B9%D9%8A%D8%AF-%D8%AA%D8%B7%D8%B1%D8%AD-%D8%A3%D9%84%D8%A8%D9%88%D9%85%D9%87%D8%A7-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF-%C2%AB%D9%85%D8%A7%D8%B0%D8%A7-%D9%88%D9%84%D9%88%C2%BB/7619638"}],
    "tags": ["سميرة سعيد", "ألبوم", "موسيقى عربية"],
    "verified": True, "notes": "لا يوجد رابط استماع رسمي للألبوم في الخبر، ولم نضع رابطاً لم نتحقق منه.",
    "cover": ["ألبوم"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://www.youm7.com/story/2026/11/15/%D8%B3%D9%85%D9%8A%D8%B1%D8%A9-%D8%B3%D8%B9%D9%8A%D8%AF-%D8%AA%D8%B7%D8%B1%D8%AD-%D8%A3%D9%84%D8%A8%D9%88%D9%85%D9%87%D8%A7-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF-%C2%AB%D9%85%D8%A7%D8%B0%D8%A7-%D9%88%D9%84%D9%88%C2%BB/7619638",
              "referer": "https://www.youm7.com/", "source_page": "https://www.youm7.com/story/2026/11/15/%D8%B3%D9%85%D9%8A%D8%B1%D8%A9-%D8%B3%D8%B9%D9%8A%D8%AF-%D8%AA%D8%B7%D8%B1%D8%AD-%D8%A3%D9%84%D8%A8%D9%88%D9%85%D9%87%D8%A7-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF-%C2%AB%D9%85%D8%A7%D8%B0%D8%A7-%D9%88%D9%84%D9%88%C2%BB/7619638",
              "source_name": "اليوم السابع", "credit": "صورة: اليوم السابع",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "صورة الفنانة سميرة سعيد كما نشرتها صفحة الخبر عن ألبومها الجديد ماذا ولو",
              "crop": "cover", "file": "assets/img/music-samira-matha-walaw.jpg"},
    "evidence": {"checked_at": D, "shots": [{"file": "assets/ev/music-samira-matha-walaw-1.jpg",
                 "source_url": "https://www.youm7.com/story/2026/11/15/%D8%B3%D9%85%D9%8A%D8%B1%D8%A9-%D8%B3%D8%B9%D9%8A%D8%AF-%D8%AA%D8%B7%D8%B1%D8%AD-%D8%A3%D9%84%D8%A8%D9%88%D9%85%D9%87%D8%A7-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF-%C2%AB%D9%85%D8%A7%D8%B0%D8%A7-%D9%88%D9%84%D9%88%C2%BB/7619638",
                 "credit": "لقطة شاشة: قناص الجديد",
                 "caption": "صفحة خبر ألبوم سميرة سعيد «ماذا ولو» كما ظهرت في المتصفح وقت الرصد",
                 "captured_at": D}]}})

added = 0
for it in new:
    if it["slug"] not in have:
        items.append(it)
        added += 1
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("added", added, "total", len(items))
