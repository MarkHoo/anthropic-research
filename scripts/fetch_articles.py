#!/usr/bin/env python3
"""Scrape the 7 Anthropic research category pages + every article page.

Steps
  1. fetch sitemap.xml -> candidate /research, /engineering, /science URLs
  2. fetch each page, pull the embedded Next.js flight payload
  3. store the raw Sanity article object of every article page  -> data/articles_raw.json
"""
import concurrent.futures as cf
import json
import os
import re
import sys

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
CACHE = os.path.join(DATA, 'html')
HOST = 'https://www.anthropic.com'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
CATEGORY_PAGES = [
    '/research/team/alignment', '/research/team/economics',
    '/research/team/frontier-red-team', '/research/team/interpretability',
    '/research/team/societal-impacts', '/engineering', '/science',
]
S = requests.Session()
S.headers.update({'User-Agent': UA})


def flight_text(html):
    """Concatenate the RSC flight payload of a Next.js page."""
    parts = re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html, re.S)
    return ''.join(json.loads(p) for p in parts)


def find_json_obj(text, key):
    """Return the JSON object that starts right after `key` (balanced-brace scan)."""
    i = text.find(key)
    if i < 0:
        return None
    j = text.find('{', i)
    if j < 0:
        return None
    depth, in_str, esc = 0, False, False
    for k in range(j, len(text)):
        c = text[k]
        if in_str:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                in_str = False
        else:
            if c == '"':
                in_str = True
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[j:k + 1])
                    except Exception:
                        return None
    return None


def slugify(path):
    return re.sub(r'[^a-zA-Z0-9]+', '_', path).strip('_')


def get(path):
    fn = os.path.join(CACHE, slugify(path) + '.html')
    if os.path.exists(fn) and os.path.getsize(fn) > 20000:
        return open(fn, encoding='utf-8').read()
    r = S.get(HOST + path, timeout=45)
    r.raise_for_status()
    open(fn, 'w', encoding='utf-8').write(r.text)
    return r.text


def main():
    os.makedirs(CACHE, exist_ok=True)
    sitemap = S.get(HOST + '/sitemap.xml', timeout=45).text
    locs = re.findall(r'<loc>(.*?)</loc>', sitemap)
    paths = [u[len(HOST):] for u in locs
             if u[len(HOST):].startswith(('/research/', '/engineering', '/science'))]
    paths = sorted(set(paths) | set(CATEGORY_PAGES))
    print('pages:', len(paths))

    def one(p):
        try:
            return p, get(p)
        except Exception as e:
            print('FAIL', p, e)
            return p, ''

    with cf.ThreadPoolExecutor(6) as ex:
        pages = dict(ex.map(one, paths))

    raw = {}
    for p, html in pages.items():
        if not html:
            continue
        art = find_json_obj(flight_text(html), '{"article":{')
        if art and art.get('article', {}).get('slug') and art['article'].get('title'):
            raw[slugify(p)] = art['article']
    json.dump(raw, open(os.path.join(DATA, 'articles_raw.json'), 'w'), ensure_ascii=False)
    print('articles:', len(raw))


if __name__ == '__main__':
    main()
