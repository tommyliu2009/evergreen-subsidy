#!/usr/bin/env python3
"""產生 39 個計畫深度指南頁，並更新首頁連結、sitemap 與 llms.txt。"""
import glob, html, json, os, re, subprocess

HERE = "/workspace/evergreen-subsidy"
GEN = "/workspace/gb112b/gen"
SITE = "https://web12.subsidyking.tw/"
UPDATED = "2026-12-28"

subprocess.check_call(["python3", "build_site.py"], cwd=HERE)
items = json.load(open("/workspace/gb112b/items.json", encoding="utf-8"))
data = {}
for p in sorted(glob.glob(os.path.join(GEN, "p*.json"))):
    data.update(json.load(open(p, encoding="utf-8")))
assert len(items) == 39 and len(data) == 39

LOCAL_PREFIX = ("km-", "ch-", "tn-", "tp-", "kl-", "hl-", "kh-", "ml-", "cy-", "nt-", "tc-")

def is_local(it):
    return it["id"].startswith(LOCAL_PREFIX)

def esc(s):
    return html.escape(str(s), quote=True)

def linkify(s):
    s = esc(s)
    return re.sub(r"(https://[^\s，。；、）)]+)", r'<a href="\1" target="_blank" rel="noopener">\1</a>', s)

def ul(lines):
    return "<ul>" + "".join(f"<li>{linkify(x)}</li>" for x in lines) + "</ul>"

def related(it):
    same = [x for x in items if x["id"] != it["id"] and x["theme"] == it["theme"]]
    if len(same) < 3:
        same += [x for x in items if x["id"] != it["id"] and x not in same and is_local(x) == is_local(it)]
    return same[:4]

CSS = """
:root{--brand:#1f5a3a;--brand2:#143d27;--gold:#b8741a;--bg:#fbf8f1;--ink:#1d241d;--muted:#4d564d;--line:#d9d2c1}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;font-size:19px;line-height:1.8;color:var(--ink);background:var(--bg)}
body.large{font-size:23px}
a{color:#0f4c81;overflow-wrap:anywhere;word-break:break-word}
.wrap{max-width:980px;margin:0 auto;padding:0 18px}
header.top{background:var(--brand2);color:#fff;position:sticky;top:0;z-index:20}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:10px 18px}
.brand{font-size:1.35rem;font-weight:800;color:#fff;text-decoration:none}
nav.main{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center}
nav.main a{color:#fff}
.fontbtn{background:#f2c46d;border:0;border-radius:8px;padding:6px 12px;font:inherit;font-weight:700;cursor:pointer}
.crumb{margin:16px 0 6px;color:var(--muted)}
h1{font-size:1.7rem;line-height:1.4;color:var(--brand2)}
.meta{color:var(--muted)}
.toc{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 16px;margin:14px 0}
.toc ol{margin:6px 0}
section.block{background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 20px 16px;margin:16px 0}
h2{color:var(--brand2);font-size:1.3rem;border-bottom:2px solid #e7e0cf;padding-bottom:4px}
.case{border-left:5px solid var(--gold);padding:4px 12px;margin:10px 0;background:#fffaf0}
.links{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.btn{display:inline-block;border:1px solid var(--brand);border-radius:999px;padding:4px 12px;text-decoration:none;background:#f4faf6}
.related{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.related a{display:block;background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px;text-decoration:none}
footer{background:var(--brand2);color:#fff;padding:24px 0;margin-top:20px}
footer a{color:#fff}
.ad{margin-top:10px;display:inline-block;background:#fff;color:#1d241d;border-radius:10px;padding:10px 16px;line-height:1.7;font-weight:600}
@media (max-width:640px){body{font-size:18px}body.large{font-size:21px}h1{font-size:1.4rem}.related{grid-template-columns:1fr}section.block{padding:6px 14px 12px}}
"""

JS = """
(function(){
  var fb=document.getElementById('fontbtn');
  function setLarge(on){
    document.body.classList.toggle('large', on);
    fb.textContent = on ? '標準字體' : '字體放大';
    fb.setAttribute('aria-pressed', on ? 'true' : 'false');
    try { localStorage.setItem('evergreen-large', on ? '1' : '0'); } catch(e) {}
  }
  var saved=false;
  try { saved = localStorage.getItem('evergreen-large') === '1'; } catch(e) {}
  setLarge(saved);
  fb.addEventListener('click', function(){ setLarge(!document.body.classList.contains('large')); });
})();
"""

