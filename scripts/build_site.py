#!/usr/bin/env python3
"""Build the static reading site: Chinese at the site root, English under /en/."""
import json, os, re, sys, html, shutil, posixpath, hashlib
from markdown_it import MarkdownIt

_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(_HERE)
SITE = sys.argv[2] if len(sys.argv) > 2 else ROOT

CAT_ORDER = ["alignment", "economics", "frontier-red-team", "interpretability",
             "societal-impacts", "engineering", "science", "uncategorized"]
CAT_META = {
    "zh": {
        "alignment": ("对齐", "理解 AI 模型风险，确保未来的模型保持有用、诚实、无害。"),
        "economics": ("经济学", "研究 AI 对经济、劳动力市场与生产力的影响。"),
        "frontier-red-team": ("前沿红队", "通过对抗性测试发现前沿 AI 系统的安全风险。"),
        "interpretability": ("可解释性", "打开模型内部，理解神经网络在做什么。"),
        "societal-impacts": ("社会影响", "AI 如何改变社会、机构与人们的日常决策。"),
        "engineering": ("工程", "Anthropic 在构建可靠系统时的工程实践。"),
        "science": ("科学", "AI 如何加速科学研究与发现。"),
        "uncategorized": ("其他研究", "未归入上述分类的其他研究文章。"),
    },
    "en": {
        "alignment": ("Alignment", "Understanding AI model risks so future models stay helpful, honest and harmless."),
        "economics": ("Economics", "Researching how AI affects the economy, labour markets and productivity."),
        "frontier-red-team": ("Frontier Red Team", "Finding safety risks in frontier AI systems through adversarial testing."),
        "interpretability": ("Interpretability", "Opening up the model to understand what neural networks are doing."),
        "societal-impacts": ("Societal Impacts", "How AI changes society, institutions and everyday decisions."),
        "engineering": ("Engineering", "Anthropic's engineering practice for building reliable systems."),
        "science": ("Science", "How AI accelerates scientific research and discovery."),
        "uncategorized": ("Uncategorized", "Other research articles outside the categories above."),
    },
}

LANG = {
    "zh": {
        "dir": (),
        "html_lang": "zh-CN",
        "brand": "Anthropic Research",
        "nav": [("index.html", "首页"), ("categories/index.html", "分类"), ("search.html", "搜索")],
        "switch": "English",
        "switch_lang": "en",
        "footer": '仅供学习阅读，版权归 <a href="https://www.anthropic.com/research">Anthropic</a> 所有',
        "site_title": "ForesAi 研究",
        "site_desc": "Anthropic 研究文章中文译本",
        "back": "← 返回全部文章",
        "prev": "上一篇",
        "next": "下一篇",
        "toc_title": "目录",
        "toc_expand": "展开目录",
        "all": "全部",
        "cats_h1": "分类",
        "cats_p": "按 Anthropic 的研究方向浏览全部中文译文。",
        "cats_title": "分类",
        "cats_desc": "按研究领域浏览",
        "cat_count": "共 %d 篇文章",
        "tile_count": "%d 篇",
        "search_h1": "搜索",
        "search_p": "按标题或摘要检索中文译文。",
        "search_placeholder": "输入关键词，例如：对齐、红队、Claude Code",
        "search_desc": "搜索中文译文",
        "js_found": "找到 %d 篇",
        "js_hint": "共 %d 篇，输入关键词开始搜索",
        "nf_h1": "404",
        "nf_p": "没有找到这个页面。",
        "home": "← 回到首页",
    },
    "en": {
        "dir": ("en",),
        "html_lang": "en",
        "brand": "Anthropic Research",
        "nav": [("index.html", "Home"), ("categories/index.html", "Categories"), ("search.html", "Search")],
        "switch": "简体中文",
        "switch_lang": "zh",
        "footer": 'For personal reading only. All content © <a href="https://www.anthropic.com/research">Anthropic</a>.',
        "site_title": "Anthropic Research (English)",
        "site_desc": "Anthropic research articles in the original English",
        "back": "← Back to all articles",
        "prev": "Previous",
        "next": "Next",
        "toc_title": "Contents",
        "toc_expand": "Expand contents",
        "all": "All",
        "cats_h1": "Categories",
        "cats_p": "Browse all articles by Anthropic research area (original English).",
        "cats_title": "Categories",
        "cats_desc": "Browse by research area",
        "cat_count": "%d articles",
        "tile_count": "%d articles",
        "search_h1": "Search",
        "search_p": "Search English titles and summaries.",
        "search_placeholder": "Type a keyword, e.g. alignment, red team, Claude Code",
        "search_desc": "Search English articles",
        "js_found": "Found %d articles",
        "js_hint": "%d articles in total — start typing to search",
        "nf_h1": "404",
        "nf_p": "This page could not be found.",
        "home": "← Back to home",
    },
}

