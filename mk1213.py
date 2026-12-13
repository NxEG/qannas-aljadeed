import json

P = 'data/items.json'
items = json.load(open(P))

def base(iid, title, seo_title, seo_desc, excerpt, cat, sub, date, kind='خبر'):
    return {
        'id': iid, 'slug': iid, 'kind': kind,
        'title': title, 'seo_title': seo_title, 'seo_desc': seo_desc, 'excerpt': excerpt,
        'category': cat, 'subcategory': sub, 'date': date, 'event_date': date,
        'body': [], 'facts': [], 'links': [], 'sources': [], 'tags': [],
        'verified': True, 'notes': '', 'cover': [], 'published': '2026-12-13',
        'status': 'موثق', 'primary': [], 'news': [], 'value': [],
    }

halo = base(
    'games-halo-firefight-2026-12-12',
    'Firefight يرجع لهالو مجاناً: 9 أنماط و10 خرائط في تحديث الشتاء',
    'هالو كامبين إيفولفد: Firefight مجاناً في تحديث الشتاء | قناص الجديد',
    'تحديث الشتاء المجاني في Halo: Campaign Evolved يعيد Firefight بـ9 أنماط و10 خرائط وماتش-مейкинг لأربعة لاعبين، بحسب حلقة Official Xbox Podcast في 12 ديسمبر 2026.',
    'Firefight راجع لهالو في تحديث شتوي مجاني: تسعة أنماط وخمس خرائط معادة التصميم وأخرى جديدة، نظام مطابقة اللاعبين لأربعة لاعبين، ونظام تحديات ومكافآت بكسوات، بحسب فريق التطوير في حلقة Xbox Podcast.',
    'games', 'كمبيوتر وكونسول', '2026-12-12')
halo['body'] = [
    {'h': 'ما أُعلن', 'p': [
        'في حلقة Official Xbox Podcast المنشورة على Xbox Wire في 12 ديسمبر 2026، استضاف الفريق ثلاثة من مطوري Halo: Campaign Evolved — كات كبيرة مصممي طريقة اللعب، وتشيس منتجاً، ودانا مهندسة برمجيات أولى — للحديث عن Firefight كنجم تحديث الشتاء المجاني للعبة.',
        'وقال الفريق إن التحديث يضم تسعة أنماط لعب و10 خرائط، وإن أنماط Firefight الكلاسيكية تعود بمواقع مألوفة حُوّلت إلى ساحات جديدة، مع تحديات ومكافآت ونظام كسوات يتقدم مع اللاعب.',
    ]},
    {'h': 'ما الجديد في هذا الإصدار', 'p': [
        'أكبر إضافة عملية هي الماتش-مейкинг: كان Firefight تاريخياً يعتمد على اللعب مع أصدقاء أو منفرداً، وصار بإمكان اللاعب الدخول وحده أو مع ثلاثة آخرين ليجد مجموعة تكمل معه أطول مدة صمود.',
        'الفريق وصف المشروع بأنه «شغف» جماعي: جزء من الفريق عمل على تحديث Firefight في ODST داخل The Master Chief Collection، وجزء على نمط Gauntlet في Halo Infinite، وجزء على Spartan Ops، وهي خبرات ظهر أثرها في بناء الأنماط العشرة.',
    ]},
    {'h': 'لماذا يهم', 'p': [
        'Firefight نمط صمود بموجات لا تنتهي من الأعداء يتصاعد صعوبتها، ووجوده مجاناً في تحديث شتوي يعني أن من اشترى Campaign Evolved الصيف الماضي يحصل على محتوى جماعي متكرر بلا دفع إضافي، وهو ما يطيل عمر اللعبة بين الإصدارات.',
    ]},
]
halo['facts'] = [
    {'k': 'تاريخ الإعلان', 'v': '12 ديسمبر 2026'},
    {'k': 'عدد الأنماط', 'v': '9 أنماط'},
    {'k': 'عدد الخرائط', 'v': '10 خرائط'},
    {'k': 'نظام مطابقة اللاعبين', 'v': 'حتى أربعة لاعبين'},
    {'k': 'السعر', 'v': 'مجاني ضمن تحديث الشتاء'},
]
halo['links'] = [
    {'label': 'الحلقة — Xbox Wire، 12 ديسمبر 2026', 'url': 'https://news.xbox.com/en-us/2026/12/12/firefight-returns-in-a-free-update-to-halo-campaign-evolved-official-xbox-podcast/', 'checked_at': '2026-12-13'},
    {'label': 'اللعبة على Xbox', 'url': 'https://www.xbox.com/en-us/games/halo-campaign-evolved', 'checked_at': '2026-12-13'},
]
halo['sources'] = [
    {'name': 'Xbox Wire — Firefight Returns in a Free Update to Halo: Campaign Evolved (12 ديسمبر 2026)', 'url': 'https://news.xbox.com/en-us/2026/12/12/firefight-returns-in-a-free-update-to-halo-campaign-evolved-official-xbox-podcast/'},
    {'name': 'Xbox — Halo: Campaign Evolved', 'url': 'https://www.xbox.com/en-us/games/halo-campaign-evolved'},
]
halo['tags'] = ['هالو', 'Xbox', 'ألعاب', 'Firefight']
halo['cover'] = ['ألعاب', 'Xbox']
halo['notes'] = 'التفاصيل من حلقة البودكاست الرسمية على Xbox Wire؛ لم نجرّب التحديث ولم نتحقق من موعد إتاحته الفعلي خارج ما ورد في الحلقة.'
halo['primary'] = [{'label': 'اللعبة — Halo: Campaign Evolved على Xbox', 'url': 'https://www.xbox.com/en-us/games/halo-campaign-evolved', 'checked': '2026-12-13'}]
halo['value'] = [
    {'k': 'ما يتغيّر للاعب', 'v': 'لعب جماعي بنظام مطابقة اللاعبين بدل الاعتماد على الأصدقاء'},
    {'k': 'مصدر الأنماط', 'v': 'خبرة الفريق في ODST وGauntlet وSpartan Ops'},
    {'k': 'التكلفة', 'v': 'لا شيء لمن يملك اللعبة؛ التحديث مجاني'},
    {'k': 'ما لم يُعلن', 'v': 'تاريخ الإتاحة الدقيق وحجم التحميل'},
]
halo['image'] = {
    'kind': 'source',
    'src_url': 'https://xboxwire.thesourcemediaassets.com/sites/2/2026/12/Halo-Firefight-93626211d221fff31684.jpg',
    'referer': 'https://news.xbox.com/en-us/2026/12/12/firefight-returns-in-a-free-update-to-halo-campaign-evolved-official-xbox-podcast/',
    'source_page': 'https://news.xbox.com/en-us/2026/12/12/firefight-returns-in-a-free-update-to-halo-campaign-evolved-official-xbox-podcast/',
    'source_name': 'Xbox Wire — 12 ديسمبر 2026',
    'credit': 'صورة: Xbox Wire، 12 ديسمبر 2026',
    'license': 'صورة من المصدر، مستخدمة مع الإسناد',
    'alt': 'صورة تحديث Firefight المجاني في Halo: Campaign Evolved',
    'crop': 'asis', 'file': 'assets/img/games-halo-firefight-2026-12-12.jpg'}