def sources(it):
    out = []
    for pid, label in it.get("king") or []:
        out.append((f"https://www.subsidyking.tw/p/{pid}.html", label))
    for url, label in it.get("extra") or []:
        out.append((url, label))
    for label, url in it.get("official") or []:
        out.append((url, label))
    return out

def render(it):
    d = data[it["id"]]
    slug = it["id"]
    url = f"{SITE}programs/{slug}.html"
    scope = "地方政府" if is_local(it) else "中央部會"
    title = f'{it["title"]}｜申請資格、補助額度、時程與案例｜長青樂齡補助王'
    desc = f'{it["title"]}完整指南：計畫定位、補助對象、額度與自籌、週期性申請時程、申請步驟、公開實績或辦理實況、常見問題與承辦窗口。'
    faq_ld = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article", "@id": url + "#article", "headline": it["title"], "description": desc,
             "inLanguage": "zh-Hant", "dateModified": UPDATED, "mainEntityOfPage": url,
             "author": {"@type": "Organization", "name": "仁禾資訊管理"},
             "publisher": {"@type": "Organization", "name": "仁禾資訊管理"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "長青樂齡補助王", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": it["title"], "item": url}]},
            {"@type": "FAQPage", "mainEntity": faq_ld},
        ],
    }
    case_title = "真實運作案例或公開實績" if not is_local(it) else "官方實施細節與辦理實況"
    parts = []
    parts.append(f'<section class="block" id="intro"><h2>1. 計畫簡介與定位</h2><p>{linkify(d["intro"])}</p><p><strong>為什麼是週期性計畫：</strong>{linkify(d["why"])}</p></section>')
    parts.append(f'<section class="block" id="who"><h2>2. 補助對象與申請資格</h2>{ul(d["who"])}<p><strong>排除或限制條件</strong></p>{ul(d["limits"])}</section>')
    parts.append(f'<section class="block" id="money"><h2>3. 補助額度、經費項目與自籌規定</h2>{ul(d["money"])}<p>金額與比率如有年度調整，依當年度主辦機關公告為準。</p></section>')
    parts.append(f'<section class="block" id="time"><h2>4. 週期性申請時程與提前準備節奏</h2>{ul(d["schedule"])}</section>')
    parts.append(f'<section class="block" id="steps"><h2>5. 申請步驟與必備文件清單</h2><ol>{"".join(f"<li>{linkify(x)}</li>" for x in d["steps"])}</ol><p><strong>必備文件</strong></p>{ul(d["docs"])}</section>')
    chtml = [f'<section class="block" id="cases"><h2>6. {case_title}</h2>']
    if d.get("cases"):
        for c in d["cases"]:
            chtml.append(f'<div class="case"><h3>{esc(c["title"])}</h3><p>{linkify(c["text"])}</p><p>來源：<a href="{esc(c["src"])}" target="_blank" rel="noopener">{esc(c["label"])}</a></p></div>')
    else:
        chtml.append(f'<p>{esc(d.get("caseNote") or "本次查核未找到可公開核對的個案成果，因此不列未經查證的案例，改列官方實施細節與承辦窗口。")}</p>')
    if d.get("impl"):
        chtml.append("<p><strong>實查辦理重點</strong></p>" + ul(d["impl"]))
    chtml.append("</section>")
    parts.append("".join(chtml))
    faq = "".join(f"<h3>{esc(q)}</h3><p>{linkify(a)}</p>" for q, a in d["faq"])
    parts.append(f'<section class="block" id="review"><h2>7. 審查重點與常見問題 FAQ</h2><p><strong>審查重點</strong></p>{ul(d["review"])}{faq}</section>')
    srcs = sources(it)
    sl = "".join(f'<a class="btn" href="{esc(u)}" target="_blank" rel="noopener">{esc(lb)}</a>' for u, lb in srcs)
    parts.append(f'<section class="block" id="contact"><h2>8. 承辦窗口、官方來源與補助王專頁連結</h2>{ul(d["contact"])}<div class="links">{sl}</div><p><a href="../index.html#{esc(slug)}">回首頁查看這項補助的摘要卡片</a></p></section>')
    rel = related(it)
    rel_html = "".join(f'<a href="{esc(x["id"])}.html"><strong>{esc(x["title"])}</strong><br><span>{esc(x["org"])}</span></a>' for x in rel)
    parts.append(f'<section class="block" id="related"><h2>同主題相關計畫</h2><div class="related">{rel_html}</div><p><a href="../index.html">回長青樂齡補助王首頁</a></p></section>')
    toc = "".join(f'<li><a href="#{i}">{n}</a></li>' for i, n in [
        ("intro", "計畫簡介與定位"), ("who", "補助對象與申請資格"), ("money", "補助額度、經費項目與自籌規定"),
        ("time", "週期性申請時程與提前準備節奏"), ("steps", "申請步驟與必備文件清單"), ("cases", case_title),
        ("review", "審查重點與常見問題"), ("contact", "承辦窗口與官方來源")])
    page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="長青樂齡補助王">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="robots" content="index,follow">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-7374EDFKBH"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-7374EDFKBH');</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="../index.html">長青樂齡補助王</a>
