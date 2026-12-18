"""Translate inline-HTML segments to Chinese.

Providers (auto-fallback, per request):
  1. Google gtx endpoint (best quality) — may be rate limited
  2. sogou via `translators` (keeps inline HTML + ⟦Cn⟧ tokens)
  3. alibaba / caiyun
"""
import json, re, time, random, threading, sys, os
import requests

SEP = "\n§§\n"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
MAX_CHUNK = 950          # provider-safe payload size (chars of English source)

_tls = threading.local()
_state = threading.local()


def _sess():
    s = getattr(_tls, "s", None)
    if s is None:
        s = requests.Session()
        s.headers.update({"User-Agent": UA})
        _tls.s = s
    return s


# ---------------- providers ----------------

def gtx(q):
    try:
        r = _sess().post(
            "https://translate.googleapis.com/translate_a/single",
            data={"client": "gtx", "sl": "en", "tl": "zh-CN", "dt": "t", "q": q},
            timeout=45, allow_redirects=False,
        )
        if r.status_code == 200:
            data = r.json()
            return "".join(x[0] for x in data[0] if x and x[0])
    except Exception:
        pass
    return None


def _ts():
    mod = getattr(_state, "ts", None)
    if mod is None:
        import translators
        mod = translators
        _state.ts = mod
    return mod


def sogou(q):
    try:
        return _ts().translate_text(q, translator="sogou", from_language="en", to_language="zh")
    except Exception:
        return None


def alibaba(q):
    try:
        return _ts().translate_text(q, translator="alibaba", from_language="en", to_language="zh")
    except Exception:
        return None


def caiyun(q):
    try:
        return _ts().translate_text(q, translator="caiyun", from_language="en", to_language="zh")
    except Exception:
        return None


PROVIDERS = [("gtx", gtx), ("sogou", sogou), ("alibaba", alibaba), ("caiyun", caiyun)]
BROKEN = {}   # provider name -> False if it stayed broken


def call(q):
    """Translate string q with provider fallback. Returns (text, provider)."""
    for name, fn in PROVIDERS:
        if BROKEN.get(name) is False:
            continue
        out = fn(q)
        if out:
            return out, name
    return None, None


# ---------------- html / token validation ----------------

TOKEN_RE = re.compile(r"⟦C(\d+)⟧")
TAGS = ("b", "i", "u", "sup", "a")


def open_count(s, tag):
    return len(re.findall(r"<%s(?:\s[^>]*)?>" % tag, s))


def close_count(s, tag):
    return len(re.findall(r"</%s\s*>" % tag, s))


def html_ok(src, out):
    if not out:
        return False
    for tag in TAGS:
        if open_count(src, tag) != close_count(src, tag):
            continue   # unbalanced in src, skip check
        if open_count(out, tag) != close_count(out, tag):
            return False
    if not set(TOKEN_RE.findall(src)).issubset(set(TOKEN_RE.findall(out))):
        return False
    return True


def plain(q):
    q = re.sub(r"<(/?)(b|i|u|sup|a)(\s[^>]*)?>", r"", q)
    q = TOKEN_RE.sub("", q)
    return q


# ---------------- chunked translate ----------------

SENT_SPLIT = re.compile(r"(?<=[.!?;:])\s+(?=[A-Z\[<\"“(]|\d)")


def split_long(h, limit=MAX_CHUNK):
    if len(h) <= limit:
        return [h]
    parts = SENT_SPLIT.split(h)
    out, buf = [], ""
    for p in parts:
        if len(buf) + len(p) + 1 <= limit or not buf:
            buf = (buf + " " + p).strip() if buf else p
            continue
        out.append(buf)
        buf = p
    if buf:
        out.append(buf)
    # hard-split remaining oversized pieces
    final = []
    for p in out:
        while len(p) > limit:
            cut = p.rfind(" ", 0, limit)
            if cut < limit * 0.4:
                cut = limit
            final.append(p[:cut].strip())
            p = p[cut:].strip()
        if p:
            final.append(p)
    return final


def translate_one(h):
    """Translate one segment (may be long). Returns (text, ok)."""
    chunks = split_long(h)
    outs = []
    all_ok = True
    for c in chunks:
        out, prov = call(c)
        if out is None:
            outs.append(c)
            all_ok = False
            continue
        if html_ok(c, out):
            outs.append(out.strip())
        else:
            out2, prov = call(plain(c))
            outs.append((out2 or c).strip())
            all_ok = all_ok and bool(out2)
    joiner = "" if any(re.search(r"<a\s[^>]*>$", c) for c in chunks[:-1]) else " "
    return joiner.join(outs).strip(), all_ok


def translate_group(items):
    """items: list of (sid, h) whose combined length <= MAX_CHUNK.
    Returns dict sid -> text."""
    res = {}
    if not items:
        return res
    if len(items) == 1:
        sid, h = items[0]
        res[sid], _ = translate_one(h)
        return res
    payload = SEP.join(h for _, h in items)
    out, prov = call(payload)
    parts = re.split(r"\s*§§\s*", out) if out else None
    if parts and len(parts) == len(items):
        ok = True
        for (sid, h), t in zip(items, parts):
            t = t.strip()
            if not html_ok(h, t):
                ok = False
                break
        if ok:
            for (sid, h), t in zip(items, parts):
                res[sid] = t.strip()
            return res
    # fallback: individually
    for sid, h in items:
        res[sid], _ = translate_one(h)
    return res


def run(segments, out_path, workers=12):
    existing = {}
    if os.path.exists(out_path):
        try:
            existing = json.load(open(out_path))
        except Exception:
            existing = {}
    todo = [(sid, s["h"]) for sid, s in segments.items() if sid not in existing and (s.get("h") or "").strip()]
    print("translate: %d total, %d cached, %d todo" % (len(segments), len(existing), len(todo)), flush=True)
    if not todo:
        return existing
    # group into payloads
    groups, cur, size = [], [], 0
    for sid, h in todo:
        L = len(h)
        if L > MAX_CHUNK:
            groups.append([(sid, h)])
            continue
        if size + L + 4 > MAX_CHUNK and cur:
            groups.append(cur)
            cur, size = [], 0
        cur.append((sid, h))
        size += L + 4
    if cur:
        groups.append(cur)
    print("groups:", len(groups), flush=True)
    from concurrent.futures import ThreadPoolExecutor
    done = 0
    with ThreadPoolExecutor(workers) as ex:
        for r in ex.map(translate_group, groups):
            existing.update(r)
            done += 1
            if done % 50 == 0:
                print("  %d/%d" % (done, len(groups)), flush=True)
                tmp = out_path + ".tmp"
                json.dump(existing, open(tmp, "w"), ensure_ascii=False)
                os.replace(tmp, out_path)
    json.dump(existing, open(out_path, "w"), ensure_ascii=False)
    print("translate done: %d segments" % len(existing), flush=True)
    return existing