halo['evidence'] = {'checked_at': '2026-12-13', 'shots': [{
    'file': 'assets/ev/games-halo-firefight-2026-12-12-obj.jpg',
    'source_url': 'https://news.xbox.com/en-us/2026/12/12/firefight-returns-in-a-free-update-to-halo-campaign-evolved-official-xbox-podcast/',
    'source_name': 'Xbox Wire — 12 ديسمبر 2026',
    'credit': 'لقطة شاشة: قناص الجديد — Xbox Wire',
    'caption': 'صفحة الحلقة كما ظهرت عند الرصد صباح 13 ديسمبر 2026، وفيها تاريخ 12 ديسمبر 2026.',
    'captured_at': '2026-12-13'}], 'read_at': '13 ديسمبر 2026، 07:05 صباحاً بتوقيت القاهرة'}
halo['news_note'] = 'لا نضيف تغطية صحفية هنا؛ المادة مبنية على حلقة البودكاست الرسمية على Xbox Wire.'

ud = base(
    'games-until-dawn-2-music-2026-12-12',
    'Until Dawn 2: Blanck Mass يؤلف الموسيقى وأغنية العنوان تصدر 18 ديسمبر',
    'Until Dawn 2: مؤلف الموسيقى وأغنية العنوان وتاريخ الإصدار | قناص الجديد',
    'بلايستيشن كشفت في 12 ديسمبر 2026 أن Blanck Mass يؤلف موسيقى Until Dawn 2، وأغنية العنوان «Your Eyes» لـElla Boh تصدر 18 ديسمبر، واللعبة 28 يناير 2027.',
    'من عرض Until Dawn 2 Live: المؤلف الحائز على Ivor Novello، Blanck Mass، يكتب الموسيقى، وأغنية العنوان «Your Eyes» بصوت Ella Boh تصدر 18 ديسمبر، وتسجيل بآلات يابانية في طوكيو وأوتار في لندن.',
    'games', 'كمبيوتر وكونسول', '2026-12-12')
