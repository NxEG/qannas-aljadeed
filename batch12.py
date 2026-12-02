# -*- coding: utf-8 -*-
"""Edition 1, batch 12: HUAWEI store opening in Tanta with opening prices."""
import json

P = "/home/sandbox/qannas-aljadeed/data/items.json"
items = json.load(open(P, encoding="utf-8"))
have = {i["slug"] for i in items}
D = "2026-12-02"
CR = "لقطة شاشة: قناص الجديد"
HW = "https://en.arqam.news/601247/"

it = {
    "id": "shop-huawei-tanta", "slug": "shop-huawei-tanta", "kind": "متجر",
    "title": "هواوي تفتح متجراً في مول طنطا بأسعار افتتاح مخفّضة",
    "seo_title": "هواوي تفتح متجرها في مول طنطا بأسعار افتتاح | قناص الجديد",
    "seo_desc": "متجر هواوي الجديد في مول طنطا افتُتح 30 نوفمبر 2026 بعروض افتتاح على الأجهزة اللوحية والساعات والسماعات، منها MatePad 12 X بـ33,479 جنيهاً بدل 35,999.",
    "excerpt": "متجر جديد لهواوي في مول طنطا، وأسعار افتتاح على عدد من الأجهزة: تابلت وساعات وسماعات وهواتف، بفروق تتراوح بين 100 و2,500 جنيه في الأصناف المعلنة.",
    "category": "shops", "subcategory": "فروع جديدة", "date": D, "event_date": "2026-11-30",
    "body": [
        {"h": "الافتتاح", "p": [
            "أعلنت هواوي افتتاح متجرها الجديد HUAWEI Experience Store في مول طنطا يوم 30 نوفمبر 2026، ضمن توسيع حضورها في السوق المصري، وبمناسبة الافتتاح قدّمت عروضاً وأسعاراً خاصة على مجموعة من أجهزتها الذكية: أجهزة لوحية وهواتف وساعات وسماعات."]},
        {"h": "الأجهزة اللوحية", "p": [
            "HUAWEI MatePad 12 X بالشاشة العادية بـ33,479 جنيهاً بدل 35,999، ونسخة PaperMatte بـ40,919 جنيهاً بدل 43,999."]},
        {"h": "الهواتف والساعات", "p": [
            "هاتف HUAWEI nova Y74 بـ13,019 جنيهاً بدل 13,999، وnova 15 Max بـ22,319 جنيهاً بدل 23,999. ومن الساعات: WATCH Fit 5 بـ9,299 جنيهاً بدل 9,999، وWATCH Fit 5 Pro بـ13,949 جنيهاً بدل 14,999."]},
        {"h": "السماعات", "p": [
            "FreeBuds 7i بـ4,277 جنيهاً بدل 4,599، وFreeBuds SE 2 بـ1,487 جنيهاً بدل 1,599، وFreeBuds Pro 5 بـ7,904 جنيهات."]},
        {"h": "كيف تقرأ العرض", "p": [
            "الأسعار المخفّضة مرتبطة بمناسبة الافتتاح وليست سعراً دائماً، والفروق تختلف من صنف لآخر: أكبر فرق معلن في الأجهزة اللوحية 2,520 جنيهاً على MatePad 12 X، وأقل فرق 112 جنيهاً على FreeBuds SE 2. من يريد الشراء يتحقق من السعر في المتجر نفسه قبل الدفع."]},
    ],
    "facts": [
        {"k": "الافتتاح", "v": "30 نوفمبر 2026"},
        {"k": "المكان", "v": "مول طنطا"},
        {"k": "MatePad 12 X", "v": "33,479 بدل 35,999 جنيهاً"},
        {"k": "nova Y74", "v": "13,019 بدل 13,999 جنيهاً"},
        {"k": "WATCH Fit 5", "v": "9,299 بدل 9,999 جنيهاً"},
        {"k": "FreeBuds 7i", "v": "4,277 بدل 4,599 جنيهاً"}],
    "links": [{"label": "الخبر — Arqam", "url": HW, "checked": D}],
    "sources": [{"name": "Arqam — افتتاح متجر هواوي في مول طنطا، 27 نوفمبر 2026", "url": HW}],
    "tags": ["متاجر", "هواوي", "طنطا", "أسعار"],
    "verified": True, "notes": "الأسعار كما وردت في الخبر بالجنيه المصري؛ سعر FreeBuds Pro 5 مذكور بدون السعر السابق له في النص المتاح، فلم نكتب السعر القديم. لم نتحقق من الأسعار في المتجر.",
    "cover": ["متجر"], "published": D, "status": "موثق",
    "image": {"kind": "source", "src_url": HW, "referer": HW, "source_page": HW,
              "source_name": "Arqam", "credit": "صورة: Arqam",
              "license": "صورة المصدر، مستخدمة مع الإسناد",
              "alt": "صفحة خبر افتتاح متجر هواوي الجديد في مول طنطا بعروض الافتتاح",
              "crop": "cover", "file": "assets/img/shop-huawei-tanta.jpg"},
    "evidence": {"checked_at": D, "shots": [],
                 "pending_shots": [{"source_url": HW, "credit": CR,
                                    "caption": "صفحة خبر افتتاح متجر هواوي في مول طنطا وأسعار الافتتاح",
                                    "status": "pending", "requested_by": "content",
                                    "requested_at": D}]},
}

if it["slug"] not in have:
    items.append(it)
json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("total", len(items))
