"""人工重译工作流辅助脚本（不调用任何翻译接口）。

用法：
  python scripts/zh_workflow.py export <批次名> <slug1> [slug2 ...]
      从 data/work.json 导出指定文章的英文段落到 _work/<批次名>_source.json
  python scripts/zh_workflow.py status
      统计已人工翻译段落 / 总段落 / 剩余
  python scripts/zh_workflow.py merge <批次名>
      把 _work/<批次名>_zh.json 合并进 data/zh_segments.json，并更新进度

译文完全由人工（LLM 自身）产出，写入 _work/<批次名>_zh.json：
  {"<sid>": "中文译文", ...}
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
WORK = os.path.join(ROOT, "_work")
ZH = os.path.join(DATA, "zh_segments.json")
STATE = os.path.join(DATA, "translation_state.json")


def load(p, default=None):
    if not os.path.exists(p):
        return default
    return json.load(open(p, encoding="utf-8"))


def dump(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def walk(flow, segs, ss):
    for n in flow or []:
        for kk in ("sid", "attr", "title", "caption_text", "cta_text", "subtitle", "xlabel", "ylabel"):
            if n.get(kk) in segs:
                ss.append(n[kk])
        for kk in ("caption", "series", "footnote"):
            v = n.get(kk)
            if isinstance(v, list):
                ss.extend(x for x in v if x in segs)
        for kk in ("tabs", "items"):
            for it in n.get(kk) or []:
                for k2 in ("title", "summary", "sid"):
                    if it.get(k2) in segs:
                        ss.append(it[k2])
                if it.get("flow"):
                    walk(it["flow"], segs, ss)
        if n.get("flow"):
            walk(n["flow"], segs, ss)


def article_sids(d, segs):
    ss = [d.get("title"), d.get("summary")]
    walk(d.get("body"), segs, ss)
    walk(d.get("footnotes"), segs, ss)
    walk(d.get("ack"), segs, ss)
    seen = []
    for x in ss:
        if x in segs and x not in seen:
            seen.append(x)
    return seen


def cmd_export(name, slugs):
    w = load(os.path.join(DATA, "work.json"))
    segs, docs = w["segments"], w["docs"]
    bym = {}
    for k, d in docs.items():
        bym[d["slug"]] = k
        bym[k] = k
    out = {}
    missing = []
    for s in slugs:
        k = bym.get(s)
        if not k:
            missing.append(s)
            continue
        d = docs[k]
        ids = article_sids(d, segs)
        out[s] = [{"id": x, "en": segs[x]["h"]} for x in ids]
    dump(os.path.join(WORK, name + "_source.json"), out)
    print("exported:", len(out), "articles,", sum(len(v) for v in out.values()), "segments")
    for m in missing:
        print("MISSING:", m)
    for s, v in out.items():
        print(" ", len(v), s)


def cmd_status():
    w = load(os.path.join(DATA, "work.json"))
    zh = load(ZH, {})
    total = len(w["segments"])
    done = sum(1 for k in zh if k in w["segments"])
    st = load(STATE, {})
    print("segments total:", total)
    print("human translated:", done)
    print("remaining:", total - done)
    print("progress: %.1f%%" % (100.0 * done / total))
    print("batches:", st.get("batches", []))


def cmd_merge(name):
    zh = load(ZH, {})
    batch = load(os.path.join(WORK, name + "_zh.json"))
    if batch is None:
        print("missing", name + "_zh.json")
        return
    added = 0
    for k, v in batch.items():
        if v and v.strip() and k not in zh:
            zh[k] = v.strip()
            added += 1
    dump(ZH, zh)
    st = load(STATE, {"batches": [], "done_slugs": []})
    if name not in st.get("batches", []):
        st.setdefault("batches", []).append(name)
    dump(STATE, st)
    print("merged", added, "new translations; total", len(zh))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "export":
        cmd_export(sys.argv[2], sys.argv[3:])
    elif cmd == "status":
        cmd_status()
    elif cmd == "merge":
        cmd_merge(sys.argv[2])
    else:
        print(__doc__)
