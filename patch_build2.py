# -*- coding: utf-8 -*-
"""Tech review round: ship only generated output, H1s, shareable filters, og:type, 404, meta floors."""
s = open("build.py", encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:70], s.count(old))
    s = s.replace(old, new)

# --- build into site/ and publish only that ---
rep('''import json, os, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))''',
'''import json, os, html, datetime, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")   # the only directory that ships''')

rep('''def write(path, content):
    full = os.path.join(ROOT, path)''',
'''def write(path, content):
    full = os.path.join(OUT, path)''')

# clean output dir + copy static assets
rep('''# ---------- home ----------''',
'''def reset_out():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)

# ---------- home ----------''')

# --- og:type per page ---
rep('''def head(title, desc, depth, canonical_path, extra_head="", og_image=None):''',
    '''def head(title, desc, depth, canonical_path, extra_head="", og_image=None, og_type="website"):''')
rep('''<meta property="og:type" content="website">''',
    '''<meta property="og:type" content="{og_type}">''')

rep('''def page(title, desc, depth, canonical_path, body, extra_head="", body_attrs="", og_image=None):
    return (head(title, desc, depth, canonical_path, extra_head, og_image) +
            f"\\n<body{body_attrs}>\\n" + body + f"\\n{data_script()}\\n" +''',
'''def page(title, desc, depth, canonical_path, body, extra_head="", body_attrs="", og_image=None,
         og_type="website"):
    # the item index is only needed on pages that actually filter client-side
    embed = data_script() + "\\n" if 'id="cards"' in body else ""
    return (head(title, desc, depth, canonical_path, extra_head, og_image, og_type) +
            f"\\n<body{body_attrs}>\\n" + body + "\\n" + embed +''')

# item pages: article type
rep('''          page(it["seo_title"], it["seo_desc"], 2, f"/item/{it['slug']}/", body,
               extra_head=ld_script(ld_article) + ld_script(ld_bc), og_image=og_img))''',
'''          page(it["seo_title"], it["seo_desc"], 2, f"/item/{it['slug']}/", body,
               extra_head=ld_script(ld_article) + ld_script(ld_bc), og_image=og_img, og_type="article"))''')

# --- category pages: real H1, description floor ---
rep('''<section class="sec-head"><h2>{esc(c['name'])}</h2><span class="more">{len(cat_items)} مادة منشورة</span></section>''',
    '''<section class="sec-head"><h1>{esc(c['name'])}</h1><span class="more">{len(cat_items)} مادة منشورة</span></section>''')

rep('''    desc = blurb or (f"كل جديد قسم {c['name']}: " + "، ".join(c["subs"]) + ". رصد يومي موثق بالمصادر على قناص الجديد.")''',
'''    desc = blurb or (f"كل جديد قسم {c['name']}: " + "، ".join(c["subs"]) + ". رصد يومي موثق بالمصادر على قناص الجديد.")
    while len(desc) < 80:
        desc += " نضيف الجديد منه أولاً بأول."''')

# --- all-categories page: meta floors ---
rep('''          page(f"كل الأقسام — {SITE_NAME}", "الأقسام التسعة عشر في قناص الجديد مع أقسامها الفرعية وعدد المواد في كل قسم.",''',
'''          page(f"كل الأقسام التسعة عشر — {SITE_NAME}",
               "خريطة أقسام قناص الجديد كاملة: التسعة عشر قسماً كلها مع أقسامها الفرعية وعدد المواد المنشورة في كل قسم حتى الآن.",''')

# --- 404 page ---
rep('''# ---------- sitemap & robots ----------''',
'''# ---------- 404 ----------
def build_404():
    """Served by GitHub Pages for any missing path. Its links are absolute on purpose:
    a relative link cannot resolve correctly from an arbitrary missing URL."""
    body = f"""{header(0)}
<main class="wrap">
<section class="hero"><div class="wrap">
<h1>هذه الصفحة غير موجودة</h1>
<p>الرابط الذي فتحته قد يكون قديماً أو مكتوباً خطأ. كل ما ننشره موجود في الصفحات التالية، ونضيف جديداً كل يوم.</p>
</div></section>
<main class="wrap">
<div class="cat-grid">
<a class="cat-card" href="{BASE}/" style="--c:#0e7c6b"><div class="c-name">الرئيسية</div><div class="c-count">أحدث ما رصدناه اليوم</div></a>
<a class="cat-card" href="{BASE}/categories/" style="--c:#b45309"><div class="c-name">كل الأقسام</div><div class="c-count">19 قسماً وأقسامها الفرعية</div></a>
</div>
<p class="cat-intro" style="margin-top:22px">إن وصلت إلى هنا من رابط داخلي في الموقع، فهذا خطأ منّا ونصلحه. راسلنا عبر حساب الموقع على GitHub.</p>
</main>
{footer(0)}"""
    write("404.html", page(f"الصفحة غير موجودة — {SITE_NAME}",
                           "هذه الصفحة غير موجودة في قناص الجديد. من هنا تعود إلى الرئيسية أو إلى قائمة الأقسام التسعة عشر كلها.",
                           0, "/404.html", body))

# ---------- sitemap & robots ----------''')

# --- build order: reset first, 404 in ---
rep('''build_home()
build_categories_page()''',
'''reset_out()
build_home()
build_categories_page()
build_404()''')

open("build.py", "w", encoding="utf-8").write(s)
print("build.py patched (site/ output, h1, og:type, 404)")
