# -*- coding: utf-8 -*-
"""27 December 2026 edition: Lebanon strike, SoulPlay-27B, Vector Siege."""
import json, os
from PIL import Image

REPO = "/tmp/d6"
P = os.path.join(REPO, "data/items.json")
items = json.load(open(P, encoding="utf-8"))
D = "2026-12-27"
S = "/tmp/shots27/"

IDF = "https://www.idf.il/en/mini-sites/idf-press-releases-israel-at-war/december-26-pr/hezbollahs-chief-of-staff-bilal-abu-issa-struck-in-the-mount-lebanon-area/"
AP = "https://apnews.com/article/israel-strike-hezbollah-6258d868814cc80d84033723ce013083"
I24 = "https://www.i24news.tv/en/news/israel/defense/artc-hezbollah-confirms-chief-of-staff-killed-in-israeli-strike-south-of-beirut"
HF = "https://huggingface.co/AATensorPlay/SoulPlay-27B"
TP = "https://www.tensorplay.cn/blog/posts/soulplay-27b-release/"
STEAM = "https://store.steampowered.com/app/5807630/"
STEAMNEWS = "https://store.steampowered.com/news/app/5807630/view/617719704881988816"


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


leb = {
 "id": "world-lebanon-abu-issa-2026-12-26", "slug": "world-lebanon-abu-issa-2026-12-26", "kind": "خبر",
 "title": "إسرائيل تعلن استهداف رئيس أركان حزب الله بلال أبو عيسى قرب بيروت وحزب الله يؤكد مقتله",
 "seo_title": "مقتل بلال أبو عيسى رئيس أركان حزب الله | قناص الجديد",
 "seo_desc": "الجيش الإسرائيلي أعلن استهداف بلال أبو عيسى رئيس أركان حزب الله في منطقة جبل لبنان يوم 26 ديسمبر 2026، وحزب الله أكد مقتله في اليوم التالي.",
 "excerpt": "الجيش الإسرائيلي قال إن سلاح الجو ضرب بلال أبو عيسى في مخبأ بمنطقة جبل لبنان يوم السبت 26 ديسمبر 2026 «لإزالة تهديد فوري»، وأعلن حزب الله في اليوم التالي مقتله، في أقرب ضربة إسرائيلية إلى بيروت منذ شهور.",
 "category": "news-trends", "subcategory": "العالم", "date": D, "event_date": "2026-12-26",
 "body": [
  {"h": "ما أعلنه الجيش الإسرائيلي", "p": [
   "بيان المتحدث باسم الجيش الإسرائيلي بتاريخ 26 ديسمبر 2026 يقول إن سلاح الجو، بتوجيه من الاستخبارات، ضرب بلال أبو عيسى في مخبأ في منطقة جبل لبنان «لإزالة تهديد فوري».",
   "البيان يذكر أن أبو عيسى تولى منصب رئيس أركان حزب الله قبل نحو سنة، خلفاً ل هيثم علي طبطبائي الذي قُتل في نوفمبر من العام الماضي.",
   "ويضيف أنه انضم إلى حزب الله في بداية التسعينيات وتولى مناصب عسكرية وأمنية عدة، منها الإشراف على «القوة الخاصة» في جنوب لبنان، ومسؤولية ملف الضفة الغربية في الوحدة المكلفة بالاتصال والدعم."]},
  {"h": "الواقعة كما وصفها شهود ووكالة", "p": [
   "أسوشيتد برس نقلت عن الجيش الإسرائيلي أنه استهدف عضواً بارزاً في الجناح العسكري لحزب الله في منطقة جبل لبنان قرب بيروت، ووصفتها بأنها أقرب ضربة إسرائيلية إلى العاصمة اللبنانية منذ عدة أشهر.",
   "مقاطع متداولة على الشبكات الاجتماعية أظهرت دخاناً يتصاعد من مبنى سكني في منطقة ضهر الحص، جنوب شرق بيروت، والوكالة الوطنية للإعلام اللبنانية قالت إن مبنى سكنياً استُهدف.",
   "أسوشيتد برس ذكرت وقتها أنه لم تصل معلومات فورية عن عدد الضحايا، ولم يصدر تعليق فوري من حزب الله."]},
  {"h": "تأكيد حزب الله", "p": [
   "في 27 ديسمبر 2026 أعلن حزب الله مقتل رئيس أركانه بلال أبو عيسى في الضربة، بحسب ما نقلته قناة i24NEWS.",
   "الوكالة نفسها ذكرت أن هذه أول ضربة تطال شخصية بارزة في الحزب منذ تولي رئيس الوزراء جادي آيزنكوت منصبه."]},
  {"h": "ما لم يُحسم", "p": [
   "عدد الضحايا المدنيين في المبنى لم يكن مؤكداً في المصادر التي رصدناها، ولا يوجد إحصاء رسمي لبناني منشور في اللحظة نفسها.",
   "البيان الإسرائيلي لا يذكر مكاناً أدق من «منطقة جبل لبنان»، والتفاصيل الميدانية من الصحافة لا من البيان.",
   "لم نجد رداً رسمياً إيرانياً أو من حزب الله على التفاصيل العسكرية للضربة وقت النشر."]},
 ],
 "facts": [
  {"k": "التاريخ", "v": "السبت 26 ديسمبر 2026"},
  {"k": "الهدف", "v": "بلال أبو عيسى، رئيس أركان حزب الله"},
  {"k": "المكان", "v": "منطقة جبل لبنان، قرب بيروت"},
  {"k": "المنفّذ", "v": "سلاح الجو الإسرائيلي بتوجيه استخباراتي"},
  {"k": "الخلف", "v": "خلف هيثم علي طبطبائي الذي قُتل في نوفمبر 2025"},
  {"k": "التأكيد", "v": "حزب الله أعلن مقتله في 27 ديسمبر 2026"},
  {"k": "عدد الضحايا", "v": "غير مؤكد في المصادر وقت الرصد"},
 ],
 "links": [
  {"label": "بيان المتحدث باسم الجيش الإسرائيلي — 26 ديسمبر 2026", "url": IDF, "checked_at": D},
  {"label": "أسوشيتد برس — 26 ديسمبر 2026", "url": AP, "checked_at": D},
  {"label": "i24NEWS — تأكيد حزب الله، 27 ديسمبر 2026", "url": I24, "checked_at": D},
 ],
 "sources": [
  {"name": "IDF Spokesperson — Hezbollah's Chief of Staff, Bilal Abu Issa, Struck in the Mount Lebanon Area، 26 ديسمبر 2026", "url": IDF},
  {"name": "AP — Israel says it targets Hezbollah official in the first strike near the Lebanese capital in months، 26 ديسمبر 2026", "url": AP},
  {"name": "i24NEWS — Hezbollah confirms chief of staff killed in Israeli strike south of Beirut، 27 ديسمبر 2026", "url": I24},
 ],
 "tags": ["لبنان", "حزب الله", "إسرائيل", "بيروت"],
 "verified": True,
 "notes": "التفاصيل العسكرية من بيان الجيش الإسرائيلي نفسه، والوصف الميداني من أسوشيتد برس، وتأكيد المقتل من إعلان حزب الله كما نقلته i24NEWS في 27 ديسمبر. عدد الضحايا غير مؤكد ولم نجد إحصاء رسمياً لبنانياً وقت الرصد.",
 "cover": ["لبنان", "العالم"],
 "published": D, "status": "موثق",
 "primary": [{"label": "بيان الجيش الإسرائيلي الرسمي", "url": IDF, "checked": D}],
 "news": [
  {"outlet": "AP", "headline": "Israel says it targets Hezbollah official in the first strike near the Lebanese capital in months",
   "date": "2026-12-26", "url": AP,
   "summary": "أسوشيتد برس تورد أن الضربة وقعت في منطقة جبل لبنان قرب بيروت وأنها الأقرب إلى العاصمة منذ شهور، مع دخان من مبنى سكني في ضهر الحص ونفي وجود معلومات فورية عن الضحايا."},
  {"outlet": "i24NEWS", "headline": "Hezbollah confirms chief of staff killed in Israeli strike south of Beirut",
   "date": "2026-12-27", "url": I24,
   "summary": "إعلان حزب الله مقتل بلال أبو عيسى، ووصف الضربة بأنها أول استهداف لشخصية بارزة في الحزب منذ تولي رئيس الوزراء جادي آيزنكوت منصبه."},
 ],
 "value": [
  {"k": "الفكرة في سطر", "v": "ضربة إسرائيلية تقتل رئيس أركان حزب الله قرب بيروت"},
  {"k": "الأهمية", "v": "أقرب ضربة إلى العاصمة اللبنانية منذ شهور"},
  {"k": "ما ينقص", "v": "عدد الضحايا غير مؤكد رسمياً"},
  {"k": "التوثيق", "v": "بيان الجيش + تغطية ميدانية + تأكيد الحزب"},
 ],
 "image": {"kind": "screenshot", "src_url": IDF, "referer": IDF, "source_page": IDF,
  "source_name": "IDF Spokesperson", "credit": "لقطة شاشة: قناص الجديد — IDF",
  "license": "لقطة من بيان عسكري منشور، مستخدمة مع الإسناد",
  "alt": "صفحة بيان الجيش الإسرائيلي وفيها عنوان Hezbollah's Chief of Staff, Bilal Abu Issa, Struck in the Mount Lebanon Area وتاريخ 26.12.26",
  "crop": "cover", "file": ""},
 "evidence": {"checked_at": D, "read_at": "27 ديسمبر 2026، 07:33 صباحاً بتوقيت القاهرة",
  "shots": [shot("world-lebanon-abu-issa-2026-12-26", S + "idf.png", IDF, "IDF Spokesperson",
                 "لقطة شاشة: قناص الجديد — IDF",
                 "بيان الجيش الإسرائيلي كما ظهر عند الرصد، وفيها تاريخ 26.12.26 وعنوان البيان.")]},
}

