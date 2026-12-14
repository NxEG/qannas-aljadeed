import json

P = 'data/items.json'
items = json.load(open(P))

def base(iid, title, seo_title, seo_desc, excerpt, cat, sub, date, kind='خبر'):
    return {
        'id': iid, 'slug': iid, 'kind': kind,
        'title': title, 'seo_title': seo_title, 'seo_desc': seo_desc, 'excerpt': excerpt,
        'category': cat, 'subcategory': sub, 'date': date, 'event_date': date,
        'body': [], 'facts': [], 'links': [], 'sources': [], 'tags': [],
        'verified': True, 'notes': '', 'cover': [], 'published': '2026-12-14',
        'status': 'موثق', 'primary': [], 'news': [], 'value': [],
    }

wa = base(
    'apps-whatsapp-call-screening-2026-12-14',
    'واتساب يجرّب فرز المكالمات: يسأل المتصل عن سبب اتصاله قبل أن ترد',
    'واتساب: فرز المكالمات في بيتا أندرويد | قناص الجديد',
    'واتساب يختبر فرز المكالمات لمستخدمي بيتا أندرويد: يسأل المتصل عن سبب اتصاله ويعرض ردّه نصاً قبل الرد، بأربع لغات ومكالمات صوتية فقط.',
    'بدل كتم المكالمات المجهولة فقط، واتساب يجرّب الآن سؤال المتصل عن سبب اتصاله وعرض ردّه مكتوباً قبل أن تقرر الرد. الميزة في بيتا أندرويد بأربع لغات.',
    'mobile-apps', 'أندرويد', '2026-12-14')
wa['body'] = [
    {'h': 'ما الذي يتغيّر', 'p': [
        'واتساب يتيح منذ فترة كتم المكالمات من أرقام مجهولة تلقائياً. الميزة الجديدة، فرز المكالمات، تذهب خطوة أبعد: التطبيق يسأل المتصل تلقائياً عن سبب اتصاله، ويعرض جوابه مكتوباً على الشاشة قبل أن تقرر الرد أو الرفض.',
        'التقرير المنشور في 13 ديسمبر 2026 يصفها بأنها أحدث إضافة في سلسلة ميزات يختبرها واتساب مع مستخدمي النسخة التجريبية.',
    ]},
    {'h': 'الحدود الحالية', 'p': [
        'الميزة متاحة الآن لمستخدمي أندرويد المشتركين في برنامج بيتا فقط، ولا يعرف متى تصل إلى جميع المستخدمين.',
        'اللغات المدعومة في تحويل ردّ المتصل إلى نص هي الإنجليزية والإسبانية والفرنسية والبرتغالية، وقد تتوسع لاحقاً. والميزة تعمل مع المكالمات الصوتية فقط، لا مكالمات الفيديو ولا مكالمات المجموعات.',
    ]},
    {'h': 'لماذا يهم', 'p': [
        'فرز المكالمات يحوّل الردّ على الأرقام المجهولة من قرار لحظي إلى قرار مبني على معلومة: تعرف من يتصل ولماذا قبل أن تفتح الخط، بدل أن ترد ثم تكتشف أنه تسويق أو خطأ في الرقم.',
        'والحد الأهم عملياً هو اللغة: من لا يتحدث إحدى اللغات الأربع لن يستفيد من النص، وسيسمع السؤال بالصوت فقط.',
    ]},
]
wa['facts'] = [
    {'k': 'تاريخ التقرير', 'v': '13 ديسمبر 2026'},
    {'k': 'التوفر', 'v': 'بيتا أندرويد فقط'},
    {'k': 'اللغات', 'v': 'الإنجليزية والإسبانية والفرنسية والبرتغالية'},
    {'k': 'نوع المكالمات', 'v': 'صوتية فقط، لا فيديو ولا مجموعات'},
    {'k': 'موعد الإتاحة للجميع', 'v': 'غير معلن'},
]
wa['links'] = [
    {'label': 'التطبيق — واتساب على متجر Play', 'url': 'https://play.google.com/store/apps/details?id=com.whatsapp', 'checked_at': '2026-12-14'},
    {'label': 'التقرير — GSMArena، 13 ديسمبر 2026', 'url': 'https://www.gsmarena.com/whatsapp_call_screening_android_beta_users-news-75895.php', 'checked_at': '2026-12-14'},
]
wa['sources'] = [
    {'name': 'GSMArena — WhatsApp call screening reaches Android beta users (13 ديسمبر 2026)', 'url': 'https://www.gsmarena.com/whatsapp_call_screening_android_beta_users-news-75895.php'},
    {'name': 'Google Play — WhatsApp Messenger', 'url': 'https://play.google.com/store/apps/details?id=com.whatsapp'},
]
wa['tags'] = ['واتساب', 'أندرويد', 'تطبيقات', 'بيتا']
wa['cover'] = ['تطبيقات', 'واتساب']
wa['notes'] = 'الميزة موثّقة في تقرير GSMArena ولم نرَ إعلاناً رسمياً من واتساب، ولم نجرّبها؛ صفحة متجر Play لا تصف الميزة.'
wa['primary'] = [{'label': 'التطبيق — واتساب على متجر Play', 'url': 'https://play.google.com/store/apps/details?id=com.whatsapp', 'checked': '2026-12-14'}]
wa['value'] = [
    {'k': 'الفرق عن الكتم', 'v': 'الكتم يمنع الرنين، والفرز يعطيك سبب الاتصال مكتوباً'},
    {'k': 'من يستفيد الآن', 'v': 'مشتركو بيتا أندرويد بإحدى اللغات الأربع'},
    {'k': 'ما لا يغطيه', 'v': 'مكالمات الفيديو والمجموعات'},
    {'k': 'قبل الاعتماد عليه', 'v': 'افترض أن بعض المتصلين لن يجيبوا على السؤال'},
]
wa['image'] = {
    'kind': 'source',
    'src_url': 'https://fdn.gsmarena.com/imgroot/news/26/12/whatsapp-call-screening-android-beta-users/-1220x526/gsmarena_001.jpg',
    'referer': 'https://www.gsmarena.com/whatsapp_call_screening_android_beta_users-news-75895.php',
    'source_page': 'https://www.gsmarena.com/whatsapp_call_screening_android_beta_users-news-75895.php',
    'source_name': 'GSMArena — 13 ديسمبر 2026',
    'credit': 'صورة: GSMArena، 13 ديسمبر 2026',
    'license': 'صورة من المصدر، مستخدمة مع الإسناد',
    'alt': 'صورة توضيحية لميزة فرز المكالمات في واتساب',
    'crop': 'asis', 'file': 'assets/img/apps-whatsapp-call-screening-2026-12-14.jpg'}
