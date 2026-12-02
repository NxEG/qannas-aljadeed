# -*- coding: utf-8 -*-
"""Rework batch: products (3) and cars (3). Maker, dealer and official pages."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
D = "2026-12-02"

UPD = {
 "product-yasmine-yango": {
   "primary": [
     {"label": "ياسمينة — الصفحة الرسمية (مصر)", "url": "https://yasmina.yango.com/?geo=eg", "checked": D},
     {"label": "دعم ياسمينة والأجهزة الذكية", "url": "https://play.yango.com/support/ar/yasmina/", "checked": D},
   ],
   "value": [
     {"k": "السعر الرسمي", "v": "ياسمينة ليت 3,999 جنيهاً بدل 4,499 — ياسمينة ميني 4,499 جنيهاً بدل 4,999"},
     {"k": "التوفر", "v": "معروضة للشراء الآن على صفحة ياسمينة المصرية"},
     {"k": "الفرق بين الإصدارين", "v": "ليت: مكبر 6 واط وميكروفونان وشاشة بعيون متحركة — ميني: 12 واط وأربعة ميكروفونات"},
     {"k": "اللغة", "v": "عربية مع فهم اللهجة المصرية"},
     {"k": "من قدراته", "v": "تذكيرات، وصفات، قصص أطفال، مواقيت صلاة، وتكامل مع يانغو بلس"},
   ],
   "notes": "الأسعار من الصفحة الرسمية للشركة بمتجر مصر في 2 ديسمبر 2026؛ الخبر الصحفي لم يذكر سعراً.",
 },
 "product-huawei-freebuds-neo": {
   "primary": [
     {"label": "صفحة المنتج على هواوي مصر", "url": "https://consumer.huawei.com/eg/headphones/freebuds-neo/", "checked": D},
     {"label": "المواصفات الكاملة", "url": "https://consumer.huawei.com/eg-en/headphones/freebuds-neo/specs/", "checked": D},
     {"label": "صفحة العرض والشراء", "url": "https://consumer.huawei.com/eg-en/offer/audio/freebuds-neo/", "checked": D},
   ],
   "value": [
     {"k": "السعر", "v": "يبدأ من 5,699 جنيهاً — الرقم من الخبر، وصفحة هواوي لم تعرض سعراً لنا"},
     {"k": "الألوان", "v": "4 ألوان: Stellar Silver وNebula Pink وIce White وStarry Black"},
     {"k": "التقسيط", "v": "حتى 18 شهراً من متاجر هواوي والمنافذ المعتمدة"},
     {"k": "التوفر", "v": "معروضة على متجر هواوي المصري بصفحة شراء"},
     {"k": "غير مذكور", "v": "عمر البطارية وزمن الشحن غير مذكورين في الخبر ولا في الصفحة التي قرأناها"},
   ],
   "notes": "السعر من الخبر المنشور في 30 نوفمبر؛ صفحات هواوي الرسمية فُتحت في 2 ديسمبر 2026.",
 },
 "lg-vivace-evo-washers-egypt": {
   "primary": [
     {"label": "غسالات إل جي في مصر — الصفحة الرسمية", "url": "https://www.lg.com/eg_ar/washer-dryers/", "checked": D},
   ],
   "value": [
     {"k": "السلسلة", "v": "VIVACE EVO بثلاثة موديلات، بحسب الخبر"},
     {"k": "التقنيات", "v": "AI DD وTurboWash 360"},
     {"k": "السعر", "v": "لم نجد صفحة منتج رسمية بسعر للسلسلة على موقع إل جي المصري؛ الأسعار في الخبر غير مذكورة"},
     {"k": "التوفر", "v": "السلسلة معروضة في السوق المصري بحسب إعلان إل جي، وصفحة الغسالات الرسمية هي مدخل الشراء"},
   ],
   "notes": "لم نجد صفحة منتج مفردة لسلسلة VIVACE EVO على موقع إل جي؛ الرابط الرسمي هو صفحة الغسالات، ونقول ذلك بدل ربط موديل لا نعرفه.",
 },
 "car-mg-zs-2026": {
   "primary": [
     {"label": "MG ZS الجديدة — الصفحة الرسمية", "url": "https://www.mgmotor.com.eg/model/all-new-zs/?lang=ar", "checked": D},
     {"label": "دليل الشراء وأسعار إم جي في مصر", "url": "https://www.mgmotor.com.eg/buying-guide/", "checked": D},
   ],
   "value": [
     {"k": "الفئات والأسعار", "v": "COM بـ1,050,000 جنيه — LUX بـ1,165,000 جنيه (ثلاث فئات تجهيز)"},
     {"k": "الوكيل", "v": "منصور إم جي أوتوموتيف"},
     {"k": "الأبعاد", "v": "4,430 × 1,818 × 1,635 مم (من صفحة الطراز الرسمية)"},
     {"k": "التوفر", "v": "معروضة للبيع في مصر منذ إعلان 25 نوفمبر 2026"},
     {"k": "الأسعار على الموقع", "v": "صفحة الطراز الرسمية لا تعرض الأسعار لنا؛ الأرقام من الخبر المنشور"},
   ],
   "notes": "الأبعاد من صفحة الطراز؛ الأسعار من الخبر ولا نراها على الموقع الرسمي.",
 },
 "car-toyota-egypt-5": {
   "primary": [
     {"label": "موقع تويوتا إيجيبت", "url": "https://toyota.com.eg/en", "checked": D},
     {"label": "هايلكس — صفحة الطراز", "url": "https://toyota.com.eg/en/models/toyota-hilux", "checked": D},
     {"label": "فورتشنر 2026 — صفحة الطراز", "url": "https://toyota.com.eg/en/buy-online-single-car/toyota-fortuner", "checked": D},
   ],
   "value": [
     {"k": "ما طرحته تويوتا", "v": "خمسة طرازات SUV و4x4، أبرزها هايلكس ولاند كروزر FJ الجديدان كلياً"},
     {"k": "الحدث", "v": "معرض في كايرو فستيفال سيتي تحت شعار «خمس أيقونات.. روح مغامرة واحدة»"},
     {"k": "المناسبة", "v": "75 عاماً على لاند كروزر"},
     {"k": "الأسعار", "v": "لم تُعلن في الخبر ولا على صفحات الطرازات التي فتحناها"},
     {"k": "التوفر", "v": "الطرازات معروضة عبر موقع تويوتا إيجيبت ووكلائها"},
   ],
   "notes": "صفحات الطرازات الرسمية موجودة، لكن الأسعار غير معروضة فيها؛ لا نضع رقماً لم نقرأه.",
 },
 "mercedes-glb-egypt-launch": {
   "primary": [
     {"label": "GLB الجديدة كلياً — مرسيدس-بنز مصر", "url": "https://www.mercedes-benz.com.eg/en/passengercars/models/suv/new/glb.html", "checked": D},
     {"label": "GLB الكهربائية — الأسعار والمواصفات", "url": "https://www.mercedes-benz.com.eg/ar/passengercars/models/suv/glb-electric/overview.html", "checked": D},
   ],
   "value": [
     {"k": "الفئات", "v": "GLB 200 بنزين + 48 فولت، 163 حصاناً، 0-100 في 9.3 ثانية — GLB 250+ كهربائية، 272 حصاناً، 7.4 ثانية"},
     {"k": "البطارية والمدى", "v": "85 كيلووات ساعة، ومدى يصل إلى 631 كم (WLTP)"},
     {"k": "الشحن", "v": "حتى 320 كيلووات بنظام 800 فولت"},
     {"k": "المقاعد", "v": "7 مقاعد"},
     {"k": "السعر والتوفر", "v": "صفحة الأسعار الرسمية موجودة للنسخة الكهربائية؛ لم نقرأ فيها رقماً نضعه هنا"},
   ],
   "notes": "المواصفات من إعلان مرسيدس-بنز إيجيبت؛ صفحة الأسعار الرسمية مفتوحة لكن بدون رقم مقروء لنا.",
 },
}

for it in items:
    u = UPD.get(it["slug"])
    if u:
        it["primary"] = u["primary"]
        it["value"] = u["value"]
        it["notes"] = u["notes"]
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("reworked", len(UPD))
