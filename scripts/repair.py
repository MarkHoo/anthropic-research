"""校验人工译文 + 统一术语（不调用任何翻译接口）。

本项目禁止第三方翻译。本脚本只做两件事：
  1. 检查现有译文的内联 HTML 标签与 ⟦Cn⟧ 占位符是否与英文原文匹配；
  2. 应用术语表统一专有名词（Claude / Anthropic / LLM 等）。

注意：缺失译文的段落不会被自动翻译，也不会被视为错误——它们由
scripts/zh_workflow.py 的人工翻译流程补齐，渲染时会回退英文原文。
"""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
TOKEN_RE = re.compile(r"⟦C(\d+)⟧")
TAGS = ("b", "i", "u", "sup", "a")


def oc(s, t):
    return len(re.findall(r"<%s(?:\s[^>]*)?>" % t, s))


def cc(s, t):
    return len(re.findall(r"</%s\s*>" % t, s))


def valid(src, out):
    if "无法提供译文" in out:
        return False
    if not out:
        # 原文本身为空或纯空白时，保留空译文是合法的
        return not src.strip()
    # 只允许保留原文已有的实体，禁止译文新增
    if out.count("&lt;") > src.count("&lt;") or out.count("&gt;") > src.count("&gt;"):
        return False
    for t in TAGS:
        if oc(src, t) != cc(src, t):
            continue
        if oc(out, t) != cc(out, t):
            return False
    if set(TOKEN_RE.findall(src)) != set(TOKEN_RE.findall(out)):
        return False
    for t in set(TOKEN_RE.findall(src)):
        if out.count("⟦C%s⟧" % t) < src.count("⟦C%s⟧" % t):
            return False
    return True


# ---------- terminology glossary ----------

GLOSSARY_CTX = [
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

# machine-translation residue that must never survive
BANNED = [
    re.compile(r"代理错位"), re.compile(r"主体错位"),
    re.compile(r"特工(?=模型|角色)"),
]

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
    w = json.load(open(os.path.join(DATA, 'work.json'), encoding='utf-8'))
    segs = w['segments']
    zh = json.load(open(os.path.join(DATA, 'zh_segments.json'), encoding='utf-8'))
    # only validate segments that actually have a translation
    translated = {k: v for k, v in zh.items() if k in segs}
    bad = [k for k, v in translated.items() if not valid(segs[k]['h'], v)]
    print('translated segments:', len(translated))
    print('invalid translated segments:', len(bad), bad[:10])
    banned_hits = [k for k, v in translated.items() if any(p.search(v) for p in BANNED)]
    print('machine-translation residue:', len(banned_hits), banned_hits[:10])
    # glossary
    n_changed = 0
    for k in list(zh):
        s = segs.get(k, {}).get('h', '')
        new = apply_glossary(s, zh[k])
        if new != zh[k]:
            n_changed += 1
            zh[k] = new
    print('glossary touched', n_changed)
    json.dump(zh, open(os.path.join(DATA, 'zh_segments.json'), 'w', encoding='utf-8'), ensure_ascii=False)


if __name__ == '__main__':
    main()