wa['evidence'] = {'checked_at': '2026-12-14', 'shots': [{
    'file': 'assets/ev/apps-whatsapp-call-screening-2026-12-14-obj.jpg',
    'source_url': 'https://www.gsmarena.com/whatsapp_call_screening_android_beta_users-news-75895.php',
    'source_name': 'GSMArena — 13 ديسمبر 2026',
    'credit': 'لقطة شاشة: قناص الجديد — GSMArena',
    'caption': 'صفحة التقرير كما ظهرت عند الرصد صباح 14 ديسمبر 2026، وفيها تاريخ 13 ديسمبر 2026.',
    'captured_at': '2026-12-14'}], 'read_at': '14 ديسمبر 2026، 07:05 صباحاً بتوقيت القاهرة'}
wa['news_note'] = 'لا نضيف كروت تغطية أخرى؛ التقرير نفسه هو المصدر، واللقطة من صفحته.'

sega = base(
    'games-sega-classics-vote-2026-12-14',
    'سيجا تفتح تصويتاً على 36 لعبة كلاسيكية: عشرة ترجع في 2027',
    'سيجا: تصويت الجمهور على عودة الكلاسيكيات في 2027 | قناص الجديد',
    'سيجا فتحت تصويتاً على 36 لعبة وسلسلة كلاسيكية، والعشرة الأعلى تصويتاً تدخل قائمة SELECTED لعام 2027، بثلاثة أصوات يومياً حتى 5 يناير.',
    'من Alex Kidd إلى Skies of Arcadia: سيجا تضع 36 عنواناً كلاسيكياً على ورقة تصويت، والعشرة الأوائل يدخلون خط إنتاج 2027، بصوت واحد لكل عنوان في اليوم.',
    'games', 'كمبيوتر وكونسول', '2026-12-14')