md = MarkdownIt('commonmark', {'html': True, 'linkify': False}).enable('table')


def parse_md(path):
    """Return (frontmatter dict, body markdown)."""
    txt = open(path, encoding='utf-8').read()
    fm = {}
    body = txt
    if txt.startswith('---'):
        end = txt.find('\n---', 3)
        if end > 0:
            raw = txt[3:end].strip()
            body = txt[end + 4:].lstrip('\n')
            for line in raw.split('\n'):
                if ':' in line:
                    k, v = line.split(':', 1)
                    k = k.strip(); v = v.strip()
                    try:
                        fm[k] = json.loads(v)
                    except Exception:
                        fm[k] = v.strip('"')
    return fm, body


def esc(s):
    return html.escape(s or '', quote=True)


def P(lang, *segs):
    """Site-relative path segments for a page in `lang`."""
    return LANG[lang]['dir'] + tuple(segs)


def url(from_parts, to_parts, absolute=False):
    """Relative link from the page at `from_parts` to the page at `to_parts`.

    With `absolute=True` return a site-root-absolute path (used by 404 pages,
    which Netlify serves at the URL the visitor actually requested).
    """
    if absolute:
        return '/' + '/'.join(to_parts)
    base = posixpath.dirname('/'.join(from_parts)) or '.'
    return posixpath.relpath('/'.join(to_parts), base)


def prefix_of(parts):
    return '../' * (len(parts) - 1)


PAGE_TMPL = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{prefix}assets/{css}">
<script src="{prefix}assets/{tocjs}" defer></script>
<link rel="alternate" hreflang="zh-CN" href="{alt_zh}">
<link rel="alternate" hreflang="en" href="{alt_en}">
</head>
<body>
<header class="site-header">
  <a class="brand" href="{home}">{brand}</a>
  <nav class="nav">
{nav}
    <a class="lang-switch" href="{switch_href}">{switch_label}</a>
  </nav>
</header>
<main class="container{body_class}">
{body}
</main>
<footer class="site-footer">
  <p>{footer}</p>