soul = {
 "id": "ai-soulplay-27b-2026-12-26", "slug": "ai-soulplay-27b-2026-12-26", "kind": "أداة",
 "title": "SoulPlay-27B: نموذج محادثة مفتوح الأوزان برخصة Apache 2.0 مدرَّب على شرائح صينية",
 "seo_title": "SoulPlay-27B نموذج محادثة مفتوح 27B | قناص الجديد",
 "seo_desc": "نموذج محادثة ثنائي اللغة بـ27 مليار معامل وأوزان مفتوحة برخصة Apache 2.0، مبني على Qwen3.8-27B ومدرَّب على شرائح MetaX C550 المحلية، مع نسخة GGUF للتشغيل المحلي.",
 "excerpt": "TensorPlay نشرت SoulPlay-27B على Hugging Face: نموذج محادثة ثنائي اللغة (صيني وإنجليزي) بـ27.8 مليار معامل، أوزان مفتوحة برخصة Apache 2.0، مبني على Qwen3.8-27B ومدرَّب على شرائح MetaX C550 المحلية.",
 "category": "ai-tools", "subcategory": "أدوات برمجة", "date": D, "event_date": "2026-12-26",
 "body": [
  {"h": "ما نُشر", "p": [
   "مستودع AATensorPlay على Hugging Face يحمل SoulPlay-27B: نموذج محادثة ثنائي اللغة (صيني وإنجليزي) بأوزان مفتوحة، أُنشئ في 26 ديسمبر 2026.",
   "عدد المعاملات المسجّل في المستودع 27,781,427,952، والرخصة Apache 2.0 حسب وسوم المستودع، وهي رخصة تسمح بالاستخدام التجاري مع الإسناد.",
   "بطاقة النموذج تصفه بأنه «نموذج محادثة متعدد الوسائط ثنائي اللغة، مصمَّم لحوار طبيعي ذي أساس عاطفي»، وأنه بُني بـ«TensorPlay Mega» على شرائح MetaX C550 محلية الصنع.",
   "المستودع يذكر أن النموذج مبني على Qwen/Qwen3.8-27B، وله نسخة GGUF وأخرى مكمَّمة W4A16 للتشغيل المحلي."]},
  {"h": "لماذا يهم", "p": [
   "معظم النماذج المفتوحة تأتي من شركات أمريكية أو صينية كبرى؛ هذا الإصدار يأتي من فريق صغير ويوثّق سلسلة التدريب على عتاد غير إنفيديا.",
   "رخصة Apache 2.0 أخف قيوداً من الرخص المخصّصة التي تضعها بعض الشركات على أوزانها.",
   "وجود نسخة GGUF يعني إمكانية التشغيل على أجهزة شخصية بذاكرة كافية، لا على مراكز بيانات فقط."]},
  {"h": "ما لم يُثبت بعد", "p": [
   "لا توجد في المستودع أرقام مقارنة معيارية منشورة يمكن التحقق منها، ولا مراجعة مستقلة للنموذج.",
   "وصف «الأساس العاطفي» وصف من الفريق نفسه، ولم نجده مقيساً بمعيار معروف.",
   "لم نُجرِّب النموذج، ولا نعرف جودة العربية فيه؛ اللغة المعلنة في الوسوم هي الصينية والإنجليزية."]},
 ],
 "facts": [
  {"k": "المطوّر", "v": "AATensorPlay / TensorPlay"},
  {"k": "الحجم", "v": "27.8 مليار معامل"},
  {"k": "الرخصة", "v": "Apache 2.0"},
  {"k": "الأساس", "v": "Qwen3.8-27B"},
  {"k": "اللغات", "v": "الصينية والإنجليزية"},
  {"k": "التدريب", "v": "شرائح MetaX C550 محلية"},
  {"k": "الإتاحة", "v": "أوزان كاملة + GGUF + نسخة W4A16"},
  {"k": "تاريخ الإنشاء", "v": "26 ديسمبر 2026"},
 ],
 "links": [{"label": "بطاقة SoulPlay-27B على Hugging Face", "url": HF, "checked_at": D}],
 "sources": [
  {"name": "Hugging Face — AATensorPlay/SoulPlay-27B، بطاقة النموذج", "url": HF},
  {"name": "TensorPlay — Releasing SoulPlay-27B، بيان الفريق", "url": TP},
 ],
 "tags": ["نماذج مفتوحة", "ذكاء اصطناعي", "محادثة", "Apache"],
 "verified": True,
 "notes": "الحجم والرخصة وتاريخ الإنشاء من بيانات مستودع Hugging Face (فحص 27 ديسمبر 2026). وصف «الأساس العاطفي» من بطاقة النموذج نفسها ولا يوجد معيار منشور يقيسه، ولا مراجعة مستقلة، ولم نُجرّب النموذج.",
 "cover": ["ذكاء اصطناعي", "نماذج مفتوحة"],
 "published": D, "status": "موثق",
 "primary": [{"label": "بطاقة النموذج على Hugging Face", "url": HF, "checked": D}],
 "news": [],
 "value": [
  {"k": "الفكرة في سطر", "v": "نموذج محادثة 27B مفتوح برخصة تجارية"},
  {"k": "لمن", "v": "من يريد تشغيله محلياً أو البناء عليه"},
  {"k": "ما يميزه", "v": "تدريب موثّق على عتاد غير إنفيديا"},
  {"k": "ما لم يُثبت", "v": "لا أرقام معيارية ولا مراجعة مستقلة"},
 ],
 "image": {"kind": "screenshot", "src_url": HF, "referer": HF, "source_page": HF,
  "source_name": "Hugging Face", "credit": "لقطة شاشة: قناص الجديد — Hugging Face",
  "license": "لقطة من صفحة نموذج منشورة، مستخدمة مع الإسناد",
  "alt": "صفحة SoulPlay-27B على Hugging Face وفيها 28B معامل ووسم License: apache-2.0",
  "crop": "cover", "file": ""},
 "evidence": {"checked_at": D, "read_at": "27 ديسمبر 2026، 07:33 صباحاً بتوقيت القاهرة",
  "shots": [shot("ai-soulplay-27b-2026-12-26", S + "soul.png", HF, "Hugging Face",
                 "لقطة شاشة: قناص الجديد — Hugging Face",
                 "بطاقة النموذج كما ظهرت عند الرصد، وفيها الحجم ووسم الرخصة Apache 2.0 والأساس Qwen3.8-27B.")]},
}