ud['body'] = [
    {'h': 'ما كُشف في العرض', 'p': [
        'في عرض Until Dawn 2 Live في Alamo Drafthouse، أعلنت بلايستيشن في 12 ديسمبر 2026 أن أغنية العنوان «Your Eyes» من أداء مغنية البوب الداكن Ella Boh، وكتبها مع المنتج Stint، وستصدر على منصات البث في 18 ديسمبر 2026.',
        'وفي العرض نفسه كُشف أن الموسيقى التصويرية من تأليف Blanck Mass، الحائز على جائزة Ivor Novello، بالتعاون مع استوديو Firesprite وفريق SIE Creative Arts Music.',
    ]},
    {'h': 'كيف بُنيت الموسيقى', 'p': [
        'عمل Blanck Mass على ثلاثة محاور: صوت جزيرة أكيشيما، وصوت فريق Dead True، وصوت الرعب. الجزيرة مستوحاة من تاريخها الطبقي، فسُجلت آلات منفردة في طوكيو ولندن، منها biwa وhichiriki وshakuhachi، مع أوتار عالمية سُجلت في استوديوهات AIR في لندن.',
        'فريق Dead True له ثيمه الخاص: صوت EDM واثق يقترب من مقدمة فيديوهات التحقيق في الظواهر الخارقة، لينقل حماس الشباب قبل أن تتكشف حقيقة موقفهم. ومع انزلاق الأحداث إلى الرعب يعود صوت Blanck Mass الصاخب المعتاد.',
        'وشارك في العمل فنانون من مدارس مختلفة، منهم Hatis Noit من Erased Tapes، والمغنية Zola Jesus، وجوقة أطفال يابانية.',
    ]},
    {'h': 'لماذا يهم', 'p': [
        'الموسيقى هنا ليست زينة: اللعبة تنتقل من ثلوج الجبل الأسود في الجزء الأول إلى أدغال أكيشيما الرطبة، والفريق يسمي الاتجاه «tropical horror». اختيار مؤلف من عالم الموسيقى التجريبية الضجيجية يقول إن الرعب في الجزء الثاني سيكون صوتياً أكثر منه قفزات مفاجئة.',
        'واللعبة تصدر في 28 يناير 2027، أي أن الأغنية تسبقها بأكثر من شهر وتعمل كأول مادة يسمعها الجمهور من العالم الجديد.',
    ]},
]
ud['facts'] = [
    {'k': 'تاريخ الكشف', 'v': '12 ديسمبر 2026'},
    {'k': 'المؤلف', 'v': 'Blanck Mass (Ivor Novello)'},
    {'k': 'أغنية العنوان', 'v': '«Your Eyes» بصوت Ella Boh'},
    {'k': 'إصدار الأغنية', 'v': '18 ديسمبر 2026'},
    {'k': 'إصدار اللعبة', 'v': '28 يناير 2027'},
    {'k': 'آلات مميزة', 'v': 'biwa وhichiriki وshakuhachi'},
]
ud['links'] = [
    {'label': 'الخبر — PlayStation Blog، 12 ديسمبر 2026', 'url': 'https://blog.playstation.com/2026/12/11/the-music-of-until-dawn-2-composer-revealed-soundtrack-detailed/', 'checked_at': '2026-12-13'},
    {'label': 'اللعبة على PlayStation', 'url': 'https://www.playstation.com/en-us/games/until-dawn-2/', 'checked_at': '2026-12-13'},
]
ud['sources'] = [
    {'name': 'PlayStation Blog — The music of Until Dawn 2 (12 ديسمبر 2026)', 'url': 'https://blog.playstation.com/2026/12/11/the-music-of-until-dawn-2-composer-revealed-soundtrack-detailed/'},
    {'name': 'PlayStation — Until Dawn 2', 'url': 'https://www.playstation.com/en-us/games/until-dawn-2/'},
]
ud['tags'] = ['Until Dawn 2', 'PlayStation', 'ألعاب', 'موسيقى']
ud['cover'] = ['ألعاب', 'PlayStation']
ud['notes'] = 'المعلومات من بيان بلايستيشن الرسمي؛ لم نسمع الأغنية ولا الموسيقى، وتاريخ إصدار اللعبة كما ورد في البيان.'
ud['primary'] = [{'label': 'اللعبة — Until Dawn 2 على PlayStation', 'url': 'https://www.playstation.com/en-us/games/until-dawn-2/', 'checked': '2026-12-13'}]
ud['value'] = [
    {'k': 'ما تحصل عليه الآن', 'v': 'أغنية العنوان على البث في 18 ديسمبر قبل اللعبة'},
    {'k': 'هوية الجزء الثاني', 'v': 'رعب استوائي في أكيشيما بدل ثلوج الجبل الأسود'},
    {'k': 'خلفية المؤلف', 'v': 'موسيقى تجريبية ضجيجية وأوركسترالية هجينة'},
    {'k': 'موعد اللعب', 'v': '28 يناير 2027'},
]
ud['image'] = {
    'kind': 'source',
    'src_url': 'https://blog.playstation.com/tachyon/2026/12/6b74010efad710d09ca86d50747a03080cf18a29-scaled.jpg',
    'referer': 'https://blog.playstation.com/2026/12/11/the-music-of-until-dawn-2-composer-revealed-soundtrack-detailed/',
    'source_page': 'https://blog.playstation.com/2026/12/11/the-music-of-until-dawn-2-composer-revealed-soundtrack-detailed/',
    'source_name': 'PlayStation Blog — 12 ديسمبر 2026',
    'credit': 'صورة: PlayStation Blog، 12 ديسمبر 2026',
    'license': 'صورة من المصدر، مستخدمة مع الإسناد',
    'alt': 'صورة من خبر موسيقى Until Dawn 2 على مدونة بلايستيشن',
    'crop': 'asis', 'file': 'assets/img/games-until-dawn-2-music-2026-12-12.jpg'}
