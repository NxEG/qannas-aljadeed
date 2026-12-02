# -*- coding: utf-8 -*-
"""Edition 1, batch 2: software and AI tools. Five items."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
have = {i["slug"] for i in items}
D = "2026-12-02"

new = []

new.append({
    "id": "win11-kb5132057", "slug": "win11-kb5132057", "kind": "تحديث",
    "title": "ويندوز 11 ينهي 2026 بتحديث KB5132057: بحث جديد تماماً و«Run» بعد 30 عاماً",
    "seo_title": "تحديث ويندوز 11 ديسمبر 2026 KB5132057: ما الجديد | قناص الجديد",
    "seo_desc": "تحديث ويندوز 11 لشهر ديسمبر 2026 (KB5132057) يعيد تصميم البحث ويضيف إجراءات مباشرة داخل النتائج ويحدّث نافذة Run ويحسّن الألعاب ومستكشف الملفات.",
    "excerpt": "أكبر تغيير في التحديث هو البحث: نتائج أغنى وإجراءات تُنفَّذ داخل النتائج نفسها دون فتح تطبيق آخر، مع تحديث لنافذة Run التي لم تتغير منذ عقود.",
    "category": "desktop-software", "subcategory": "ويندوز", "date": D, "event_date": "2026-11-19",
    "body": [
        {"h": "البحث صار مكاناً للتنفيذ لا للعثور فقط", "p": [
            "أعاد مايكروسوفت تصميم البحث في ويندوز 11 ليقدّم نتائج أغنى وإجراءات مباشرة: يمكنك تغيير إعداد معيّن من داخل نتيجة البحث دون فتح تطبيق الإعدادات، مع دمج Phone Link وظهور اقتراحات للتطبيقات.",
            "هذا هو التغيير الأكبر في التحديث، ويغيّر طريقة الوصول إلى الإعدادات والملفات أكثر من أي إضافة أخرى فيه."]},
        {"h": "نافذة Run تُحدَّث أخيراً", "p": [
            "نافذة Run، التي بقيت بشكلها نفسه لعقود، تحصل على تحديث في هذا الإصدار، إلى جانب تحسينات في الألعاب ومستكشف الملفات وإمكانات الوصول."]},
        {"h": "الأرقام والإصدارات", "p": [
            "التحديث منشور كمعاينة بتاريخ 19 نوفمبر 2026، ويحمل رقم KB5132057 ويصل بالنظام إلى البنية 26300.10075 و26200.10075.",
            "من يريد التحديث الآن يثبّته من ويندوز أبديت بعد تفعيل «الحصول على آخر التحديثات فور توفّرها»، وإلا يصل تلقائياً في دورة التحديث الشهرية."]},
    ],
    "facts": [
        {"k": "رقم التحديث", "v": "KB5132057"},
        {"k": "البنية", "v": "26300.10075 و26200.10075"},
        {"k": "تاريخ النشر", "v": "19 نوفمبر 2026 (معاينة)"},
        {"k": "عدد التغييرات", "v": "9 تغييرات يرصدها الشرح"},
        {"k": "الأبرز", "v": "بحث مُعاد تصميمه بإجراءات مباشرة"},
        {"k": "أيضاً", "v": "نافذة Run، الألعاب، مستكشف الملفات، الوصول"}],
    "links": [
        {"label": "Windows Central — شرح التغييرات التسعة في تحديث ديسمبر",
         "url": "https://www.windowscentral.com/microsoft/windows-11/i-found-9-changes-coming-to-windows-11-in-december-including-a-new-search", "checked": D},
        {"label": "Microsoft Support — صفحة التحديث KB5132057",
         "url": "https://support.microsoft.com/en-us/servicing/os/windows-11/2026/11/kb5132057-windows-11-25h2-26h2-update", "checked": D}],
    "sources": [
        {"name": "Windows Central — تحديث ويندوز 11 لشهر ديسمبر، 29 نوفمبر 2026",
         "url": "https://www.windowscentral.com/microsoft/windows-11/i-found-9-changes-coming-to-windows-11-in-december-including-a-new-search"},
        {"name": "Microsoft Support — KB5132057",
         "url": "https://support.microsoft.com/en-us/servicing/os/windows-11/2026/11/kb5132057-windows-11-25h2-26h2-update"}],
    "tags": ["ويندوز", "تحديث", "مايكروسوفت", "بحث"],
    "verified": True, "notes": "الوصف مبني على شرح Windows Central وصفحة الدعم الرسمية؛ عدد التغييرات التسعة كما عدّه الشرح لا كقائمة رسمية من مايكروسوفت.",
    "cover": ["ويندوز"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://www.windowscentral.com/microsoft/windows-11/i-found-9-changes-coming-to-windows-11-in-december-including-a-new-search",
              "referer": "https://www.windowscentral.com/", "source_page": "https://www.windowscentral.com/microsoft/windows-11/i-found-9-changes-coming-to-windows-11-in-december-including-a-new-search",
              "source_name": "Windows Central", "credit": "صورة: Windows Central",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "شاشة ويندوز 11 بعد التحديث مع مربع البحث الجديد وقائمة النتائج والإجراءات المباشرة داخله",
              "crop": "cover", "file": "assets/img/win11-kb5132057.jpg"}})

new.append({
    "id": "docker-vmm", "slug": "docker-vmm", "kind": "أداة",
    "title": "دوكر تستبدل محرك الآلة الافتراضية بمحرك بنته بنفسها: Docker VMM متاح للجميع",
    "seo_title": "Docker VMM: محرك جديد لـ Docker Desktop أسرع وأقل ذاكرة | قناص الجديد",
    "seo_desc": "Docker VMM خرج من البيتا ليصبح المحرك الافتراضي الجديد لـ Docker Desktop على ماك وويندوز: محرك بنته دوكر بدل تقنيات طرف ثالث، وأقل استهلاكاً للذاكرة.",
    "excerpt": "بعد شهور من البيتا، صار Docker VMM هو المحرك الذي يعتمد عليه Docker Desktop، وسيبدأ التحول إليه تدريجياً كخيار افتراضي للتثبيتات الجديدة.",
    "category": "desktop-software", "subcategory": "أدوات مطورين", "date": D, "event_date": D,
    "body": [
        {"h": "ما الذي تغيّر فعلياً", "p": [
            "كان Docker Desktop يعتمد على تقنيات آلة افتراضية من طرف ثالث لتشغيل حاويات لينكس على ماك وويندوز. الآن صار يعمل على Docker VMM، وهو محرك بنته دوكر من الصفر، ما يعني أنها تملك المكدس كاملاً وتستطيع ضبطه لأحمال الحاويات تحديداً."]},
        {"h": "هل ستلاحظ الفرق؟", "p": [
            "الإعلان يقدّم المحرك بأنه أسرع وأقل استهلاكاً للذاكرة، لكنه لا ينشر أرقام قياس في نص الإعلان نفسه، لذلك لا نضع هنا رقماً لم نقرأه.",
            "إن كنت تستخدم Docker Desktop بالفعل فلن يتغير شيء عندك الآن: التحول إلى المحرك الجديد سيكون تدريجياً للتثبيتات الجديدة أولاً."]},
        {"h": "لماذا يهم غير المطورين", "p": [
            "كل من يشغّل خدمة أو أداة داخل حاوية على جهازه يستفيد من استهلاك ذاكرة أقل، وهو أول ما يشتكي منه مستخدمو ماك في العادة."]},
    ],
    "facts": [
        {"k": "الاسم", "v": "Docker VMM"},
        {"k": "الحالة", "v": "متاح عاماً (GA) بعد بيتا"},
        {"k": "المنصات", "v": "ماك وويندوز عبر Docker Desktop"},
        {"k": "التحول", "v": "تدريجي، يبدأ بالتثبيتات الجديدة"},
        {"k": "المستخدم الحالي", "v": "لا تغيير إجباري"}],
    "links": [
        {"label": "Docker Blog — إعلان Docker VMM",
         "url": "https://www.docker.com/blog/announcing-docker-vmm-ga/", "checked": D}],
    "sources": [{"name": "Docker Blog — Docker VMM GA، 1 ديسمبر 2026",
                 "url": "https://www.docker.com/blog/announcing-docker-vmm-ga/"}],
    "tags": ["دوكر", "حاويات", "مطورين", "ماك"],
    "verified": True, "notes": "الإعلان لا ينشر أرقام أداء؛ لم نضف أي رقم من عندنا.",
    "cover": ["دوكر"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://www.docker.com/blog/announcing-docker-vmm-ga/",
              "referer": "https://www.docker.com/", "source_page": "https://www.docker.com/blog/announcing-docker-vmm-ga/",
              "source_name": "Docker", "credit": "صورة: Docker",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "شاشة Docker Desktop مع الحاويات العاملة ولوحة استهلاك الموارد بعد الانتقال إلى محرك Docker VMM",
              "crop": "cover", "file": "assets/img/docker-vmm.jpg"}})

new.append({
    "id": "metasynth-windows", "slug": "metasynth-windows", "kind": "برنامج",
    "title": "MetaSynth يصدر لويندوز لأول مرة: تحوّل الصور إلى صوت بـ299 دولاراً",
    "seo_title": "MetaSynth لويندوز: أول إصدار ويندوز لبرنامج تحويل الصور إلى صوت | قناص الجديد",
    "seo_desc": "شركة U&I Software أصدرت MetaSynth لويندوز لأول مرة، الإصدار 2.0.5 بمزايا نسخة ماك كاملة: تحويل الصور إلى صوت وصوت إلى صور قابلة للتحرير، بـ299 دولاراً وتجربة 21 يوماً.",
    "excerpt": "بعد سنوات حصراً على ماك، وصل برنامج تصميم الصوت المبني على الصور إلى ويندوز: الإصدار 2.0.5 بنفس مزايا نسخة ماك، بسعر 299 دولاراً وتجربة مجانية 21 يوماً.",
    "category": "desktop-software", "subcategory": "صوت وموسيقى", "date": D, "event_date": "2026-12-02",
    "body": [
        {"h": "ما يفعله البرنامج", "p": [
            "MetaSynth يحوّل الصور إلى صوت والصوت إلى صور قابلة للتحرير: ترسم أو تستورد أو تعالج صورة، فيعزفها البرنامج كصوت. هذا الأسلوب يجعل الرسم جزءاً من التلحين لا مجرد واجهة."]},
        {"h": "الإصدار والسعر", "p": [
            "إصدار ويندوز هو 2.0.5 ويطابق نسخة ماك الحالية ميزة بميزة، وسعره 299 دولاراً، مع تجربة مجانية كاملة المزايا لمدة 21 يوماً."]},
        {"h": "المتطلبات", "p": [
            "يعمل على ويندوز 10 أو 11، ويدعم حالياً تعريف الصوت WASAPI، مع وعد بدعم ASIO في إصدار لاحق. من يعمل باستوديو مع تعريف ASIO ينتظر الإصدار القادم أو يجرّب التجربة الآن لمعرفة الفرق."]},
    ],
    "facts": [
        {"k": "الإصدار", "v": "2.0.5 لويندوز"},
        {"k": "السعر", "v": "299 دولاراً"},
        {"k": "التجربة", "v": "21 يوماً بكامل المزايا"},
        {"k": "النظام", "v": "ويندوز 10 أو 11"},
        {"k": "تعريف الصوت", "v": "WASAPI الآن، وASIO لاحقاً"},
        {"k": "التوافق", "v": "مطابق لنسخة ماك ميزة بميزة"}],
    "links": [
        {"label": "الخبر — Musiques Live (2 ديسمبر 2026)",
         "url": "https://www.musiques.live/2026/12/02/ui-software-releases-metasynth-for-windows-5/", "checked": D}],
    "sources": [{"name": "Musiques Live — إصدار MetaSynth لويندوز، 2 ديسمبر 2026",
                 "url": "https://www.musiques.live/2026/12/02/ui-software-releases-metasynth-for-windows-5/"}],
    "tags": ["برامج", "صوت", "موسيقى", "ويندوز"],
    "verified": True, "notes": "السعر والمتطلبات كما وردا في الخبر؛ لم نراجع صفحة الشركة المطوّرة.",
    "cover": ["برنامج"], "published": D, "status": "موثق",
    "image": {"kind": "screenshot", "src_url": "https://www.musiques.live/2026/12/02/ui-software-releases-metasynth-for-windows-5/",
              "referer": "https://www.musiques.live/", "source_page": "https://www.musiques.live/2026/12/02/ui-software-releases-metasynth-for-windows-5/",
              "source_name": "Musiques Live", "credit": "لقطة شاشة: قناص الجديد من صفحة الخبر",
              "license": "لقطة أخذناها بأنفسنا من الصفحة المصدر بتاريخ 2 ديسمبر 2026",
              "captured": D,
              "alt": "لقطة من صفحة خبر إصدار MetaSynth لويندوز بعنوان الخبر وتاريخه ونص الإعلان عن الإصدار 2.0.5",
              "crop": "cover", "file": "assets/img/metasynth-windows.jpg"}})

new.append({
    "id": "amazon-ergo", "slug": "amazon-ergo", "kind": "أداة",
    "title": "أمازون تطلق Ergo: نموذج مفتوح الأوزان يبني تطبيقات كاملة من طلب واحد",
    "seo_title": "Amazon Ergo: نموذج مفتوح الأوزان بأمثلة تعمل داخل الصفحة | قناص الجديد",
    "seo_desc": "أمازون أعلنت Ergo، نموذجاً مفتوح الأوزان سريعاً ومنخفض التكلفة، وعرضت أمثلة يكتبها من طلب واحد: محرك شطرنج كامل وقواعد اللعبة، ومحاكاة ثقب أسود، ورسم بسلاسل فورييه.",
    "excerpt": "الإعلان لا يكتفي بجدول مقارنة: يعرض تطبيقات مكتوبة بطلب واحد من 24 إلى 42 كلمة، من محرك شطرنج بقواعده الكاملة إلى محاكاة انحناء الضوء حول ثقب أسود.",
    "category": "ai-tools", "subcategory": "نماذج", "date": D, "event_date": "2026-12-01",
    "body": [
        {"h": "ما أعلنته أمازون", "p": [
            "أعلنت أمازون Ergo، وهو نموذج مفتوح الأوزان تصفه بأنه سريع ومنخفض التكلفة، ونشرت مقارنات على معايير قياس مقابل نماذج مفتوحة وأخرى مغلقة."]},
        {"h": "أمثلة تعمل داخل الصفحة", "p": [
            "أقوى ما في الإعلان هو الأمثلة القابلة للتشغيل: محرك شطرنج كتبه النموذج بقواعده كاملة (التبييت، والأخذ العابر، والترقية، وكش ملك، والتعادل)، ومحاكاة لانحناء ضوء النجوم حول ثقب أسود، وصفحة تحوّل رسماً يدوياً إلى سلاسل فورييه دوّارة.",
            "أطوال الطلبات المذكورة في الصفحة: 31 كلمة للشطرنج، و24 كلمة للثقب الأسود، و42 كلمة لسلاسل فورييه، مع إشارة إلى مطابقة الحسابات لمراجع مستقلة في بعض الأمثلة."]},
        {"h": "ما لا يقوله الإعلان", "p": [
            "الصفحة لا تذكر حجم النموذج ولا شروط الترخيص التجاري في النص الذي قرأناه، لذلك لا نضع هنا رقماً أو شرطاً من عندنا. من يريد بناء منتج عليه يقرأ صفحة النموذج نفسها قبل الاعتماد عليه."]},
    ],
    "facts": [
        {"k": "الاسم", "v": "Amazon Ergo"},
        {"k": "النوع", "v": "نموذج مفتوح الأوزان"},
        {"k": "تاريخ الإعلان", "v": "1 ديسمبر 2026"},
        {"k": "مثال الشطرنج", "v": "طلب من 31 كلمة"},
        {"k": "مثال الثقب الأسود", "v": "طلب من 24 كلمة"},
        {"k": "مثال فورييه", "v": "طلب من 42 كلمة"}],
    "links": [
        {"label": "أمازون — صفحة الإعلان عن Ergo",
         "url": "https://www.aboutamazon.com/amazon-ergo", "checked": D}],
    "sources": [{"name": "About Amazon — Introducing Amazon Ergo، 1 ديسمبر 2026",
                 "url": "https://www.aboutamazon.com/amazon-ergo"}],
    "tags": ["ذكاء اصطناعي", "أمازون", "نماذج مفتوحة"],
    "verified": True, "notes": "حجم النموذج وشروط الترخيص غير مذكورين في الصفحة؛ لم نخمّنهما.",
    "cover": ["ذكاء"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://www.aboutamazon.com/amazon-ergo",
              "referer": "https://www.aboutamazon.com/", "source_page": "https://www.aboutamazon.com/amazon-ergo",
              "source_name": "About Amazon", "credit": "صورة: Amazon",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "صفحة إعلان أمازون عن نموذج Ergo مع رسوم مقارنة الأداء بين النماذج المفتوحة والمغلقة",
              "crop": "cover", "file": "assets/img/amazon-ergo.jpg"}})

new.append({
    "id": "aws-greenlight", "slug": "aws-greenlight", "kind": "أداة",
    "title": "AWS Greenlight: قواعد مكتوبة بالاستدلال الآلي تُبقي وكيلك داخل الحدود",
    "seo_title": "AWS Greenlight (Preview): ضبط قواعد وكلاء الذكاء الاصطناعي | قناص الجديد",
    "seo_desc": "أمازون أطلقت AWS Greenlight في المعاينة: خدمة استدلال آلي تصوغ قواعد الوكيل وتستنتجها من آثاره وتفرضها بفحص حتمي قبل كل إجراء، متاحة لـ Kiro وClaude Code وCodex.",
    "excerpt": "الخدمة تصوغ القواعد التي يحتاجها الوكيل موزعة على اللوائح والإجراءات، وتستنتج ما لم يكتبه أحد من آثار تشغيل الوكيل، ثم تفرضها بفحص حتمي قبل تنفيذ كل إجراء.",
    "category": "ai-tools", "subcategory": "بنية تحتية", "date": D, "event_date": "2026-12-01",
    "body": [
        {"h": "المشكلة التي تعالجها", "p": [
            "الوكيل الذكي الذي يعمل بمفرده يحتاج حدوداً واضحة: ما المسموح له أن يفعله، وما الأدوات والبيانات التي يصل إليها. هذه القواعد موزعة على لوائح وإجراءات ومعرفة خبراء، وكثير منها لم يكتبه أحد أصلاً."]},
        {"h": "ما تفعله Greenlight", "p": [
            "تصوغ القواعد لتراجعها أنت، وتستنتج من آثار تشغيل الوكيل ما لم يُكتب، وتبدأ كل وكيل بإعداد آمن بأدوات ووصول تختاره أنت. القواعد المعتمدة تُفرض خارج الوكيل بفحص حتمي قبل كل إجراء، أي أن الوكيل لا يستطيع تجاوزها بنفسه.",
            "تستفيد من عشر سنوات من الاستدلال الآلي الذي استخدمته أمازون للتحقق من IAM وVPC، وتكشف التعارضات بين القواعد، بما فيها تركيبات وصول قد تؤدي إلى إجراء غير مقصود."]},
        {"h": "كيف تجربها", "p": [
            "متاحة في المعاينة كقوة داخل Kiro وإضافة لـ Claude Code وCodex، وتنشر السياسات إلى Amazon Bedrock AgentCore Gateway وStrands. المناطق المدعومة: شمال فرجينيا وأوهايو وأوريجون وفرانكفورت وأيرلندا واستوكهولم وسيدني."]},
    ],
    "facts": [
        {"k": "الحالة", "v": "معاينة (Preview)"},
        {"k": "تاريخ الإعلان", "v": "1 ديسمبر 2026"},
        {"k": "تعمل مع", "v": "Kiro وClaude Code وCodex"},
        {"k": "تنشر السياسات إلى", "v": "Bedrock AgentCore Gateway وStrands"},
        {"k": "طريقة الفرض", "v": "فحص حتمي قبل كل إجراء"},
        {"k": "المناطق", "v": "7 مناطق بينها شمال فرجينيا وأيرلندا وسيدني"}],
    "links": [
        {"label": "AWS — إعلان Greenlight في المعاينة",
         "url": "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/", "checked": D}],
    "sources": [{"name": "AWS What's New — AWS Greenlight (Preview)، 1 ديسمبر 2026",
                 "url": "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/"}],
    "tags": ["أمازون", "وكلاء", "أمان", "ذكاء اصطناعي"],
    "verified": True, "notes": "الوصف من نص الإعلان نفسه؛ التفاصيل التشغيلية الكاملة في صفحة المنتج.",
    "cover": ["أمان"], "published": D, "status": "موثق",
    "image": {"kind": "screenshot", "src_url": "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/",
              "referer": "https://aws.amazon.com/", "source_page": "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/",
              "source_name": "AWS", "credit": "لقطة شاشة: قناص الجديد من إعلان AWS",
              "license": "لقطة أخذناها بأنفسنا من الصفحة المصدر بتاريخ 2 ديسمبر 2026",
              "captured": D,
              "alt": "لقطة من صفحة إعلان AWS Greenlight تظهر عنوان الإعلان وتاريخ نشره ونص شرح الخدمة",
              "crop": "cover", "file": "assets/img/aws-greenlight.jpg"}})

added = 0
for it in new:
    if it["slug"] not in have:
        items.append(it)
        added += 1
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("added", added, "total", len(items))
