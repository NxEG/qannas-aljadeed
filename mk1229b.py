# -*- coding: utf-8 -*-
"""29 Dec 2026 corrections after the gate run.

- nature.com is STILL down: a real browser at 07:31 Cairo shows the Springer Nature
  503 page for all three articles. web_fetch returned cached text, so the earlier
  restoration was wrong. Put the PMC primaries back and keep the outage entry alive
  with fresh evidence and a 31 Dec review date.
- thelancet.com answers 403 to our checker but rendered fully in a real browser:
  a blocked_note, not an outage.
- Codex item: OpenAI's own help article is the object; 9to5Mac becomes news.
- news_note for the four items with no separate coverage.
"""
import json, os

REPO = "/tmp/d6"
P = os.path.join(REPO, "data/items.json")
items = json.load(open(P, encoding="utf-8"))
by = {x["slug"]: x for x in items}
D = "2026-12-29"

# ---------------------------------------------------------------- nature.com revert
m = by["muscle-glucose-pathway-discovery"]
m["primary"] = [{"label": "الورقة كاملة على PubMed Central (Communications Biology)",
                 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13785601/", "checked": D}]
m["links"][0] = {"label": "النسخة الكاملة على PubMed Central — Communications Biology",
                 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13785601/", "checked_at": D}
m["notes"] = ("الورقة العلمية هي المرجع، وبيان الجامعة يشرحها لغير المتخصصين. الورقة منشورة في Communications Biology، "
              "ورابط الناشر (nature.com) متعطّل مؤقتاً ويرد 503، فالرابط الأساسي يوصّل للنسخة الكاملة نفسها على PubMed Central بنفس DOI. "
              "مراجعة: 31 ديسمبر — لو رجع الناشر يُعاد الرابط الأصلي وتُمسح الملاحظة.")

t = by["medicine-teen-depression"]
t["primary"] = [{"label": "الورقة كاملة على PubMed Central (Nature Genetics)",
                 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13851631/", "checked": D}]
t["links"][0] = {"label": "النسخة الكاملة على PubMed Central — Nature Genetics",
                 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13851631/", "checked_at": D}
t["notes"] = ("الورقة في Nature Genetics هي المرجع؛ البيان الصحفي للمعهد يلخص الأرقام. الورقة منشورة في Nature Genetics، "
              "ورابط الناشر (nature.com) متعطّل مؤقتاً ويرد 503، فالرابط الأساسي يوصّل للنسخة الكاملة نفسها على PubMed Central بنفس DOI. "
              "مراجعة: 31 ديسمبر — لو رجع الناشر يُعاد الرابط الأصلي وتُمسح الملاحظة.")

s = by["med-sanitation-stunting-mozambique-2026-12-18"]
s["notes"] = ("الأرقام من ملخص الدراسة المنشورة في Nature Communications؛ متابعة مقطعية لتجربة قائمة، ونتائجها خاصة بسياق مابوتو. "
              "الورقة منشورة في Nature Communications ورابطها الأساسي هو رابط الناشر؛ ولا توجد نسخة مطابقة لها على arXiv أو PubMed Central وقت المراجعة، "
              "فلم نستبدله بورقة أخرى. الناشر متعطّل مؤقتاً (503) والمراجعة 31 ديسمبر.")

h = by["science-hubble-magnetic-siphoning-2026-12-24"]
h["notes"] = ("الورقة المنشورة في Nature Astronomy يوم 24 ديسمبر 2026، وموقع الناشر يرد الآن بصفحة تحدٍّ آلي (503) "
              "فالرابط الأساسي نسخة arXiv الكاملة، وبيان ESA/Hubble يذكر النشر في المجلة. الأرقام من البيان والنسخة.")

json.dump([{
    "host": "nature.com",
    "since": "2026-12-25",
    "review_by": "2026-12-31",
    "evidence": ("29 ديسمبر 2026، 07:31 بتوقيت القاهرة: متصفح حقيقي (كروم سحابي) فتح ثلاث صفحات مقالات في nature.com "
                 "(s42003-026-10848-y، s41588-026-02849-8، s41467-026-79921-8) فعرض صفحة Springer Nature نفسها: "
                 "HTTP 503 Service Unavailable، «This Springer Nature service is currently unavailable»، "
                 "«Error details: 503 Backend is unhealthy». ونفس الرد 503 من فاحصنا الآلي (curl) في 29 ديسمبر 07:31. "
                 "سبق ذلك نفس الرد 25 و27 ديسمبر."),
    "approved": "main، 25 ديسمبر 2026",
    "scope": "استثناء مؤقت لانقطاع الناشر نفسه، لا لحجب ولا للينك ميت عندنا",
    "extended": ("27 ديسمبر 2026: لا يزال 503، مُدّت المراجعة يومين. "
                 "29 ديسمبر 2026: أداة قراءة الصفحات أعادت نص المقالات من ذاكرة وسيطة فبدا الناشر عائداً، "
                 "لكن المتصفح الحقيقي أثبت أن 503 ما زال قائماً، فرددنا الروابط إلى PMC ومُدّت المراجعة إلى 31 ديسمبر."),
}], open(os.path.join(REPO, "data/publisher-outages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ lancet note
LANCET_NOTE = ("403 من thelancet.com لفاحصنا الآلي. فحصنا الصفحة في متصفح كامل (كروم سحابي) "
               "بتاريخ 2026-12-29 الساعة 07:28 بتوقيت القاهرة، وعُرضت صفحة الورقة كاملة بعنوانها وقسم Summary.")
f = by["med-danflu2-high-dose-influenza-2026-12-28"]
f["primary"][0]["blocked_note"] = LANCET_NOTE
f["links"][0]["blocked_note"] = LANCET_NOTE
f["sources"][0]["blocked_note"] = LANCET_NOTE
f["image"]["blocked_note"] = LANCET_NOTE
for sh in f["shots"]:
    sh["blocked_note"] = LANCET_NOTE
for sh in f["evidence"]["shots"]:
    sh["blocked_note"] = LANCET_NOTE
f["news_note"] = ("لا نضيف تغطية صحفية هنا؛ المادة مبنية على الورقة نفسها على موقع لانسيت، "
                  "والأرقام كلها من ملخصها ونتائجها لا من خبر عنها.")

# --------------------------------------------------------------- news notes (4)
by["egypt-dollar-treasury-bills-2026-12-28"]["news_note"] = (
    "لا نضيف خبراً مستقلاً هنا؛ تقرير فوربس الشرق الأوسط هو نفسه ناقل نتائج عطاء البنك المركزي، "
    "ولا نضيف رقماً من خبر آخر بلا مصدر مستقل.")
by["games-borrowed-glow-2026-12-28"]["news_note"] = (
    "لا يوجد خبر منشور عن اللعبة نفسها: صفحة Steam هي المرجع للتاريخ والسعر والوصف، "
    "ولا نضيف مراجعة صحفية لأن اللعبة صدرت اليوم وست مراجعات مستخدمين فقط وقت الرصد.")
by["ai-antigravity-apps-2026-12-28"]["news_note"] = (
    "لا نضيف خبراً صحفياً هنا؛ الإعلان الرسمي في منتدى مطوري جوجل هو المصدر، "
    "وتغطية SecurityOnline ذُكرت في المصادر لتفصيل الأهلية لا للأرقام.")

# ------------------------------------------------------------- codex: own doc as object
DOC = "https://help.openai.com/en/articles/20001545-using-codex-cloud"
cx = by["app-codex-cloud-ios-preview-2026-12-28"]
cx["title"] = "أوبن إيه آي تتيح تجربة تطبيق آيفون أو آيباد في المتصفح من كوديكس كلاود بلا إكس كود"
cx["seo_title"] = "كوديكس كلاود: معاينة تطبيقات آيفون بلا إكس كود | قناص الجديد"
cx["seo_desc"] = ("مستند أوبن إيه آي: مشتركو Plus وPro وBusiness يستطيعون تجربة تطبيق آيفون أو آيباد "
                  "في المتصفح من كوديكس كلاود بلا إكس كود، والتثبيت ما زال يحتاج ماك.")
cx["excerpt"] = ("مستند دعم أوبن إيه آي الرسمي أضاف قسماً لتجربة تطبيقات آيفون وآيباد: من مهمة سحابية في كوديكس كلاود "
                 "تصف التطبيق وتطلب معاينة، تجرب الأزرار في المتصفح وتطلب التعديل، وتفتح الرابط الخاص على هاتفك بعد تسجيل الدخول. "
                 "المعاينة تدعم آيفون وآيباد ولا تدعم أندرويد أو Apple Watch، وفتح الرابط لا يثبّت التطبيق: البناء والتوقيع والتثبيت "
                 "يحتاج ماك بإكس كود. المتاح: Plus وPro وBusiness الذين لديهم وصول لكوديكس كلاود.")
cx["body"] = [
 {"h": "ما يقوله مستند أوبن إيه آي", "p": [
  "مستند «Using Codex Cloud» في مركز دعم أوبن إيه آي فيه قسم بعنوان «تجربة تطبيق آيفون أو آيباد»: إذا كان لديك وصول لكوديكس كلاود على شات جي بي تي Plus أو Pro أو Business، يمكنك تجربة تطبيق آيفون أو آيباد في المتصفح بلا إعداد إكس كود.",
  "الطريقة كما كتبها المستند: في مهمة سحابية، صف التطبيق الذي تريد بناءه واطلب من كوديكس أن يعرض لك معاينة، وجرّب الأزرار في المعاينة ثم أخبر كوديكس بما تريد تغييره. ولتجربته على هاتفك، سجّل الدخول بالحساب صاحب البيئة السحابية وافتح الرابط الخاص من المحادثة.",
  "الحدود مذكورة صريحة: المعاينة تدعم تطوير آيفون وآيباد، ومعاينات أندرويد وApple Watch غير مدعومة.",
  "وفتح الرابط لا يثبّت التطبيق. لبناء التطبيق الأصلي وتوقيعه وتثبيته تحتاج ماك يعمل بإكس كود."]},
 {"h": "الإعلان الذي جذب الانتباه", "p": [
  "حساب OpenAI Developers على إكس نشر يوم 28 ديسمبر 2026: «يمكنك الآن بناء ومعاينة تطبيقات آيفون من الآيفون. على الحاسب أو الموبايل، صف تطبيق iOS الذي تريده في كوديكس كلاود، وتفاعل مع معاينة حية بجانب محادثتك، وعدّل كما تمضي. بلا إعداد إكس كود».",
  "تقرير 9to5Mac في اليوم نفسه شرح العرض: طلب «أضف شقلبات للعبتي على iOS» فعدّل كوديكس ملف Tricks.swift وأضاف زر Flip في لعبة تزلج اسمها Powderline، يحتسب 500 نقطة عند الضغط عليه في الهواء، ويمكن طلب نقل الزر إذا كان بعيداً عن الإبهام.",
  "قبل ذلك، في مايو، كان كوديكس على الآيفون يبدأ مهمة على ماك ويتابعها من الموبايل. الفرق الآن أن أوبن إيه آي هي من توفّر الحاسب لا جهاز المستخدم."]},
 {"h": "لماذا يهم", "p": [
  "العقبة العملية في أدوات «البرمجة بالمحادثة» كانت أنك تبني على الموبايل ثم تحتاج جهازاً آخر لترى النتيجة. المعاينة تنقل خطوة الرؤية إلى المتصفح على الجهاز نفسه.",
  "التقرير يذكر أن ذا إنفورميشن نشرت هذا العام أن آبل اعترضت على طريقة تعامل أدوات مثل Replit مع المعاينة على الآيفون، وأن فتح المعاينة في المتصفح كان حلاً محتملاً لمطور واحد على الأقل، وأن Replit استأنفت تحديثات آيفون في مايو بعد توقف أربعة أشهر.",
  "آبل كانت قد أضافت كوديكس إلى إكس كود في فبراير، فالمسار الرسمي للبناء على ماك قائم، وهذه المعاينة تعمل قبله لا بدلاً منه."]},
 {"h": "ما لم نتحقق منه", "p": [
  "لم نجرّب المعاينة على آيفون ولا على آيباد. ما ورد أعلاه من المستند الرسمي ومن تقرير 9to5Mac.",
  "المستند يقول إن المعاينة تدعم جزءاً من واجهات SwiftUI — هذه العبارة من التقرير لا من المستند — فلا نعرف أي أجزاء SwiftUI تعمل فعلاً وأيها لا.",
  "لا نعرف إن كانت الميزة متاحة في مصر أو في كل أسواق الاشتراك؛ المستند يتحدث عن فئات الاشتراك والمساحات المُدارة لا عن الدول.",
  "لا نعرف مقدار استهلاك المعاينات من حدود كوديكس كلاود داخل الاشتراك."]}]
cx["facts"] = [
 {"k": "ما أُضيف", "v": "قسم «تجربة تطبيق آيفون أو آيباد» في مستند كوديكس كلاود"},
 {"k": "المتاح لهم", "v": "Plus وPro وBusiness مع وصول لكوديكس كلاود"},
 {"k": "أين تعمل", "v": "في المتصفح، بلا إعداد إكس كود"},
 {"k": "المدعوم", "v": "آيفون وآيباد فقط، لا أندرويد ولا Apple Watch"},
 {"k": "ما زال مطلوباً", "v": "ماك بإكس كود للبناء والتوقيع والتثبيت"},
 {"k": "الإعلان", "v": "OpenAI Developers على إكس، 28 ديسمبر 2026"}]
cx["primary"] = [{"label": "مستند أوبن إيه آي الرسمي — Using Codex Cloud، قسم معاينة تطبيق آيفون أو آيباد",
                  "url": DOC, "checked": D}]
cx["links"] = [
 {"label": "مستند أوبن إيه آي — Using Codex Cloud", "url": DOC, "checked_at": D},
 {"label": "تقرير 9to5Mac — 28 ديسمبر 2026", "url": "https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/", "checked_at": D}]
cx["sources"] = [
 {"name": "OpenAI Help Center — Using Codex Cloud (قسم Preview an iPhone or iPad app)، محدَّث 28 ديسمبر 2026", "url": DOC},
 {"name": "9to5Mac — Codex Cloud lets you preview iPhone apps without a Mac (Zac Hall، 28 ديسمبر 2026)",
  "url": "https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/"}]
cx["news"] = [{"outlet": "9to5Mac",
               "headline": "Codex Cloud lets you preview iPhone apps without a Mac",
               "date": "2026-12-28",
               "url": "https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/",
               "summary": ("التقرير شرح العرض الترويجي (لعبة Powderline وزر Flip) وذكر أن المعاينة تعمل في المتصفح "
                           "وتدعم جزءاً من SwiftUI، وأن فتح الرابط لا يثبّت التطبيق، وأن البناء والتوقيع والتثبيت يحتاج ماك بإكس كود.")}]
cx["value"] = [
 {"k": "الفكرة في سطر", "v": "تطبيق آيفون يُجرَّب في المتصفح من الآيفون بلا إكس كود"},
 {"k": "لمن", "v": "مشتركو Plus وPro وBusiness الذين يريدون تجربة فكرة قبل فتح إكس كود"},
 {"k": "ما يميزه", "v": "معاينة بجانب المحادثة وتعديل فوري لكل تغيير"},
 {"k": "ما ينقص", "v": "التثبيت على الجهاز ما زال يحتاج ماك، ولا دعم لأندرويد"}]
cx["notes"] = ("المرجع هو مستند دعم أوبن إيه آي الرسمي (Using Codex Cloud) الذي فُتح في 29 ديسمبر 2026 وفيه قسم معاينة تطبيق آيفون أو آيباد، "
               "وهو محدَّث بحسب الصفحة قبل ساعات من الرصد. تقرير 9to5Mac (28 ديسمبر 2026، 10:52 صباحاً بتوقيت المحيط الهادي) أضاف تفاصيل العرض "
               "وخلفية اعتراض آبل على معاينات الموبايل في أدوات أخرى، ولم نقرأ منشور إكس مباشرة. لم نجرّب الميزة، وعبارة «جزء من SwiftUI» من التقرير لا من المستند.")

json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("items:", len(items))
for sl in ["med-danflu2-high-dose-influenza-2026-12-28", "egypt-dollar-treasury-bills-2026-12-28",
           "app-codex-cloud-ios-preview-2026-12-28", "games-borrowed-glow-2026-12-28",
           "ai-antigravity-apps-2026-12-28"]:
    it = by[sl]
    print(sl, "| seo_title", len(it["seo_title"]), "| seo_desc", len(it["seo_desc"]),
          "| news", len(it.get("news") or []), "| news_note", bool(it.get("news_note")),
          "| primary", it["primary"][0]["url"][:60])
