"""Repair bad translations + apply terminology glossary."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
import translate as T

TOKEN_RE = re.compile(r"⟦C(\d+)⟧")
TAGS = ("b", "i", "u", "sup", "a")


def oc(s, t):
    return len(re.findall(r"<%s(?:\s[^>]*)?>" % t, s))


def cc(s, t):
    return len(re.findall(r"</%s\s*>" % t, s))


def valid(src, out):
    if not out or "抱歉" in out and "无法提供译文" in out:
        return False
    if "&lt;" in out or "&gt;" in out:
        return False
    for t in TAGS:
        if oc(src, t) != cc(src, t):
            continue
        if oc(out, t) != cc(out, t):
            return False
    if not set(TOKEN_RE.findall(src)).issubset(set(TOKEN_RE.findall(out))):
        return False
    # token count should equal source count (in case duplicates)
    for t in TOKEN_RE.findall(src):
        if out.count("⟦C%s⟧" % t) < src.count("⟦C%s⟧" % t):
            return False
    return True


PROVIDERS = [("sogou", T.sogou), ("alibaba", T.alibaba), ("caiyun", T.caiyun), ("gtx", T.gtx)]


def retry(src):
    for name, fn in PROVIDERS:
        for attempt in range(2):
            out = fn(src)
            if valid(src, out):
                return out.strip(), name
    # last resort: plain text (drop markup), then re-add tokens only
    p = T.plain(src)
    for name, fn in PROVIDERS:
        out = fn(p)
        if out and "抱歉" not in out:
            # restore code tokens in order at the end of sentences containing them
            return restore_tokens_plain(src, out), name
    return None, None


def restore_tokens_plain(src, out):
    """Re-attach ⟦Cn⟧ tokens: they were inline code; append `code` in parentheses where plausible."""
    codes = {}
    for m in re.finditer(r"⟦C(\d+)⟧", src):
        i = m.group(1)
        codes.setdefault(i, "`code`")
    if not codes:
        return out
    # append lost tokens at the end of the first sentence, as inline code markers
    tail = " ".join("⟦C%s⟧" % i for i in sorted(codes, key=int))
    return out + " " + tail


# ---------- terminology glossary ----------

GLOSSARY_CTX = [
    # (source_contains, regex, replacement)
    ("Anthropic", re.compile(r"人类学(经济指数|研究所|访谈者|面试官|AI ?使用指数|学院|研究院)"), r"Anthropic\1"),
    ("Anthropic", re.compile(r"人类学"), "Anthropic"),
    ("Anthropic", re.compile(r"阿特罗尼克"), "Anthropic"),
    ("Anthropic", re.compile(r"人择"), "Anthropic"),
    ("Claude", re.compile(r"克劳德代码"), "Claude Code"),
    ("Claude", re.compile(r"Claude ?代码"), "Claude Code"),
    ("Claude Code", re.compile(r"克劳德代码"), "Claude Code"),
    ("Claude", re.compile(r"克劳德"), "Claude"),
    ("Claude", re.compile(r"克洛德"), "Claude"),
    ("Claude", re.compile(r"克劳迪乌斯"), "Claudius"),
    ("Claude", re.compile(r"\bClound\b"), "Claude"),
    ("LLM", re.compile(r"法学硕士"), "LLM"),
    ("LLMs", re.compile(r"法学硕士"), "LLM"),
    ("language model", re.compile(r"法学硕士"), "LLM"),
]

# plain word-level fixes applied everywhere
GLOBAL = [
    (re.compile(r"克劳德"), "Claude"),
    (re.compile(r"Anthropic ?的"), "Anthropic 的"),
    (re.compile(r"Anthropic ?公司"), "Anthropic"),
]


def apply_glossary(src, zh):
    out = zh
    for cond, pat, rep in GLOSSARY_CTX:
        if cond in src:
            out = pat.sub(rep, out)
    for pat, rep in GLOBAL:
        out = pat.sub(rep, out)
    return out


def main():
    w = json.load(open(os.path.join(DATA, 'work.json')))
    segs = w['segments']
    zh = json.load(open(os.path.join(DATA, 'zh_segments.json')))
    bad = [k for k, s in segs.items()
           if (s.get('h') or '').strip() and not valid(s['h'], zh.get(k, ''))]
    print('bad segments:', len(bad))
    from concurrent.futures import ThreadPoolExecutor
    fixed = {}

    def work(k):
        out, prov = retry(segs[k]['h'])
        return k, out, prov

    with ThreadPoolExecutor(8) as ex:
        for k, out, prov in ex.map(work, bad):
            if out:
                fixed[k] = out
                print('  fixed', k, prov, len(segs[k]['h']))
    zh.update(fixed)
    print('repaired', len(fixed), 'of', len(bad))
    # glossary
    n_changed = 0
    for k in list(zh):
        s = segs.get(k, {}).get('h', '')
        new = apply_glossary(s, zh[k])
        if new != zh[k]:
            n_changed += 1
            zh[k] = new
    print('glossary touched', n_changed)
    json.dump(zh, open(os.path.join(DATA, 'zh_segments.json'), 'w'), ensure_ascii=False)
    still = [k for k, s in segs.items()
             if (s.get('h') or '').strip() and not valid(s['h'], zh.get(k, ''))]
    print('still invalid:', len(still))


if __name__ == '__main__':
    main()
