# -*- coding: utf-8 -*-
"""Edition 1, batch 11: one shop opening (27 November)."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
have = {i["slug"] for i in items}
D = "2026-12-02"
CR = "لقطة شاشة: قناص الجديد"
SH = "https://sharmax.com/eg_en/blog/sharmax-debuts-in-egypt-with-big-showroom-opening-in-cairo/"

it = {
    "id": "shop-sharmax", "slug": "shop-sharmax", "kind": "متجر",
    "title": "Sharmax تفتح أول معرض لها في القاهرة الجديدة",
    "seo_title": "Sharmax تفتح معرضها الأول في القاهرة الجديدة | قناص الجديد",
    "seo_desc": "علامة الدراجات Sharmax افتتحت معرضها الأول في القاهرة الجديدة في 27 نوفمبر 2026 بحضور نحو 700 ضيف، وجعلته مقرها الرئيسي في شمال أفريقيا.",
    "excerpt": "معرض جديد للدراجات في القاهرة الجديدة، افتتح بحضور نحو 700 ضيف، وبعرض حَرَكي مباشر للدرّاج المصري رامي SLD، وتقول العلامة إن المكان سيكون مقرها الرئيسي في شمال أفريقيا.",
    "category": "shops", "subcategory": "فروع جديدة", "date": D, "event_date": "2026-11-27",
    "body": [
        {"h": "ما افتُتح ومتى", "p": [
            "افتتحت Sharmax Motors معرضها الجديد في القاهرة الجديدة مساء 27 نوفمبر 2026، وقالت إن الافتتاح يمثل بداية حضورها المحلي في مصر، وإن الموقع الجديد سيكون مقرها الرئيسي في شمال أفريقيا."]},
        {"h": "ليلة الافتتاح", "p": [
            "استقبل الافتتاح نحو 700 ضيف، وبدأ بقص الشريط وتقطيع كعكة بتصميم خاص بألوان العلامة الأسود والأخضر، ثم انتقل إلى فقرات تفاعلية: مسابقات وألعاب وتحديات أركيد وركن Rider Match."]},
        {"h": "العرض الحركي", "p": [
            "من أبرز فقرات الليلة عرض حَرَكي مباشر قدّمه الدرّاج المصري رامي SLD، المعروف في مشهد الاستعراض المحلي، على دراجة رياضية من Sharmax."]},
        {"h": "لماذا يهم", "p": [
            "وجود معرض دائم يعني إمكانية رؤية الدراجات ومعاينتها بدل الاعتماد على الصور، وهو ما يهم من يشتري دراجة أول مرة في مصر. العلامة تقول إن لديها خطط توسع إضافية في السوق."]},
    ],
    "facts": [
        {"k": "الافتتاح", "v": "27 نوفمبر 2026"},
        {"k": "المكان", "v": "القاهرة الجديدة"},
        {"k": "الحضور", "v": "نحو 700 ضيف"},
        {"k": "المقر", "v": "قاعدة العلامة في شمال أفريقيا"},
        {"k": "من الفقرات", "v": "عرض حَرَكي للدرّاج رامي SLD"}],
    "links": [{"label": "الخبر — مدونة Sharmax", "url": SH, "checked": D}],
    "sources": [{"name": "Sharmax — افتتاح المعرض في القاهرة الجديدة، 30 نوفمبر 2026", "url": SH}],
    "tags": ["متاجر", "دراجات", "القاهرة الجديدة", "افتتاح"],
    "verified": True, "notes": "المصدر هو مدونة العلامة نفسها، والأسعار والطرازات المتاحة غير مذكورة فيه.",
    "cover": ["متجر"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": "https://cdn.sharmax.com/eg/images/ckeditor/a3a4102c-339f-4808-8698-10a10cb0ca91.orig.png",
              "referer": SH, "source_page": SH, "source_name": "Sharmax",
              "credit": "صورة: Sharmax", "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "صورة من افتتاح معرض Sharmax للدراجات في القاهرة الجديدة",
              "crop": "cover", "file": "assets/img/shop-sharmax.jpg"},
    "evidence": {"checked_at": D, "shots": [],
                 "pending_shots": [{"source_url": SH, "credit": CR,
                                    "caption": "صفحة خبر افتتاح معرض Sharmax بالقاهرة الجديدة",
                                    "status": "pending", "requested_by": "content",
                                    "requested_at": D}]},
}

if it["slug"] not in have:
    items.append(it)
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("total", len(items))
