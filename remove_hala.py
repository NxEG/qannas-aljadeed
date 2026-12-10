# -*- coding: utf-8 -*-
"""Remove the 9 Dec Hala item from items.json into removed-items.json.
Only run after the parent approves the removal."""
import json
P='data/items.json'; R='data/removed-items.json'
d=json.load(open(P,encoding='utf-8')); items=d['items'] if isinstance(d,dict) else d
keep=[x for x in items if x['slug']!='music-hala-rani-fihaa-2026-12-06']
gone=[x for x in items if x['slug']=='music-hala-rani-fihaa-2026-12-06']
assert len(gone)==1
it=gone[0]
it['internal_note']=("أُزيلت من الموقع في 10 ديسمبر 2026 بعد أن شالت آبل صفحة الإصدار: "
 "https://music.apple.com/eg/album/hala-rani-fihaa-single/6844212136 صارت 404 (كانت 200 وقت النشر في 9 ديسمبر)، "
 "وواجهة بحث آبل بالمعرّف 6844212136 ترجع صفر نتائج، وصفحة المتجر الأمريكي 404 كذلك. "
 "لا يوجد مصدر رسمي بديل للإصدار نفسه: ديزر يعرض Hala Rani Fiha لعبود جامبيتا وحده بتاريخ 2024-12-28 ومدة 4:50، "
 "وهو إصدار مختلف عن إصدار 6 ديسمبر 2026 (مقطع واحد 2:59). "
 "البوابة لا تقبل رابطاً أساسياً لا يفتح، فلم يكن للمادة مرجع متحقق يبقى في الموقع.")
d = keep if isinstance(d,list) else {**d,'items':keep}
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
ri=json.load(open(R,encoding='utf-8'))
ri=[x for x in ri if x.get('slug')!='music-hala-rani-fihaa-2026-12-06']+[it]
json.dump(ri,open(R,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('items now',len(keep),'removed list',len(ri))
