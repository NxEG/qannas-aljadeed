import json
p='data/items.json'
d=json.load(open(p))
items=d if isinstance(d,list) else d['items']
def get(i): return [x for x in items if x['id']==i][0]

it=get('ai-nemotron-open-data-2026-12-10')
it['primary']=[
 {"label":"مجموعة بيانات التدريب الأولي — NVIDIA على Hugging Face",
  "url":"https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets",
  "checked":"2026-12-11"},
 {"label":"مجموعة بيانات التدريب اللاحق — NVIDIA على Hugging Face",
  "url":"https://huggingface.co/collections/nvidia/nemotron-post-training-datasets",
  "checked":"2026-12-11"},
]
it['links']=[
 {"label":"المقال — Hugging Face، 10 ديسمبر 2026",
  "url":"https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models",
  "checked_at":"2026-12-11"},
 {"label":"مجموعة بيانات التدريب الأولي — Hugging Face",
  "url":"https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets",
  "checked_at":"2026-12-11"},
 {"label":"مجموعة بيانات التدريب اللاحق — Hugging Face",
  "url":"https://huggingface.co/collections/nvidia/nemotron-post-training-datasets",
  "checked_at":"2026-12-11"},
]
it['sources']=[
 {"name":"Hugging Face Blog — The Open Data Behind Nemotron Models (10 ديسمبر 2026)",
  "url":"https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models"},
 {"name":"Hugging Face — Nemotron-Pre-Training-Datasets (مجموعة NVIDIA)",
  "url":"https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets"},
]
it['value']=[
 {"k":"الفرق العملي","v":"الوزن يتيح تشغيل النموذج، والبيانات تتيح إعادة إنتاج نتائجه وفحص مصادر سلوكه"},
 {"k":"ما لا يُنشر","v":"الصور الكاملة؛ تُستبدل بتعليقات ومؤشرات إلى الأصل"},
 {"k":"حدّ النشر","v":"ما أُتاح جزء من المستخدم فعلاً، وليس كل ما دُرّب عليه، بحسب إنفيديا"},
 {"k":"أين تجدها","v":"مجموعتان على Hugging Face لإحداهما مرحلة التأسيس وللأخرى مرحلة ما بعد التدريب"},
]
it['seo_desc']="إنفيديا نشرت في 10 ديسمبر 2026 شرحاً لبيانات تدريب Nemotron: 72 مجموعة عامة على Hugging Face، ونحو 25 تريليون رمز، ودرجة انفتاح 83 من 100."

get('ai-synthid-detector-c2pa-2026-12-10')['seo_desc']="جوجل أعلنت في 10 ديسمبر 2026 أن SynthID Detector يفحص C2PA مع العلامات المائية من جوجل وشركائها OpenAI وNVIDIA وKakao وApple وHeyGen، وأتاحت Verify AI API."
get('med-cryoanalysisbench-astra-2026-12-10')['seo_desc']="أوبن إيه آي نشرت في 10 ديسمبر 2026 اختبار CryoAnalysisBench مع Ligo Biosciences: GPT-6.2 Astra أعاد بناء خرائط كثافة ونماذج ذرية من مجهر إلكتروني بمستوى قريب من الخبراء."

for iid in ('ai-synthid-detector-c2pa-2026-12-10','med-cryoanalysisbench-astra-2026-12-10','ai-nemotron-open-data-2026-12-10'):
    print(iid, len(get(iid)['seo_desc']))
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
print('items', len(items))