ud['evidence'] = {'checked_at': '2026-12-13', 'shots': [{
    'file': 'assets/ev/games-until-dawn-2-music-2026-12-12-obj.jpg',
    'source_url': 'https://www.playstation.com/en-us/games/until-dawn-2/',
    'source_name': 'PlayStation — Until Dawn 2',
    'credit': 'لقطة شاشة: قناص الجديد — صفحة اللعبة على PlayStation',
    'caption': 'صفحة Until Dawn 2 على PlayStation كما ظهرت عند الرصد صباح 13 ديسمبر 2026.',
    'captured_at': '2026-12-13'}], 'read_at': '13 ديسمبر 2026، 07:06 صباحاً بتوقيت القاهرة'}
ud['news_note'] = ('بيان بلايستيشن الرسمي عن الموسيقى قرأناه كاملاً، لكن متصفحنا لم يستطع تحميل صفحة المدونة نفسها '
                   '(خطأ وسيط 502) فلم نلتقط لها لقطة، واللقطة المرفقة لصفحة اللعبة على PlayStation.')

aa = base(
    'apps-android-auto-open-beta-2026-12-12',
    'أندرويد أوتو يفتح بيتا التصميم الجديد للجميع بلا سقف مشاركين',
    'أندرويد أوتو: بيتا مفتوحة للجميع بالتصميم الجديد | قناص الجديد',
    'جوجل فتحت بيتا أندرويد أوتو للجميع بلا حد للمشاركين مع التصميم الجديد، بشرط شاشة لمس في السيارة، بحسب تقرير 9to5Google في 12 ديسمبر 2026.',
    'برنامج بيتا أندرويد أوتو كان ممتلئاً دائماً؛ الآن صار مفتوحاً لكل من يريد تجربة التصميم الجديد، مع تحسينات تطبيقات، وشرط مؤقت لسيارات بشاشة لمس.',
    'apps', 'أدوات وتطبيقات', '2026-12-12')
