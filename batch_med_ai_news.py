#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rework batch: medicine (4) + ai-tools (3) + news-trends (3)."""
import json

P = "data/items.json"
D = "2026-12-02"
items = json.load(open(P, encoding="utf-8"))

UPD = {
 # ------------------------------------------------------------- medicine
 "medicine-frehemgo": {
   "primary": [
     {"label": "صفحة المستحضر — وكالة الأدوية الأوروبية (EMA)", "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/frehemgo", "checked": D},
     {"label": "قرار التسجيل — هيئة الغذاء والدواء السعودية", "url": "https://www.sfda.gov.sa/ar/news/19488", "checked": D},
   ],
   "value": [
     {"k": "الاسم العلمي", "v": "دينيسيميج (denecimig)"},
     {"k": "التسجيل السعودي", "v": "14 سبتمبر 2026 — أول جهة تنظيمية في العالم تعتمد المستحضر"},
     {"k": "الاعتماد الأوروبي", "v": "موافقة أوروبية لعلاج الهيموفيليا (أ) بجرعات شهرية أو كل أسبوعين أو أسبوعية"},
     {"k": "طريقة الاستخدام", "v": "حقنة تحت الجلد، لا وريدية"},
     {"k": "لماذا يهم", "v": "أول مسار تسجيل عالمي للمستحضر ظهر في السعودية قبل أوروبا"},
   ],
   "notes": "اسم المستحضر العلمي من بيان الهيئة السعودية، وصفحة EMA هي صفحة المستحضر الرسمية.",
 },
 "muscle-glucose-pathway-discovery": {
   "primary": [
     {"label": "الدراسة نفسها — Communications Biology", "url": "https://www.nature.com/articles/s42003-026-10848-y", "checked": D},
     {"label": "بيان الجامعة — University of Cincinnati", "url": "https://www.uc.edu/news/articles/2026/11/uc-insulin-independent-glucose-uptake-muscle.html", "checked": D},
   ],
   "value": [
     {"k": "المسار", "v": "mSGLT — نقل الجلوكوز إلى العضلة مرتبطاً بالصوديوم، دون إنسولين"},
     {"k": "أين نُشر", "v": "Communications Biology — دراسة على عضلات الفئران"},
     {"k": "الفارق", "v": "المعروف أن العضلة تحتاج إنسوليناً لسحب السكر؛ المسار الجديد يعمل بدونه"},
     {"k": "الحد", "v": "النتيجة على الفئران، وليست علاجاً جاهزاً للبشر"},
     {"k": "لماذا يهم", "v": "يفتح هدفاً دوائياً محتملاً في السكري من النوع الثاني"},
   ],
   "notes": "الورقة العلمية هي المرجع، وبيان الجامعة يشرحها لغير المتخصصين.",
 },
 "medicine-skin-ai": {
   "primary": [
     {"label": "المراجعة المنهجية — JAMA Dermatology", "url": "https://jamanetwork.com/journals/jamadermatology/fullarticle/2846489", "checked": D},
     {"label": "بيان جامعة نورث وسترن عن الدراسة", "url": "https://news.northwestern.edu/stories/2026/11/ai-apps-that-analyze-photos-for-skin-cancer-fall-short-on-accuracy", "checked": D},
   ],
   "value": [
     {"k": "نوع الدراسة", "v": "مراجعة منهجية وتحليل تجميعي لأدلة مستقبلية"},
     {"k": "الخلاصة", "v": "تطبيقات فحص سرطان الجلد لا ترصد الميلانوما بثقة كافية"},
     {"k": "أين نُشرت", "v": "JAMA Dermatology"},
     {"k": "الحد", "v": "الأدلة المستقبلية قليلة، والنتائج لا تُعمم على كل تطبيق"},
     {"k": "لماذا يهم", "v": "التطبيق ليس بديلاً عن طبيب الجلدية، والتأخير في التشخيص هو الخطر"},
   ],
   "notes": "المراجعة في JAMA Dermatology هي المصدر الأول؛ وبيان نورث وسترن يشرح التجربة العملية.",
 },
 "medicine-teen-depression": {
   "primary": [
     {"label": "الدراسة نفسها — Nature Genetics", "url": "https://www.nature.com/articles/s41588-026-02849-8", "checked": D},
     {"label": "بيان معهد QIMR بيرغهوفر", "url": "https://www.qimrb.edu.au/whats-on/news/new-genetic-clues-into-teenage-depression", "checked": D},
   ],
   "value": [
     {"k": "حجم العينة", "v": "أكثر من 550 ألف شخص، بينهم نحو 100 ألف مراهق مصاب بالاكتئاب"},
     {"k": "أين نُشرت", "v": "Nature Genetics — دراسة ارتباط على مستوى الجينوم متعددة الأصول"},
     {"k": "النتيجة", "v": "عشرات العوامل الوراثية المرتبطة باكتئاب المراهقين"},
     {"k": "الحد", "v": "الجينات تشرح جزءاً من الخطر، والبيئة تبقى عاملاً كبيراً"},
     {"k": "لماذا يهم", "v": "اكتئاب المراهقين له أساس وراثي مختلف عن اكتئاب الكبار، وهذا يوجه العلاج المبكر"},
   ],
   "notes": "الورقة في Nature Genetics هي المرجع؛ البيان الصحفي للمعهد يلخص الأرقام.",
 },
 # ------------------------------------------------------------- ai tools
 "cursor-becomes-grok-build": {
   "primary": [
     {"label": "الإعلان الرسمي — Cursor is now Grok Build", "url": "https://grok.com/news/cursor-is-now-grok-build", "checked": D},
     {"label": "إعلان المنتدى الرسمي لكرسر", "url": "https://forum.cursor.com/t/cursor-is-now-grok-build/179623", "checked": D},
   ],
   "value": [
     {"k": "ما تغيّر", "v": "كرسر أصبح «Grok Build» — الاسم والعلامة، لا مجرد تحديث واجهة"},
     {"k": "المصدر الرسمي", "v": "الإعلان على grok.com وإعلان مطوري كرسر على منتداهم"},
     {"k": "أثره على المستخدم", "v": "الاشتراك والمحرر نفسهما؛ التغيير في الهوية والمنظومة المحيطة"},
     {"k": "ما نتحقق منه", "v": "الأسعار والخطط لم نراجعها في هذا الإصدار"},
   ],
   "notes": "الإعلانان رسميان؛ لم نعتمد على أي مقال تقني في نسبة التغيير.",
 },
 "amazon-ergo": {
   "primary": [
     {"label": "إعلان أمازون — Introducing Amazon Ergo", "url": "https://www.aboutamazon.com/amazon-ergo", "checked": D},
   ],
   "value": [
     {"k": "النموذج", "v": "Ergo — نموذج مفتوح الأوزان من أمازون"},
     {"k": "ما يفعله", "v": "يبني تطبيقات كاملة من طلب واحد"},
     {"k": "تاريخ الإعلان", "v": "1 ديسمبر 2026"},
     {"k": "الأوزان", "v": "مفتوحة — يمكن تنزيلها وتشغيلها خارج منصة أمازون"},
   ],
   "notes": "صفحة أمازون الرسمية هي المصدر الوحيد المستخدم هنا.",
 },
 "aws-greenlight": {
   "primary": [
     {"label": "إعلان AWS — Greenlight (Preview)", "url": "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/", "checked": D},
   ],
   "value": [
     {"k": "ما هو", "v": "قواعد مكتوبة بالاستدلال الآلي تُبقي الوكيل داخل الحدود"},
     {"k": "الحالة", "v": "معاينة (Preview) لا إتاحة عامة"},
     {"k": "تاريخ الإعلان", "v": "1 ديسمبر 2026"},
     {"k": "لماذا يهم", "v": "ضبط سلوك الوكيل بقواعد قابلة للقراءة أفضل من الاعتماد على التوجيه النصي وحده"},
   ],
   "notes": "صفحة AWS الرسمية هي المصدر الوحيد.",
 },
 # ----------------------------------------------------------- news trends
 "trend-claude-apple-watch": {
   "primary": [
     {"label": "صفحة الدعم الرسمية — Claude for Apple Watch", "url": "https://support.claude.com/en/articles/18637277-use-claude-for-apple-watch", "checked": D},
   ],
   "value": [
     {"k": "ما وصل", "v": "تطبيق Claude لساعة Apple Watch، بصوت"},
     {"k": "الخطط", "v": "متاح للخطة المجانية أيضاً، لا للمدفوعة وحدها"},
     {"k": "التاريخ", "v": "1 ديسمبر 2026"},
     {"k": "لماذا يهم", "v": "المساعد يخرج من الهاتف إلى المعصم، والاستخدام يصبح أسرع من فتح تطبيق"},
   ],
   "notes": "صفحة مركز الدعم الرسمية تشرح التطبيق واستخدامه؛ لم نعتمد على تغطية صحفية.",
 },
 "trend-google-cell-model": {
   "primary": [
     {"label": "إعلان Google DeepMind — CellGemma", "url": "https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/", "checked": D},
   ],
   "value": [
     {"k": "النموذج", "v": "CellGemma — نموذج مفتوح من Google DeepMind"},
     {"k": "ما يتنبأ به", "v": "استجابة الخلايا البشرية للأدوية"},
     {"k": "الاستخدام المعلن", "v": "تسريع أبحاث السرطان"},
     {"k": "الحالة", "v": "مفتوح — أعلنته غوغل في 1 ديسمبر 2026"},
   ],
   "notes": "مدونة غوغل الرسمية هي المصدر.",
 },
 "openai-agent-builder-deprecated": {
   "primary": [
     {"label": "دليل الترحيل الرسمي — Migrate from Agent Builder", "url": "https://developers.openai.com/api/docs/guides/agent-builder/migrate-from-agent-builder", "checked": D},
     {"label": "صفحة Agent Builder في وثائق المطورين", "url": "https://developers.openai.com/api/docs/guides/agent-builder", "checked": D},
   ],
   "value": [
     {"k": "ما تغيّر", "v": "OpenAI توقف Agent Builder وتوجّه المطورين إلى Agents SDK"},
     {"k": "المصدر الرسمي", "v": "دليل ترحيل منشور في وثائق OpenAI نفسها"},
     {"k": "أثره على المستخدم", "v": "من بنى وكيلاً على Agent Builder يحتاج نقله إلى SDK"},
     {"k": "ما لا نعرفه", "v": "موعد إيقاف الخدمة النهائي لم نتحقق منه في هذه النسخة"},
   ],
   "notes": "الاعتماد على وثائق OpenAI الرسمية فقط.",
 },
}

for it in items:
    u = UPD.get(it["slug"])
    if not u:
        continue
    it["primary"] = u["primary"]
    it["value"] = u["value"]
    it["notes"] = u["notes"]

json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("reworked", len(UPD))
