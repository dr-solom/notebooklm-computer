#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os, html
ROOT = os.path.dirname(os.path.abspath(__file__))
BOOK = "الحاسب الآلي — جزء الإدارة"
SITE = "notebooklm-computer"
LEAD = "كتاب تطبيقات إدارية واقتصادية باستخدام الحاسب الآلي (جزء إدارة الأعمال) — د. أمل جاد، شرح تفصيلي بالمصري لكل فصل في المنهج."
DATA = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
ITEMS = DATA["items"]
ECO_PATH = os.path.join(ROOT, "data_eco.json")
ECO = json.load(open(ECO_PATH, encoding="utf-8")) if os.path.exists(ECO_PATH) else {"items": []}
ECO_ITEMS = ECO["items"]
BOOK2 = "الجزء الأول — اقتصاد (د. فاطمة وياسمين)"

HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6efdd">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{book}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
{ogimage}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@400;700&family=Noto+Naskh+Arabic:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/style.css?v=1873b8e3">
</head>
<body>
<header>
  <div class="stamp">أرشيف</div>
  <a class="brand" href="{prefix}index.html">نوت بوك<small>أرشيف نوت بوك · شغل NotebookLM</small></a>
</header>
"""

FOOT = """<div class="credit" dir="ltr">Made by Dr. Islam Al-Zuhairi</div>
</body>
</html>
"""

def e(s): return html.escape(s, quote=True)

def eco_block():
    if not ECO_ITEMS:
        return ""
    lbl = "عنصر واحد" if len(ECO_ITEMS) == 1 else f"{len(ECO_ITEMS)} عناصر"
    out = [f'  <h2 style="margin-top:34px">{BOOK2} <span class="count">{lbl}</span></h2>',
           '  <p class="lead" style="margin:-6px 0 14px">الجزء الأول من نفس الكتاب (اقتصاد) — د. أ.م. فاطمة نسيم عبد الفتاح و د. ياسمين الخضري. الفصل الأول (اقتصاد المعرفة/الرقمي) ملغي عند محاسب.</p>',
           '  <div class="shelf">']
    for n, it in enumerate(ECO_ITEMS, 1):
        out.append(
f"""    <a class="item" href="watch/{it['id']}.html"><div class="num">{n}</div><div class="thumb"><img src="posters/{it['id']}.jpg" alt="{e(it['title'])}" loading="lazy"><div class="play"><span>▶</span></div><div class="dur">{it['duration']}</div></div><div class="body"><h3>{e(it['title'])}</h3><p class="excerpt">{e(it['summary'])}</p><div class="meta"><span class="chip hot">Video Overview</span><span class="chip">{it['date_label']}</span><span class="chip" dir="ltr">{it['duration']}</span></div></div></a>""")
    out.append('  </div>')
    return "\n".join(out)

def build_watch_eco(n, it):
    nxt = ECO_ITEMS[n + 1] if n + 1 < len(ECO_ITEMS) else None
    nxt_link = f"""<a class="btn" href="{nxt['id']}.html">الفيديو اللي بعده: {e(nxt['title'])} ›</a>""" if nxt else ""
    og = f'<meta property="og:image" content="https://dr-solom.github.io/{SITE}/posters/{it["id"]}.jpg">\n'
    page = HEAD.format(title=f"{it['title']} · {BOOK2}", desc=e(it["summary"]), book=BOOK2, prefix="../", ogimage=og)
    page += f"""<div class="wrap">
  <div class="crumbs"><a href="https://dr-solom.github.io/notebooklm-archive/">كل الكتب</a> › <a href="../index.html">{BOOK}</a> › {BOOK2} › {n+1} من {len(ECO_ITEMS)}</div>
  <div class="hero">
    <h1>{e(it['title'])}<span class="under"></span></h1>
    <div class="meta"><span class="chip hot">Video Overview</span><span class="chip">{it['date_label']}</span><span class="chip" dir="ltr">{it['duration']}</span></div>
    <p class="lead">{e(it['summary'])}</p>
  </div>
  <div class="player">
    <video controls playsinline preload="metadata" poster="../posters/{it['id']}.jpg" src="../videos/{it['id']}.mp4">المتصفح بتاعك مش بيدعم تشغيل الفيديو.</video>
  </div>
  <div class="note">الفيديو طالع من نوت بوك زي ما هو. فيه علامة مائية صغيرة من Gemini في الركن اليمين تحت، ومش بنشيلها.</div>
  <div class="pager">{nxt_link}</div>
  <div class="info"><dl><dt>الكتاب</dt><dd>{BOOK2}</dd><dt>النوع</dt><dd>فيديو</dd><dt>المدة</dt><dd>{it['duration']}</dd><dt>التاريخ</dt><dd>{it['date_label']}</dd><dt>الحجم</dt><dd>{it['size_label']}</dd><dt>الأبعاد</dt><dd>{it['dims']}</dd></dl></div>
  <a class="btn ghost" href="../index.html">رجوع لبلاي ليست الكتاب</a>
  <footer>{BOOK2} · أرشيف نوت بوك · شغل NotebookLM</footer>