aa['body'] = [
    {'h': 'ما تغيّر', 'p': [
        'ذكر 9to5Google في 12 ديسمبر 2026 أن جوجل فتحت برنامج بيتا أندرويد أوتو لكل من يريد تجربة التصميم الجديد، وأن البرنامج الذي كان «ممتلئاً» باستمرار لم يبقَ له سقف لعدد المشاركين.',
        'وتضم النسخة الجديدة عدداً من الميزات المضافة وتحديثات لتطبيقات قائمة، بحسب التقرير الذي يصف واجهة مصممة حول المحادثة مع Gemini.',
    ]},
    {'h': 'الشروط', 'p': [
        'هناك قيود قليلة: أهمها أن السيارات التي لا تحتوي شاشة لمس غير مدعومة في الوقت الحالي، وقالت جوجل إن الدعم سيأتي في تحديث لاحق. والتسجيل يتم من صفحة البرنامج في متجر Play، ويمكن الخروج منه في أي وقت من الصفحة نفسها.',
    ]},
    {'h': 'لماذا يهم', 'p': [
        'بيتا مغلقة تعني أن معظم المستخدمين لا يرون التصميم الجديد إلا بعد شهور؛ وفتحها يعني أن أي مالك سيارة بشاشة لمس يستطيع تجربة الواجهة الآن والإبلاغ عن مشاكلها قبل وصولها للجميع.',
    ]},
]
aa['facts'] = [
    {'k': 'تاريخ التقرير', 'v': '12 ديسمبر 2026'},
    {'k': 'حالة البيتا', 'v': 'مفتوحة بلا سقف مشاركين'},
    {'k': 'شرط مؤقت', 'v': 'شاشة لمس في السيارة'},
    {'k': 'مكان التسجيل', 'v': 'صفحة التطبيق في متجر Play'},
]
aa['links'] = [
    {'label': 'التقرير — 9to5Google، 12 ديسمبر 2026', 'url': 'https://9to5google.com/2026/12/12/google-opens-android-auto-beta-to-everyone-as-redesign-rolls-out/', 'checked_at': '2026-12-13'},
    {'label': 'التطبيق — متجر Play', 'url': 'https://play.google.com/store/apps/details?id=com.google.android.projection.gearhead', 'checked_at': '2026-12-13'},
]
aa['sources'] = [
    {'name': '9to5Google — Google opens Android Auto beta to everyone (12 ديسمبر 2026)', 'url': 'https://9to5google.com/2026/12/12/google-opens-android-auto-beta-to-everyone-as-redesign-rolls-out/'},
    {'name': 'Google Play — Android Auto', 'url': 'https://play.google.com/store/apps/details?id=com.google.android.projection.gearhead'},
]
aa['tags'] = ['أندرويد أوتو', 'جوجل', 'تطبيقات', 'بيتا']
aa['cover'] = ['تطبيقات', 'جوجل']
aa['notes'] = 'التفاصيل من تقرير 9to5Google ولم نرَ إعلاناً رسمياً من جوجل؛ صفحة Play تفتح لكنها لا تؤكد شروط البيتا بنفسها.'
aa['primary'] = [{'label': 'التطبيق — Android Auto على متجر Play', 'url': 'https://play.google.com/store/apps/details?id=com.google.android.projection.gearhead', 'checked': '2026-12-13'}]
aa['value'] = [
    {'k': 'ما يتغيّر للمستخدم', 'v': 'الدخول للبيتا صار متاحاً بلا انتظار أو سقف'},
    {'k': 'من هو مستثنى الآن', 'v': 'سيارات بلا شاشة لمس'},
    {'k': 'كيف تخرج', 'v': 'من صفحة البرنامج نفسها في متجر Play'},
    {'k': 'حدّ الخبر', 'v': 'مبني على تقرير صحفي لا على بيان من جوجل'},
]
aa['image'] = {
    'kind': 'screenshot',
    'src_url': 'https://play.google.com/store/apps/details?id=com.google.android.projection.gearhead',
    'referer': 'https://play.google.com/',
    'source_page': 'https://play.google.com/store/apps/details?id=com.google.android.projection.gearhead',
    'source_name': 'Google Play — Android Auto',
    'credit': 'لقطة شاشة: قناص الجديد — صفحة Android Auto على متجر Play',
    'license': 'لقطة من صفحة التطبيق الرسمية، مستخدمة مع الإسناد',
    'alt': 'صفحة تطبيق Android Auto على متجر Google Play',
    'crop': 'asis', 'file': 'assets/img/apps-android-auto-open-beta-2026-12-12.jpg'}
aa['evidence'] = {'checked_at': '2026-12-13', 'shots': [{
    'file': 'assets/ev/apps-android-auto-open-beta-2026-12-12-obj.jpg',
    'source_url': 'https://play.google.com/store/apps/details?id=com.google.android.projection.gearhead',
    'source_name': 'Google Play — Android Auto',
    'credit': 'لقطة شاشة: قناص الجديد — متجر Play',
    'caption': 'صفحة Android Auto على متجر Play كما ظهرت عند الرصد صباح 13 ديسمبر 2026.',
    'captured_at': '2026-12-13'}], 'read_at': '13 ديسمبر 2026، 07:06 صباحاً بتوقيت القاهرة'}
aa['news_note'] = 'التقرير الصحفي هو مصدر الخبر، ولا نضيف كروت تغطية أخرى؛ اللقطة من صفحة التطبيق الرسمية.'

new = [halo, ud, aa]
items = [x for x in items if x['slug'] not in {n['slug'] for n in new}] + new
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('items', len(items))
for n in new:
    print(len(n['seo_desc']), n['slug'])