<nav class="main" aria-label="主選單">
<a href="../index.html">回首頁</a><a href="../index.html#list">補助查詢</a><a href="#related">相關計畫</a>
<button type="button" class="fontbtn" id="fontbtn" aria-pressed="false">字體放大</button>
</nav>
</div></header>
<main class="wrap">
<p class="crumb"><a href="../index.html">首頁</a> ／ {esc(scope)}計畫指南</p>
<h1>{esc(it["title"])}</h1>
<p class="meta">主辦機關：{esc(it["org"])}　｜　主題：{esc(it["theme"])}　｜　資料核對日：2026 年 12 月 28 日</p>
<nav class="toc" aria-label="本頁目錄"><strong>本頁內容</strong><ol>{toc}</ol></nav>
{"".join(parts)}
<p class="meta">本頁整理自補助王資料庫與主管機關公開資料，僅供參考，非政府官方網站。規定可能調整，申請前請以主辦機關最新公告為準。</p>
</main>
<footer><div class="wrap">
<div>維護：仁禾資訊管理</div>
<div class="ad">仁禾資訊管理<br><a href="mailto:tommyliu2009@gmail.com">tommyliu2009@gmail.com</a><br>Line 帳號: tommyliu2009</div>
</div></footer>
<script>{JS}</script>
</body>
</html>
"""
    return page

os.makedirs(os.path.join(HERE, "programs"), exist_ok=True)
for it in items:
    open(os.path.join(HERE, "programs", it["id"] + ".html"), "w", encoding="utf-8").write(render(it))

# homepage links
idx_path = os.path.join(HERE, "index.html")
idx = open(idx_path, encoding="utf-8").read()
for it in items:
    slug = it["id"]
    idx = idx.replace(f'href="#{slug}"', f'href="programs/{slug}.html"')
    old = f'<h3>{esc(it["title"])}</h3>'
    new = f'<h3><a href="programs/{slug}.html">{esc(it["title"])}</a></h3>'
    if old not in idx:
        raise SystemExit("title not found " + slug)
    idx = idx.replace(old, new, 1)
    marker = f'id="{slug}"'
    pos = idx.find(marker)
    end = idx.find("</article>", pos)
    btn = f'<p class="guide-link"><a class="btn" href="programs/{slug}.html">閱讀完整指南</a></p>'
    idx = idx[:end] + btn + idx[end:]
idx = idx.replace("點選卡片可直接跳到該補助的詳細說明。", "點選卡片可進入該計畫的完整指南頁。")
open(idx_path, "w", encoding="utf-8").write(idx)

urls = [SITE] + [f"{SITE}programs/{it['id']}.html" for it in items]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{u}</loc><lastmod>{UPDATED}</lastmod></url>")
sm.append("</urlset>")
open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

lines = ["# 長青樂齡補助王", "",
         "> 整理針對長青、樂齡與高齡族群的政府補助。每個週期性計畫都有獨立完整指南頁，說明計畫定位、申請資格、補助額度、申請時程、步驟文件、公開實績、常見問題與承辦窗口。", "",
         "- 收錄補助：39 筆（中央 18 筆、地方政府 21 筆）",
         "- 獨立指南頁：39 頁",
         "", "## 頁面", f"- [首頁]({SITE})：焦點計畫、補助查詢與篩選、對象速查、申請準備清單、常見問題", "",
         "## 計畫完整指南"]
for it in items:
    kind = "地方" if is_local(it) else "中央"
    lines.append(f"- [{it['title']}]({SITE}programs/{it['id']}.html)（{it['org']}，{kind}）")
lines += ["", "## 姐妹站", "- [補助王](https://www.subsidyking.tw/)", "- [高齡自主學習補助網](https://web33.subsidyking.tw/)",
          "- [長照補助網](https://ltc.subsidyking.tw/)", "- [網站總覽](https://home.subsidyking.tw/)", "", "維護：仁禾資訊管理", ""]
open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))
print("pages", len(items), "sitemap", len(urls))