vs = {
 "id": "games-vector-siege-2026-12-26", "slug": "games-vector-siege-2026-12-26", "kind": "لعبة",
 "title": "«فيكتور سيج»: معارك دبابات نيون 5 ضد 5 صدرت على Steam يوم 26 ديسمبر",
 "seo_title": "Vector Siege صدرت على Steam في 26 ديسمبر | قناص الجديد",
 "seo_desc": "لعبة تصويب جماعية بدبابات نيون من Conundrum Studios صدرت على Steam في 26 ديسمبر 2026: معارك 5 ضد 5 وترقيات داخل المباراة ودعم للعب الفردي مع لاعبين آليين.",
 "excerpt": "Vector Siege لعبة تصويب بدبابات نيون صدرت على Steam يوم 26 ديسمبر 2026 من الاستوديو المستقل Conundrum Studios: معارك 5 ضد 5، وقدرات خاصة لكل دبابة، وترقيات داخل المباراة، ولعب فردي مع لاعبين آليين.",
 "category": "games", "subcategory": "كمبيوتر وكونسول", "date": D, "event_date": "2026-12-26",
 "body": [
  {"h": "ما صدر", "p": [
   "صفحة اللعبة على Steam تعلن تاريخ إصدار 26 ديسمبر 2026، والمطوّر والناشر Conundrum Studios.",
   "إعلان الإصدار على Steam في اليوم نفسه يقول إن اللعبة متاحة الآن.",
   "الصفحة تعرض «No user reviews» وقت الرصد، أي أنها لم تجمع مراجعات كافية لإظهار تقييم."]},
  {"h": "اللعبة", "p": [
   "الوصف الرسمي: قُد دبابات نيون سريعة في معارك تصويب 5 ضد 5، واستخدم قدرات وأسلحة نهائية لكل دبابة، وطوّر دبابتك داخل المباراة، وسيطر على أهداف المباراة.",
   "اللعب فردي أو مع أصدقاء أو أونلاين مع تعبئة تلقائية للفرق بلاعبين آليين.",
   "الوسوم التي يضعها اللاعبون: Hero Shooter وTanks وArena Shooter وVehicular Combat."]},
  {"h": "قبل ما تشتري", "p": [
   "مفيش مراجعات للمستخدمين وقت الرصد، فالحكم على اللعبة من وصف الناشر فقط.",
   "الاستوديو مستقل وصغير (Conundrum Studios)، واللعبة جماعية تعتمد على وجود لاعبين آخرين، وهو ما لا يضمنه استوديو جديد في أول أيام الإصدار.",
   "الوصف يذكر لاعبين آليين لتعبئة الفرق، وهو حل مؤقت شائع في الألعاب الجماعية الصغيرة لكنه لا يعوّض مجتمعاً حقيقياً."]},
 ],
 "facts": [
  {"k": "الإصدار", "v": "26 ديسمبر 2026"},
  {"k": "المنصة", "v": "Steam (كمبيوتر)"},
  {"k": "المطوّر والناشر", "v": "Conundrum Studios"},
  {"k": "النوع", "v": "تصويب جماعي بدبابات"},
  {"k": "حجم الفريق", "v": "5 ضد 5"},
  {"k": "المراجعات", "v": "لا يوجد تقييم وقت الرصد"},
 ],
 "links": [
  {"label": "صفحة اللعبة على Steam", "url": STEAM, "checked_at": D},
  {"label": "إعلان الإصدار على Steam — 26 ديسمبر 2026", "url": STEAMNEWS, "checked_at": D},
 ],
 "sources": [
  {"name": "Steam — Vector Siege، صفحة المتجر", "url": STEAM},
  {"name": "Steam News — Vector Siege Is Now Live on Steam!، 26 ديسمبر 2026", "url": STEAMNEWS},
 ],
 "tags": ["ألعاب", "Steam", "تصويب", "لعبة مستقلة"],
 "verified": True,
 "notes": "الحقائق من صفحة المتجر وإعلان الإصدار يوم 27 ديسمبر 2026. الصفحة تعرض «No user reviews» وقت الرصد، فمافيش تقييم للمستخدمين.",
 "cover": ["ألعاب", "Steam"],
 "published": D, "status": "موثق",
 "primary": [{"label": "صفحة اللعبة على Steam", "url": STEAM, "checked": D}],
 "news": [],
 "value": [
  {"k": "الفكرة في سطر", "v": "دبابات نيون في معارك 5 ضد 5"},
  {"k": "لمن", "v": "من يحب ألعاب التصويب الجماعية السريعة"},
  {"k": "تحذير", "v": "لا مراجعات وقت الرصد"},
  {"k": "الاعتماد", "v": "على لاعبين آخرين، مع تعبئة بلاعبين آليين"},
 ],
 "image": {"kind": "screenshot", "src_url": STEAM, "referer": STEAM, "source_page": STEAM,
  "source_name": "Steam", "credit": "لقطة شاشة: قناص الجديد — Steam",
  "license": "لقطة من صفحة متجر منشورة، مستخدمة مع الإسناد",
  "alt": "صفحة Vector Siege على Steam وفيها تاريخ الإصدار 26 Dec 2026 والمطوّر Conundrum Studios",
  "crop": "cover", "file": ""},
 "evidence": {"checked_at": D, "read_at": "27 ديسمبر 2026، 07:33 صباحاً بتوقيت القاهرة",
  "shots": [shot("games-vector-siege-2026-12-26", S + "vs.png", STEAM, "Steam",
                 "لقطة شاشة: قناص الجديد — Steam",
                 "صفحة المتجر كما ظهرت عند الرصد، وفيها العنوان ووصف اللعبة وتاريخ الإصدار 26 ديسمبر 2026.")]},
}

new = [leb, soul, vs]
slugs = {it["slug"] for it in new}
items = [it for it in items if it["slug"] not in slugs]
SRC = {"world-lebanon-abu-issa-2026-12-26": "idf.png",
       "ai-soulplay-27b-2026-12-26": "soul.png",
       "games-vector-siege-2026-12-26": "vs.png"}
for it in new:
    it["image"]["file"] = cover(it["slug"], S + SRC[it["slug"]])
    items.append(it)

items.sort(key=lambda x: (x.get("date") or "", x.get("slug") or ""))
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

for it in new:
    print(f"{it['slug']}: seo_title={len(it['seo_title'])} seo_desc={len(it['seo_desc'])} title={len(it['title'])}")
print("items:", len(items))