</footer>
</body>
</html>
'''


def page(lang, parts, title, desc, body, switch_href, absolute=False, body_class=''):
    """Write one page. `parts` is the site-relative path of the page itself."""
    L = LANG[lang]
    U = lambda target: url(parts, target, absolute)
    prefix = '/' if absolute else prefix_of(parts)
    nav = "\n".join('    <a href="%s">%s</a>' % (U(P(lang, *rel.split('/'))), esc(label))
                    for rel, label in L['nav'])
    rel_parts = parts[1:] if lang == 'en' else parts
    htmltxt = PAGE_TMPL.format(
        lang=L['html_lang'], title=esc(title), desc=esc(desc), body=body, prefix=prefix,
        css=CSS_NAME, tocjs=TOCJS_NAME, body_class=body_class,
        alt_zh=U(P('zh', *rel_parts)), alt_en=U(P('en', *rel_parts)),
        home=U(P(lang, 'index.html')), brand=esc(L['brand']), nav=nav,
        switch_href=switch_href, switch_label=esc(L['switch']), footer=L['footer'])
    out = os.path.join(SITE, *parts)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(htmltxt)


SITE_HOST = 'https://www.anthropic.com'


def rewrite_md_links(h, art, prefix):
    """Fix relative asset links so they work from the generated page."""
    h = h.replace('src="../../media/', 'src="%smedia/' % prefix)
    h = h.replace('href="../../media/', 'href="%smedia/' % prefix)
    h = h.replace('href="../../articles/', 'href="%s' % prefix)
    # site-relative links to the original site -> absolute
    h = re.sub(r'href="(/[^/"][^"]*)"', lambda m: 'href="%s%s"' % (SITE_HOST, m.group(1)), h)
    # bare e-mail / domain hrefs that are not valid links
    h = re.sub(r'href="([\w.+-]+@[\w.-]+)"', lambda m: 'href="mailto:%s"' % m.group(1), h)
    h = re.sub(r'href="(?!https?:|mailto:|#|/|\.)([a-z0-9-]+\.(?:com|org|ai|io|net)/[^"]*)"',
               lambda m: 'href="https://%s"' % m.group(1), h)
    return h


STYLE = r'''
:root{--bg:#faf9f5;--fg:#141413;--muted:#6b6a65;--line:#e3e0d6;--accent:#cc785c;--card:#fff}
*{box-sizing:border-box}
html,body{max-width:100%;overflow-x:hidden}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.75 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans SC","PingFang SC","Hiragino Sans GB",sans-serif;overflow-wrap:break-word;word-break:break-word}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.site-header{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:.6rem 1rem;padding:.85rem 1.5rem;border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:10}
.brand{font-weight:700;color:var(--fg);letter-spacing:.01em;white-space:nowrap}
.nav{display:flex;flex-wrap:wrap;align-items:center;gap:.35rem}
.nav a{color:var(--muted);margin-left:.9rem;white-space:nowrap}
.nav a:hover{color:var(--fg)}
.nav a.lang-switch{border:1px solid var(--line);border-radius:999px;padding:.1rem .7rem;font-size:.85rem}
.nav a.lang-switch:hover{border-color:var(--accent);color:var(--accent)}
.container{max-width:1024px;margin:0 auto;padding:2rem 1.25rem 4rem}
.hero h1{font-size:2.1rem;margin:.2rem 0 .4rem}
.hero p{color:var(--muted);margin:.2rem 0 1.6rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:1rem;display:flex;flex-direction:column;gap:.35rem;transition:transform .12s ease,box-shadow .12s ease}
.card:hover{text-decoration:none;transform:translateY(-2px);box-shadow:0 6px 18px rgba(20,20,19,.06)}
.card .cat{font-size:.75rem;color:var(--accent);letter-spacing:.04em;text-transform:uppercase}
.card h3{margin:0;font-size:1.02rem;line-height:1.45;color:var(--fg)}
.card p{margin:0;color:var(--muted);font-size:.86rem;line-height:1.6;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.card .date{font-size:.78rem;color:#8b8a84;margin-top:auto}
.filters{display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0 1.6rem}
.filters a,.filters button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:.28rem .85rem;font-size:.85rem;color:var(--muted);cursor:pointer}
.filters a.active,.filters a:hover{border-color:var(--accent);color:var(--accent);text-decoration:none}
article.post{background:#fff;border:1px solid var(--line);border-radius:14px;padding:2rem 2.25rem}
article.post h1{font-size:1.9rem;line-height:1.35;margin:.2rem 0 .6rem}
article.post h2{margin-top:2.2rem;font-size:1.35rem;border-bottom:1px solid var(--line);padding-bottom:.35rem}
article.post h3{margin-top:1.8rem;font-size:1.12rem}
article.post img,article.post video{max-width:100%;height:auto;border-radius:8px;display:block;margin:1rem auto}
article.post a{overflow-wrap:anywhere;word-break:break-word}
article.post p>em:only-child{display:block;text-align:center;color:var(--muted);font-size:.86rem;margin:-.4rem 0 1.2rem}
article.post pre{background:#141413;color:#f5f2ea;border-radius:8px;padding:1rem;overflow-x:auto;font-size:.85rem;line-height:1.6;-webkit-overflow-scrolling:touch}
article.post code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.9em}
article.post pre code{overflow-wrap:normal;white-space:pre}
article.post table{border-collapse:collapse;width:100%;font-size:.9rem;display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}
article.post th,article.post td{border:1px solid var(--line);padding:.45rem .6rem;vertical-align:top}
article.post blockquote{margin:1rem 0;padding:.4rem 1rem;border-left:3px solid var(--accent);color:#3d3c38;background:#fbfaf7}
.meta{color:var(--muted);font-size:.85rem;margin-bottom:1.2rem}
.pill{display:inline-block;background:#f2efe6;border-radius:999px;padding:.1rem .6rem;font-size:.78rem;color:var(--muted);margin-right:.4rem}
.back{display:inline-block;margin-top:2rem;color:var(--muted);font-size:.85rem}
.postnav{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-top:2rem}
.postnav a{background:#fff;border:1px solid var(--line);border-radius:10px;padding:.9rem 1rem;display:flex;flex-direction:column;gap:.35rem;transition:transform .12s ease,border-color .12s ease}
.postnav a:hover{text-decoration:none;border-color:var(--accent);transform:translateY(-2px)}
.postnav .lbl{font-size:.75rem;color:var(--accent);letter-spacing:.04em}
.postnav .ttl{font-size:.95rem;line-height:1.45;color:var(--fg);font-weight:600}
.postnav .next{text-align:right}
.site-footer{border-top:1px solid var(--line);padding:1.5rem;text-align:center;color:var(--muted);font-size:.82rem}
.cat-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:1rem}
.cat-tile{background:#fff;border:1px solid var(--line);border-radius:12px;padding:1.1rem}
.cat-tile h2{margin:.1rem 0 .3rem;font-size:1.1rem}
.cat-tile p{color:var(--muted);font-size:.86rem;margin:.2rem 0 .6rem}
#q{width:100%;padding:.8rem 1rem;border:1px solid var(--line);border-radius:10px;font-size:1rem;background:#fff}
.result{padding:.85rem 0;border-bottom:1px solid var(--line)}
.result h3{margin:0 0 .2rem;font-size:1rem}
.result p{margin:0;color:var(--muted);font-size:.86rem}
.hidden{display:none}
/* 文章页侧边目录 */
.container.reading-page{max-width:1180px}
.reading{display:grid;grid-template-columns:232px minmax(0,1fr);gap:32px;align-items:start}
.reading.no-toc{grid-template-columns:minmax(0,1fr)}
.reading-main{min-width:0}
.toc-side{position:sticky;top:76px}
.toc-panel{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 0 12px;box-shadow:0 2px 14px rgba(0,0,0,.035)}
.toc-head{display:flex;align-items:baseline;justify-content:space-between;padding:0 16px 10px}
.toc-title{font-size:12px;font-weight:700;letter-spacing:.08em;color:var(--muted)}
.toc-pct{font-size:12px;color:var(--accent);font-variant-numeric:tabular-nums;margin-left:auto}
.toc-toggle{display:none;align-items:center;justify-content:center;width:28px;height:28px;margin-left:8px;padding:0;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--muted);cursor:pointer;flex:0 0 auto}
.toc-toggle:hover{color:var(--accent);border-color:var(--accent)}
.toc-caret{display:block;width:7px;height:7px;border-right:1.8px solid currentColor;border-bottom:1.8px solid currentColor;transform:translateY(-2px) rotate(45deg);transition:transform .2s ease}
.toc-panel.open .toc-caret{transform:translateY(1px) rotate(-135deg)}
.toc-track{height:2px;background:var(--line);border-radius:2px;margin:0 16px 10px;overflow:hidden}
.toc-track-fill{height:100%;width:0;background:var(--accent);transition:width .12s linear}
.toc{overflow-y:auto;max-height:calc(100vh - 190px);font-size:13.5px;scrollbar-width:thin}
.toc ul{list-style:none;margin:0 0 0 18px;padding:0 0 0 10px;border-left:1px solid var(--line)}
.toc li{margin:1px 0}
.toc li.lv3{padding-left:10px}
.toc a{position:relative;display:block;padding:6px 10px;border-radius:0 7px 7px 0;color:var(--muted);font-size:13.2px;line-height:1.5}
.toc li.lv3 a{font-size:12.6px}
.toc a::before{content:"";position:absolute;left:-11px;top:50%;transform:translateY(-50%);width:5px;height:5px;border-radius:50%;background:var(--line);transition:background .15s ease,box-shadow .15s ease}
.toc li.lv3 a::before{left:-21px;width:4px;height:4px}
.toc a:hover{background:#f4f1ea;color:var(--fg);text-decoration:none}
.toc a.active{background:#f4f1ea;color:var(--accent);font-weight:650}
.toc a.active::before{background:var(--accent);box-shadow:0 0 0 3px rgba(204,120,92,.16)}
article.post h2,article.post h3{scroll-margin-top:80px}
/* 平板 */
@media (max-width:820px){
  .container{padding:1.5rem 1rem 3rem}
  article.post{padding:1.5rem}
  .reading{display:block}
  .toc-side{position:sticky;top:64px;z-index:15;margin:0 0 18px}
  .toc-panel{position:relative;padding:8px 0;border-radius:12px;box-shadow:0 2px 10px rgba(0,0,0,.06)}
  .toc-head{align-items:center;padding:0 12px}
  .toc-title{font-size:12.5px}
  .toc-toggle{display:flex}
  .toc-track{display:none}
  .toc-panel.open .toc-track{display:block;margin:8px 12px 2px}
  .toc-panel:not(.open) .toc{display:none}
  .toc-panel.open .toc{display:block;position:absolute;left:-1px;right:-1px;top:100%;z-index:16;background:var(--card);border:1px solid var(--line);border-top:0;border-radius:0 0 12px 12px;box-shadow:0 14px 30px rgba(0,0,0,.14);max-height:min(56vh,420px);overflow-y:auto;overscroll-behavior:contain;padding:6px 8px 10px 0;-webkit-overflow-scrolling:touch}
  .toc-panel.open .toc ul{margin-top:2px}
  .toc ul{margin-left:16px}
  .toc a{padding:9px 10px;font-size:14px;line-height:1.45}
  .toc li.lv3 a{font-size:13.2px;padding:8px 10px}
  article.post h2,article.post h3{scroll-margin-top:104px}
}
/* 手机 */
@media (max-width:640px){
  .site-header{padding:.7rem 1rem;gap:.5rem}
  .brand{font-size:1rem}
  .nav{gap:.25rem;width:100%;justify-content:space-between}
  .nav a{margin-left:0;font-size:.9rem}
  .nav a.lang-switch{padding:.05rem .55rem;font-size:.8rem}
  .hero h1{font-size:1.5rem}
  .container{padding:1.25rem .9rem 2.5rem}
  .grid,.cat-grid{grid-template-columns:1fr;gap:.8rem}
  .card{padding:.9rem}
  .card p{-webkit-line-clamp:4}
  article.post{padding:1.1rem .95rem;border-radius:10px}
  article.post h1{font-size:1.45rem}
  article.post h2{font-size:1.2rem;margin-top:1.8rem}
  article.post h3{font-size:1.05rem}
  article.post table{font-size:.82rem}
  article.post th,article.post td{padding:.35rem .45rem}
  .cat-tile{padding:.9rem}
  .filters{margin:.75rem 0 1.2rem;gap:.4rem}
  .filters a,.filters button{padding:.24rem .7rem;font-size:.8rem}
  .site-footer{padding:1.2rem .9rem;font-size:.78rem;line-height:1.6}
  .meta{font-size:.8rem;overflow-wrap:anywhere}
  .postnav{grid-template-columns:1fr;gap:.7rem;margin-top:1.5rem}
  .postnav a{padding:.8rem .9rem}
  .postnav .next{text-align:left}
  .postnav .ttl{font-size:.9rem}
}
/* 超窄屏 */
@media (max-width:380px){
  .brand{font-size:.95rem}
  .nav a{font-size:.84rem}
  article.post h1{font-size:1.3rem}
}
/* 触摸设备点击反馈优化 */
@media (hover:none){
  .card:hover{transform:none;box-shadow:none}
  a:hover{text-decoration:none}
}
'''

# Content-hashed stylesheet name so a stale CDN/browser cache cannot serve old CSS.
CSS_NAME = 'style.' + hashlib.sha256(STYLE.encode('utf-8')).hexdigest()[:12] + '.css'

SEARCH_JS = r'''
const inp=document.getElementById('q'), box=document.getElementById('results'), cnt=document.getElementById('count');
const TXT=window.__SEARCH_TXT__;
function render(q){
  q=q.trim().toLowerCase();
  const res=q?DATA.filter(d=>(d.t+' '+d.s).toLowerCase().includes(q)):[];
  cnt.textContent=q?(TXT.found.replace('%d',res.length)):TXT.hint.replace('%d',DATA.length);
  box.innerHTML=res.slice(0,80).map(d=>'<div class="result"><h3><a href="'+d.u+'">'+d.t+'</a></h3><p>'+d.d+' · '+(d.s||'')+'</p></div>').join('');
}
inp.addEventListener('input',()=>render(inp.value));
render('');
'''

# Article sidebar TOC: highlight the current section, show reading progress,
# and collapse into an expandable panel on narrow screens.
TOC_JS = r'''
/* 文章页（中/英文）：侧栏目录高亮当前章节 + 阅读进度；窄屏下折叠为可展开目录 */
(function () {
  var list = document.getElementById('toc-list');
  if (!list) return;
  var links = [].slice.call(list.querySelectorAll('a[href^="#"]'));
  var heads = [].slice.call(document.querySelectorAll('article.post h2[id],article.post h3[id]'));
  if (!links.length || !heads.length) return;
  var article = document.querySelector('article.post');
  var fill = document.getElementById('toc-fill');
  var pct = document.getElementById('toc-pct');
  var panel = document.querySelector('.toc-panel');
  var toggle = panel ? panel.querySelector('.toc-toggle') : null;
  var mq = window.matchMedia('(max-width: 820px)');
  var en = document.documentElement.lang === 'en';

  function pageTop(el) { return el.getBoundingClientRect().top + window.scrollY; }

  function setToggleLabel(open) {
    if (!toggle) return;
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open
      ? (en ? 'Collapse contents' : '收起目录')
      : (en ? 'Expand contents' : '展开目录'));
  }

  function setActive(a) {
    links.forEach(function (x) {
      var on = x === a;
      x.classList.toggle('active', on);
      if (on) x.setAttribute('aria-current', 'location');
      else x.removeAttribute('aria-current');
    });
    if (!a) return;
    if (list.offsetParent === null) return;
    var box = list.getBoundingClientRect(), item = a.getBoundingClientRect();
    if (item.top < box.top + 16) list.scrollTop -= (box.top + 16 - item.top);
    else if (item.bottom > box.bottom - 16) list.scrollTop += (item.bottom - box.bottom + 16);
  }

  function currentHeading() {
    var line = window.scrollY + 100, cur = heads[0];
    for (var i = 0; i < heads.length; i++) {
      if (pageTop(heads[i]) <= line) cur = heads[i]; else break;
    }
    return cur;
  }

  function progress() {
    if (!article) return 0;
    var start = pageTop(article);
    var end = start + article.offsetHeight - window.innerHeight;
    if (end <= start) return 1;
    return Math.min(1, Math.max(0, (window.scrollY - start) / (end - start)));
  }

  function sync() {
    var href = '#' + currentHeading().id;
    var a = links.filter(function (x) { return x.getAttribute('href') === href; })[0];
    setActive(a);
    var p = progress();
    if (fill) fill.style.width = (p * 100).toFixed(1) + '%';
    if (pct) pct.textContent = Math.round(p * 100) + '%';
  }

  var queued = false;
  function onScroll() {
    if (queued) return;
    queued = true;
    window.requestAnimationFrame(function () { sync(); queued = false; });
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);

  if (panel && toggle) {
    toggle.addEventListener('click', function () {
      var open = panel.classList.toggle('open');
      setToggleLabel(open);
      if (open) window.requestAnimationFrame(sync);
    });
    function collapse() {
      if (panel.classList.contains('open')) {
        panel.classList.remove('open');
        setToggleLabel(false);
      }
    }
    links.forEach(function (a) {
      a.addEventListener('click', function () { if (mq.matches) collapse(); });
    });
    function onMq() { if (!mq.matches) collapse(); }
    if (mq.addEventListener) mq.addEventListener('change', onMq);
    else if (mq.addListener) mq.addListener(onMq);
  }

  links.forEach(function (a) {
    a.addEventListener('click', function () { setActive(a); });
  });
  sync();
})();
'''

# Content-hashed script name so a stale CDN/browser cache cannot serve old JS.
TOCJS_NAME = 'toc.' + hashlib.sha256(TOC_JS.encode('utf-8')).hexdigest()[:12] + '.js'


def heading_like(text, lang):
    """Some source nodes misuse <h2>/<h3> for whole paragraphs; keep real titles only."""
    if not text or '\n' in text:
        return False
    if lang == 'zh':
        return len(text) <= 40 and '。' not in text
    return len(text) <= 80 and not text.endswith('.') and '. ' not in text


def anchorize(body_html, lang):
    """Give real h2/h3 a stable in-page id and return (html, toc items)."""
    items = []
    counter = [0]

    def repl(m):
        lvl, inner = m.group(1), m.group(2)
        text = html.unescape(re.sub(r'<[^>]+>', '', inner)).strip()
        if not heading_like(text, lang):
            return m.group(0)
        counter[0] += 1
        sid = 'sec-%d' % counter[0]
        items.append((int(lvl), sid, text))
        return '<h%s id="%s">%s</h%s>' % (lvl, sid, inner, lvl)

    out = re.sub(r'<h([23])>(.*?)</h\1>', repl, body_html, flags=re.S)
    return out, items


def card(lang, a, from_parts):
    """Listing card linking to `a`'s article page in `lang`."""
    cats = " ".join(CAT_META[lang].get(c, (c, ''))[0] for c in a['categories'])
    href = url(from_parts, P(lang, a['categories'][0], a['slug'] + '.html'))
    if lang == 'zh':
        title, summary = a['title'], a.get('summary') or ''
    else:
        title, summary = a.get('title_en') or a['title'], a.get('summary_en') or ''
    return ('<a class="card" href="%s"><span class="cat">%s</span><h3>%s</h3>'
            '<p>%s</p><span class="date">%s</span></a>'
            % (href, esc(cats), esc(title), esc(summary[:160]), esc(a.get('published') or '')))


def build_lang(lang, idx):
    """Build every page of one language."""
    L = LANG[lang]
    other = 'en' if lang == 'zh' else 'zh'

    # articles in the same order as the homepage (newest first)
    ordered = sorted(idx, key=lambda a: a.get('published') or '', reverse=True)

    # ---- article pages ----
    for pos, a in enumerate(ordered):
        mdpath = a['md'] if lang == 'zh' else a['md_en']
        _fm, body = parse_md(os.path.join(ROOT, mdpath))
        parts = P(lang, a['categories'][0], a['slug'] + '.html')
        other_parts = P(other, a['categories'][0], a['slug'] + '.html')
        body_html = md.render(body)
        body_html = rewrite_md_links(body_html, a, prefix_of(parts))
        body_html, toc_items = anchorize(body_html, lang)
        pills = "".join('<span class="pill">%s</span>' % esc(CAT_META[lang].get(c, (c, ''))[0])
                        for c in a['categories'])
        head = '<div class="meta">%s<span>%s</span></div>' % (pills, esc(a.get('published') or ''))

        def navcard(item, label, cls):
            t = item['title'] if lang == 'zh' else (item.get('title_en') or item['title'])
            href = url(parts, P(lang, item['categories'][0], item['slug'] + '.html'))
            return ('<a class="%s" href="%s"><span class="lbl">%s</span>'
                    '<span class="ttl">%s</span></a>' % (cls, href, esc(label), esc(t)))

        nav = '<nav class="postnav">'
        if pos > 0:
            nav += navcard(ordered[pos - 1], '← ' + L['prev'], 'prev')
        if pos < len(ordered) - 1:
            nav += navcard(ordered[pos + 1], L['next'] + ' →', 'next')
        nav += '</nav>'

        crumbs = '<a class="back" href="%s">%s</a>' % (url(parts, P(lang, 'index.html')), esc(L['back']))
        art = '<article class="post">%s%s</article>\n%s%s' % (head, body_html, nav, crumbs)
        if toc_items:
            lis = "".join('<li class="lv%d"><a href="#%s">%s</a></li>'
                          % (lvl, sid, esc(text)) for lvl, sid, text in toc_items)
            toc = ('<aside class="toc-side"><div class="toc-panel">'
                   '<div class="toc-head"><span class="toc-title">%s</span>'
                   '<span class="toc-pct" id="toc-pct">0%%</span>'
                   '<button class="toc-toggle" type="button" aria-expanded="false" '
                   'aria-controls="toc-list" aria-label="%s">'
                   '<span class="toc-caret" aria-hidden="true"></span></button></div>'
                   '<div class="toc-track"><div class="toc-track-fill" id="toc-fill"></div></div>'
                   '<nav class="toc" id="toc-list"><ul>%s</ul></nav>'
                   '</div></aside>' % (esc(L['toc_title']), esc(L['toc_expand']), lis))
        else:
            toc = ''
        body = '<div class="reading%s">%s<div class="reading-main">%s</div></div>' % (
            '' if toc_items else ' no-toc', toc, art)
        title = a['title'] if lang == 'zh' else a.get('title_en') or a['title']
        desc = (a.get('summary') or a['title']) if lang == 'zh' else (a.get('summary_en') or title)
        page(lang, parts, title + ' | ' + L['site_title'], desc, body,
             url(parts, other_parts), body_class=' reading-page')

    # ---- category pages ----
    cats_present = []
    for c in CAT_ORDER:
        items = [a for a in idx if c in a['categories']]
        if items:
            cats_present.append((c, items))

    for c, items in cats_present:
        name, desc = CAT_META[lang].get(c, (c, ''))
        parts = P(lang, 'categories', c + '.html')
        cards = [card(lang, a, parts) for a in items]
        body = ('<div class="hero"><h1>%s</h1><p>%s</p></div>'
                '<p class="meta">%s</p><div class="grid">%s</div>'
                % (esc(name), esc(desc), esc(L['cat_count'] % len(items)), "".join(cards)))
        page(lang, parts, name + ' | ' + L['site_title'], desc, body,
             url(parts, P(other, 'categories', c + '.html')))

    # ---- categories index ----
    parts = P(lang, 'categories', 'index.html')
    tiles = []
    for c, items in cats_present:
        name, desc = CAT_META[lang].get(c, (c, ''))
        tiles.append('<div class="cat-tile"><h2><a href="%s">%s</a></h2>'
                     '<p>%s</p><p class="meta">%s</p></div>'
                     % (c + '.html', esc(name), esc(desc), esc(L['tile_count'] % len(items))))
    page(lang, parts, L['cats_title'] + ' | ' + L['site_title'], L['cats_desc'],
         '<div class="hero"><h1>%s</h1><p>%s</p></div><div class="cat-grid">%s</div>'
         % (esc(L['cats_h1']), esc(L['cats_p']), "".join(tiles)),
         url(parts, P(other, 'categories', 'index.html')))

    # ---- home ----
    idx_sorted = sorted(idx, key=lambda a: a.get('published') or '', reverse=True)
    parts = P(lang, 'index.html')
    cards = [card(lang, a, parts) for a in idx_sorted]
    chips = ['<a class="active" href="index.html">%s</a>' % esc(L['all'])]
    for c, _ in cats_present:
        chips.append('<a href="categories/%s.html">%s</a>' % (c, esc(CAT_META[lang].get(c, (c, ''))[0])))
    home = ('<div class="filters">%s</div><div class="grid">%s</div>'
            % ("".join(chips), "".join(cards)))
    page(lang, parts, L['site_title'], L['site_desc'], home, url(parts, P(other, 'index.html')))

    # ---- search page ----
    parts = P(lang, 'search.html')
    search_data = [{'t': (a['title'] if lang == 'zh' else a.get('title_en') or a['title']),
                    's': ((a.get('summary') or '') if lang == 'zh' else (a.get('summary_en') or '')),
                    'c': a['categories'], 'd': a.get('published') or '',
                    'u': a['categories'][0] + '/' + a['slug'] + '.html'} for a in idx_sorted]
    txt = {'found': L['js_found'], 'hint': L['js_hint']}
    body = ('<div class="hero"><h1>%s</h1><p>%s</p></div>'
            '<input id="q" type="search" placeholder="%s">'
            '<p class="meta" id="count"></p><div id="results"></div>'
            '<script>const DATA=%s;window.__SEARCH_TXT__=%s;</script>'
            '<script>%s</script>'
            % (esc(L['search_h1']), esc(L['search_p']), esc(L['search_placeholder']),
               json.dumps(search_data, ensure_ascii=False), json.dumps(txt, ensure_ascii=False),
               SEARCH_JS))
    page(lang, parts, L['search_h1'] + ' | ' + L['site_title'], L['search_desc'], body,
         url(parts, P(other, 'search.html')))

    # ---- 404 ----
    parts = P(lang, '404.html')
    page(lang, parts, L['nf_h1'] + ' | ' + L['site_title'], '404',
         '<div class="hero"><h1>%s</h1><p>%s</p></div><p><a href="%s">%s</a></p>'
         % (esc(L['nf_h1']), esc(L['nf_p']), url(parts, P(lang, 'index.html'), True), esc(L['home'])),
         url(parts, P(other, '404.html'), True), absolute=True)


def main():
    idx_path = os.path.join(ROOT, 'index.json')
    if not os.path.exists(idx_path):
        idx_path = os.path.join(ROOT, 'data', 'index.json')
    idx = json.load(open(idx_path, encoding='utf-8'))
    os.makedirs(SITE, exist_ok=True)
    assets = os.path.join(SITE, 'assets')
    os.makedirs(assets, exist_ok=True)
    # remove stale hashed/unhashed stylesheets so only the current one is deployed
    for f in os.listdir(assets):
        if re.fullmatch(r'style(?:\.[0-9a-f]{12})?\.css', f) and f != CSS_NAME:
            os.remove(os.path.join(assets, f))
        if re.fullmatch(r'toc\.[0-9a-f]{12}\.js', f) and f != TOCJS_NAME:
            os.remove(os.path.join(assets, f))
    open(os.path.join(assets, CSS_NAME), 'w', encoding='utf-8').write(STYLE)
    open(os.path.join(assets, TOCJS_NAME), 'w', encoding='utf-8').write(TOC_JS)
    # media + markdown (copied unless SITE is the same directory as ROOT)
    if os.path.abspath(SITE) != os.path.abspath(ROOT):
        for d in ('media', 'articles', 'articles_en'):
            dst = os.path.join(SITE, d)
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(os.path.join(ROOT, d), dst)

    build_lang('zh', idx)
    build_lang('en', idx)

    open(os.path.join(SITE, '_redirects'), 'w').write(
        '/articles/*  /404.html  404\n'
        '/articles_en/*  /404.html  404\n'
        '/en/*  /en/404.html  404\n')
    open(os.path.join(SITE, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n')
    print('site built at', SITE, 'articles', len(idx), '(zh + en)')


if __name__ == '__main__':
    main()