sega['body'] = [
    {'h': 'ما فتحته سيجا', 'p': [
        'فتحت سيجا تصويتاً للجمهور يختار فيه أي ألعابها الكلاسيكية تعود إلى الواجهة في 2027، ووضعت 36 لعبة وسلسلة على ورقة الاقتراع. العشرة الأعلى تصويتاً تدخل قائمة «SELECTED» المخصصة للعام القادم.',
        'ومن الأسماء المطروحة: Alex Kidd وShinobi وGolden Axe وEcco the Dolphin وGunstar Heroes وRistar وPanzer Dragoon وComix Zone وSkies of Arcadia وSpace Channel 5 وRez.',
    ]},
    {'h': 'كيف تصوّت', 'p': [
        'التصويت يحتاج حساب SEGA، ولكل شخص ثلاثة أصوات في اليوم، بحد صوت واحد لكل عنوان في اليوم الواحد. التصويت يُغلق في 5 يناير الساعة الثالثة عصراً بتوقيت اليابان، وصفحة التصويت تعرض عدّاد «Voting Ends JAN 5» وعدد الأصوات المتبقية لك اليوم.',
        'السياق أن سيجا أطلقت منصة SEGA Universe في أبريل الماضي بشعار «No Old, Stay Gold» للعمل على كلاسيكياتها ودفعها إلى السينما والموسيقى والأزياء، وهذا التصويت امتداد لها.',
    ]},
    {'h': 'لماذا يهم', 'p': [
        'التصويت يحدد عملياً ما ستعمل عليه سيجا في 2027، لا مجرد قائمة أمنيات: العشرة الأوائل يدخلون خط الإنتاج. ولمن يهمّه عنوان بعينه، الصوت الواحد يومياً يعني أن الانتظام أهم من التصويت مرة واحدة.',
    ]},
]
sega['facts'] = [
    {'k': 'عدد العناوين', 'v': '36 لعبة وسلسلة كلاسيكية'},
    {'k': 'المكسب', 'v': 'العشرة الأوائل يدخلون قائمة SELECTED لعام 2027'},
    {'k': 'حدود التصويت', 'v': '3 أصوات يومياً، صوت واحد لكل عنوان في اليوم'},
    {'k': 'الإغلاق', 'v': '5 يناير، 3 عصراً بتوقيت اليابان'},
    {'k': 'شرط المشاركة', 'v': 'حساب SEGA'},
]
sega['links'] = [
    {'label': 'صفحة التصويت — SEGA Universe 2027', 'url': 'https://cpn.sega-account.com/vote', 'checked_at': '2026-12-14'},
    {'label': 'منصة SEGA Universe', 'url': 'https://segauniverse.sega.jp/', 'checked_at': '2026-12-14'},
    {'label': 'الخبر — TechPowerUp، 14 ديسمبر 2026', 'url': 'https://www.techpowerup.com/355782/sega-lets-fans-vote-on-which-classics-return-to-the-spotlight-in-2027', 'checked_at': '2026-12-14'},
]
sega['sources'] = [
    {'name': 'SEGA — صفحة التصويت على عناوين 2027', 'url': 'https://cpn.sega-account.com/vote'},
    {'name': 'TechPowerUp — Sega Lets Fans Vote on Which Classics Return (14 ديسمبر 2026)', 'url': 'https://www.techpowerup.com/355782/sega-lets-fans-vote-on-which-classics-return-to-the-spotlight-in-2027'},
]
sega['tags'] = ['سيجا', 'ألعاب كلاسيكية', 'تصويت', 'SEGA Universe']
sega['cover'] = ['ألعاب', 'سيجا']
sega['notes'] = 'قواعد التصويت من التقرير، وصفحة التصويت نفسها أكدت تاريخ الإغلاق وعدّاد الأصوات؛ لم نصوّت ولم نرَ قائمة العناوين الـ36 كاملة.'
sega['primary'] = [{'label': 'صفحة التصويت — SEGA', 'url': 'https://cpn.sega-account.com/vote', 'checked': '2026-12-14'}]
sega['value'] = [
    {'k': 'ما يحدده التصويت', 'v': 'عشرة عناوين تدخل خطة 2027 فعلياً'},
    {'k': 'أفضل طريقة للمشاركة', 'v': 'صوت واحد كل يوم لعنوانك بدل تصويت مرة واحدة'},
    {'k': 'الموعد النهائي', 'v': '5 يناير، 3 عصراً بتوقيت اليابان'},
    {'k': 'ما لا يعنيه', 'v': 'دخول القائمة ليس وعداً بإصدار كامل'},
]
sega['image'] = {
    'kind': 'screenshot',
    'src_url': 'https://cpn.sega-account.com/vote',
    'referer': 'https://cpn.sega-account.com/vote',
    'source_page': 'https://cpn.sega-account.com/vote',
    'source_name': 'SEGA — صفحة التصويت',
    'credit': 'لقطة شاشة: قناص الجديد — صفحة تصويت SEGA',
    'license': 'لقطة من الصفحة الرسمية، مستخدمة مع الإسناد',
    'alt': 'صفحة تصويت سيجا على عناوين 2027 وفيها تاريخ إغلاق التصويت',
    'crop': 'asis', 'file': 'assets/img/games-sega-classics-vote-2026-12-14.jpg'}
sega['evidence'] = {'checked_at': '2026-12-14', 'shots': [{
    'file': 'assets/ev/games-sega-classics-vote-2026-12-14-obj.jpg',
    'source_url': 'https://cpn.sega-account.com/vote',
    'source_name': 'SEGA — صفحة التصويت',
    'credit': 'لقطة شاشة: قناص الجديد — صفحة تصويت SEGA',
    'caption': 'صفحة التصويت كما ظهرت عند الرصد صباح 14 ديسمبر 2026، وفيها «Voting Ends JAN 5» و«3 votes left for today».',
    'captured_at': '2026-12-14'}], 'read_at': '14 ديسمبر 2026، 07:05 صباحاً بتوقيت القاهرة'}
sega['news_note'] = 'لا نضيف كروت تغطية أخرى؛ صفحة التصويت الرسمية هي المصدر الأساسي والتقرير مصدر مساند.'

new = [wa, sega]
items = [x for x in items if x['slug'] not in {n['slug'] for n in new}] + new
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('items', len(items))
for n in new:
    print(len(n['seo_desc']), len(n['seo_title']), n['slug'])
