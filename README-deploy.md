# النشر — قناص الجديد

الريبو: https://github.com/ahmedashour3020/qannas-aljadeed
الموقع: https://ahmedashour3020.github.io/qannas-aljadeed/

## الفرعان
- `main` — الكود والمصدر: `data/` (قاعدة البيانات)، `build.py`، `validate.py`، `gen_thumbs.py`، `PLAN.md`، `assets/`. لا يحتوي أي صفحة منشورة.
- `gh-pages` — ناتج البناء فقط، من محتوى `site/`. هذا ما يخدمه GitHub Pages.

`site/` مستثنى في `.gitignore` على `main`، فلا يمكن أن يتسرب الناتج إلى فرع المصدر بالخطأ.

## خطوة النشر
```bash
./deploy.sh
```
السكربت: يبني، يشغّل بوابة الجودة (وإن فشلت يتوقف قبل أي push)، ثم ينشئ commit على `gh-pages` من محتوى `site/` ويدفعه.

## إعداد GitHub Pages (مرة واحدة)
Settings → Pages → Source: Deploy from a branch → Branch: `gh-pages`، المجلد `/ (root)`.

## قاعدة
لا يُنشر شيء إلا بعد نجاح `validate.py`. البوابة تتحقق من الصفحات المولّدة نفسها: العناوين والأوصاف وكانونيكال وog:url وJSON-LD وخريطة الموقع والروابط المكسورة وnoindex للأقسام الفارغة.
