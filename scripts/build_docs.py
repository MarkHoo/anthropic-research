"""Render Chinese + English Markdown and metadata for every article."""
import json, os, re, sys, hashlib, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
from render import Renderer

CAT_ORDER = ["alignment", "economics", "frontier-red-team", "interpretability",
             "societal-impacts", "engineering", "science"]
CAT_ZH = {
    "alignment": "对齐", "economics": "经济学", "frontier-red-team": "前沿红队",
    "interpretability": "可解释性", "societal-impacts": "社会影响",
    "engineering": "工程", "science": "科学",
}
CAT_EN = {
    "alignment": "Alignment", "economics": "Economics", "frontier-red-team": "Frontier Red Team",
    "interpretability": "Interpretability", "societal-impacts": "Societal Impacts",
    "engineering": "Engineering", "science": "Science", "uncategorized": "Uncategorized",
}

LABELS = {
    'zh': {'summary': '摘要', 'source': '原文', 'notes': '注释', 'ack': '致谢', 'cite': '引用',
           'published': '发布时间', 'cats': '分类', 'sep': ' ｜ ', 'joiner': '、', 'colon': '：', 'summary_fmt': '**%s：** %s'},
    'en': {'summary': 'Summary', 'source': 'Source', 'notes': 'Notes', 'ack': 'Acknowledgements',
           'cite': 'Citation', 'published': 'Published', 'cats': 'Categories', 'sep': ' | ',
           'joiner': ', ', 'colon': ': ', 'summary_fmt': '**%s:** %s'},
}


def render_doc(d, R, lang, zh_map, segs):
    """Return (markdown, title, summary, body_md) for one article in one language.

    `zh_map` is the translation cache for zh, or {} for en (falls back to source text).
    """
    L = LABELS[lang]
    cats = d['categories'] or ['uncategorized']
    cats_sorted = sorted(cats, key=lambda c: CAT_ORDER.index(c) if c in CAT_ORDER else 99)
    cat_names = (CAT_ZH if lang == 'zh' else CAT_EN)
    slug = d['slug'] or d['key']
    title = H.unescape(R.seg(d['title'], segs)) or slug
    summary = H.unescape(R.seg(d['summary'], segs)) if d.get('summary') else ''
    body_md = R.render_flow(d['body'], segs)
    fn_md = R.render_flow(d['footnotes'], segs) if d.get('footnotes') else ''
    ack_md = R.render_flow(d['ack'], segs) if d.get('ack') else ''

    parts = ['---']
    parts.append('title: %s' % json.dumps(title, ensure_ascii=False))
    parts.append('lang: %s' % lang)
    parts.append('source: %s' % json.dumps(d['source']))
    parts.append('published: %s' % (d.get('publishedOn') or ''))
    parts.append('updated: %s' % (d.get('updatedAt') or ''))
    parts.append('categories: [%s]' % ", ".join(json.dumps(c) for c in cats_sorted))
    parts.append('tags: [%s]' % ", ".join(json.dumps(t) for t in d.get('tags') or []))
    parts.append('---')
    parts.append('')
    parts.append('# %s' % title)
    parts.append('')
    meta = []
    if d.get('publishedOn'):
        meta.append('%s%s%s' % (L['published'], L['colon'], d['publishedOn']))
    meta.append('%s%s%s' % (L['cats'], L['colon'], L['joiner'].join(cat_names.get(c, c) for c in cats_sorted)))
    parts.append('> ' + L['sep'].join(meta))
    parts.append('')
    if summary:
        parts.append(L['summary_fmt'] % (L['summary'], summary))
        parts.append('')
    parts.append('> %s%s[%s](%s)' % (L['source'], L['colon'], d['source'], d['source']))
    parts.append('')
    if body_md:
        parts.append(body_md)
    if fn_md:
        parts.extend(['---', '', '## %s' % L['notes'], '', fn_md])
    if ack_md:
        parts.extend(['---', '', '## %s' % L['ack'], '', ack_md])
    if d.get('citation'):
        parts.extend(['', '## %s' % L['cite'], ''])
        for c in d['citation']:
            parts.append('```\n%s\n```' % c)
    md = "\n".join(parts).strip() + "\n"
    return md, title, summary, body_md


def main():
    w = json.load(open(os.path.join(DATA, 'work.json')))
    zh = json.load(open(os.path.join(DATA, 'zh_segments.json')))
    manifest = json.load(open(os.path.join(DATA, 'media_manifest.json')))
    segs = w['segments']
    docs = w['docs']
    outdir = sys.argv[1] if len(sys.argv) > 1 else ROOT
    R_zh = Renderer(zh, manifest, '../../media/', None, lang='zh')
    R_en = Renderer({}, manifest, '../../media/', None, lang='en')
    index = []
    for key, d in docs.items():
        cats = d['categories'] or ['uncategorized']
        cats_sorted = sorted(cats, key=lambda c: CAT_ORDER.index(c) if c in CAT_ORDER else 99)
        prim = cats_sorted[0]
        slug = d['slug'] or key

        md_zh, title_zh, sum_zh, body_zh = render_doc(d, R_zh, 'zh', zh, segs)
        md_en, title_en, sum_en, body_en = render_doc(d, R_en, 'en', {}, segs)

        for lang, md in (('zh', md_zh), ('en', md_en)):
            root = 'articles' if lang == 'zh' else 'articles_en'
            fpath = os.path.join(outdir, root, prim, slug + '.md')
            os.makedirs(os.path.dirname(fpath), exist_ok=True)
            open(fpath, 'w', encoding='utf-8').write(md)

        index.append({
            'key': key, 'slug': slug,
            'title': title_zh, 'summary': sum_zh,
            'title_en': title_en, 'summary_en': sum_en,
            'categories': cats_sorted, 'published': d.get('publishedOn'),
            'updated': d.get('updatedAt'),
            'source': d['source'],
            'md': 'articles/%s/%s.md' % (prim, slug),
            'md_en': 'articles_en/%s/%s.md' % (prim, slug),
            'hero': None,
            'readingTime': max(1, round(len(body_zh) / 500)),
            'words': len(body_zh),
            'readingTime_en': max(1, round(len(body_en.split()) / 220)),
            'words_en': len(body_en.split()),
        })
    idir = os.path.join(outdir, 'data')
    os.makedirs(idir, exist_ok=True)
    json.dump(index, open(os.path.join(idir, 'index.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('wrote', len(index), 'markdown files (zh + en)')


if __name__ == '__main__':
    main()