</div>
""" + FOOT
    open(os.path.join(ROOT, "watch", it["id"] + ".html"), "w", encoding="utf-8").write(page)

def build_index():
    rows = []
    for n, it in enumerate(ITEMS, 1):
        rows.append(
f"""    <a class="item" href="watch/{it['id']}.html"><div class="num">{n}</div><div class="thumb"><img src="posters/{it['id']}.jpg" alt="{e(it['title'])}" loading="lazy"><div class="play"><span>▶</span></div><div class="dur">{it['duration']}</div></div><div class="body"><h3>{e(it['title'])}</h3><p class="excerpt">{e(it['summary'])}</p><div class="meta"><span class="chip hot">Video Overview</span><span class="chip">{it['date_label']}</span><span class="chip" dir="ltr">{it['duration']}</span></div></div></a>""")
    title = f"{BOOK} · {BOOK}"
    page = HEAD.format(title=title, desc=e(LEAD), book=BOOK, prefix="", ogimage="") 
    page += f"""<div class="wrap">
<div class="crumbs"><a href="https://dr-solom.github.io/notebooklm-archive/">كل الكتب</a> › {BOOK}</div>
  <div class="hero">
    <h1>{BOOK}<span class="under"></span></h1>
    <p class="lead">{e(LEAD)}</p>
  </div>
  <h2>بلاي ليست الكتاب <span class="count">{len(ITEMS)} عناصر</span></h2>
  <div class="shelf">
""" + "\n".join(rows) + """
  </div>
""" + eco_block() + """

  <a class="btn ghost" style="margin-top:22px" href="https://dr-solom.github.io/notebooklm-archive/">رجوع لكل الكتب</a>
  <footer>""" + BOOK + """ · أرشيف نوت بوك · شغل NotebookLM</footer>
</div>
""" + FOOT
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)

def build_watch(n, it):
    nxt = ITEMS[n] if n + 1 < len(ITEMS) else None
    prev_link = f"""<div class="pager"><a class="btn" href="{nxt['id']}.html">الفيديو اللي بعده: {e(nxt['title'])} ›</a></div>""" if nxt else ""
    og = f'<meta property="og:image" content="https://dr-solom.github.io/{SITE}/posters/{it["id"]}.jpg">\n'
    page = HEAD.format(title=f"{it['title']} · {BOOK}", desc=e(it["summary"]), book=BOOK, prefix="../", ogimage=og)
    page += f"""<div class="wrap">
  <div class="crumbs"><a href="https://dr-solom.github.io/notebooklm-archive/">كل الكتب</a> › <a href="../index.html">{BOOK}</a> › {n+1} من {len(ITEMS)}</div>
  <div class="hero">
    <h1>{e(it['title'])}<span class="under"></span></h1>
    <div class="meta"><span class="chip hot">Video Overview</span><span class="chip">{it['date_label']}</span><span class="chip" dir="ltr">{it['duration']}</span></div>
    <p class="lead">{e(it['summary'])}</p>
  </div>
  <div class="player">
    <video controls playsinline preload="metadata" poster="../posters/{it['id']}.jpg" src="../videos/{it['id']}.mp4">المتصفح بتاعك مش بيدعم تشغيل الفيديو.</video>
  </div>
  <div class="note">الفيديو طالع من نوت بوك زي ما هو. فيه علامة مائية صغيرة من Gemini في الركن اليمين تحت، ومش بنشيلها.</div>
  {prev_link}
  <div class="info"><dl><dt>الكتاب</dt><dd>{BOOK}</dd><dt>النوع</dt><dd>فيديو</dd><dt>المدة</dt><dd>{it['duration']}</dd><dt>التاريخ</dt><dd>{it['date_label']}</dd><dt>الحجم</dt><dd>{it['size_label']}</dd><dt>الأبعاد</dt><dd>{it['dims']}</dd></dl></div>
  <a class="btn ghost" href="../index.html">رجوع لبلاي ليست الكتاب</a>
  <footer>{BOOK} · أرشيف نوت بوك · شغل NotebookLM</footer>
</div>
""" + FOOT
    open(os.path.join(ROOT, "watch", it["id"] + ".html"), "w", encoding="utf-8").write(page)

os.makedirs(os.path.join(ROOT, "watch"), exist_ok=True)
build_index()
for n, it in enumerate(ITEMS):
    build_watch(n, it)
for n, it in enumerate(ECO_ITEMS):
    build_watch_eco(n, it)
print("built", len(ITEMS), "items")
