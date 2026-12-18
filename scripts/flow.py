"""Build a normalized flow (list of nodes) from an Anthropic Sanity article AST.

Every translatable text is registered as a *segment* in `Store`, holding an
inline-HTML string with:
  * inline tags  <b> <i> <u> <sup> <a href>
  * code tokens  ⟦C0⟧  (restored to `code` after translation)
"""
import re, html as H

CODE_RE = re.compile(r"⟦C(\d+)⟧")


class Store:
    def __init__(self):
        self.segments = {}   # sid -> {"h": str, "codes": [str]}
        self._index = {}
        self._n = 0

    def add(self, h, codes=None):
        codes = codes or []
        key = (h, tuple(codes))
        if key in self._index:
            return self._index[key]
        sid = "s%d" % self._n
        self._n += 1
        self._index[key] = sid
        self.segments[sid] = {"h": h, "codes": codes}
        return sid


def esc(s):
    return H.escape(s, quote=False)


def inline(children, markdefs, store):
    """Render Sanity spans into inline HTML + code list."""
    defs = {d["_key"]: d for d in (markdefs or [])}
    out, codes = [], []

    def wrap(txt, marks):
        # apply marks inner->outer
        for m in marks:
            if m == "em":
                txt = "<i>%s</i>" % txt
            elif m == "strong":
                txt = "<b>%s</b>" % txt
            elif m == "underline":
                txt = "<u>%s</u>" % txt
            elif m in ("sup", "footnoteSup"):
                txt = "<sup>%s</sup>" % txt
            elif m == "code":
                pass
            else:
                d = defs.get(m)
                if not d:
                    continue
                t = d.get("_type")
                href = None
                if t == "link":
                    href = d.get("href")
                elif t == "internalLink":
                    href = (d.get("fileAsset") or {}).get("url") or d.get("href")
                if href:
                    txt = '<a href="%s">%s</a>' % (H.escape(href, quote=True), txt)
        return txt

    for c in children or []:
        txt = c.get("text") or ""
        marks = list(c.get("marks") or [])
        if "code" in marks:
            idx = len(codes)
            codes.append(txt)
            out.append("⟦C%d⟧" % idx)
            marks = [m for m in marks if m != "code"]
            if marks:
                # wrap a token: keep token outside markup (safe for translation)
                out[-1] = wrap(out[-1], marks)
            continue
        out.append(wrap(esc(txt), marks))
    return "".join(out), codes


def block_text(block, store):
    """Block -> (segment_id)."""
    h, codes = inline(block.get("children"), block.get("markDefs"), store)
    return store.add(h, codes)


def blocks_to_flow(blocks, store):
    """Convert a list of Sanity blocks into flow nodes."""
    flow = []
    for b in blocks or []:
        t = b.get("_type")
        if t == "block":
            style = b.get("style") or "normal"
            li = b.get("listItem")
            level = b.get("level") or 1
            sid = block_text(b, store)
            if li:
                flow.append({"t": "li", "sid": sid, "ordered": li == "number", "level": level})
            elif style == "h2":
                flow.append({"t": "h2", "sid": sid})
            elif style == "h3":
                flow.append({"t": "h3", "sid": sid})
            elif style == "h4":
                flow.append({"t": "h4", "sid": sid})
            elif style == "blockquote":
                flow.append({"t": "quote", "sid": sid})
            elif style == "footnote":
                flow.append({"t": "byline", "sid": sid})
            else:
                flow.append({"t": "p", "sid": sid})
        elif t == "image":
            flow.append({"t": "image", "url": b.get("url"),
                         "caption": cap_segments(b.get("caption"), store),
                         "label": b.get("captionLabel"),
                         "alt": b.get("description") or "",
                         "w": b.get("width"), "h": b.get("height")})
        elif t == "video":
            url = b.get("url") or ((b.get("file") or {}).get("asset") or {}).get("url")
            flow.append({"t": "video", "url": url, "embed": b.get("embedUrl"),
                         "thumb": (b.get("thumbnail") or {}).get("url"),
                         "thumb_alt": (b.get("thumbnail") or {}).get("description") or "",
                         "autoplay": b.get("autoplay"), "loop": b.get("loop"),
                         "caption": cap_segments(b.get("caption"), store)})
        elif t == "videoEmbed":
            flow.append({"t": "video", "url": None, "embed": b.get("url"), "thumb": None,
                         "caption": cap_segments(b.get("caption"), store)})
        elif t == "codeBlock":
            flow.append({"t": "code", "code": b.get("code") or "", "lang": b.get("language") or "",
                         "caption": cap_segments(b.get("caption") if isinstance(b.get("caption"), list) else None, store),
                         "caption_text": store.add(esc(b["captionText"]), []) if isinstance(b.get("captionText"), str) and b.get("captionText") else None})
        elif t == "table":
            rows = []
            for r in b.get("rows") or []:
                cells = []
                for c in r.get("cells") or []:
                    sids = []
                    for blk in c.get("content") or []:
                        if blk.get("_type") == "block":
                            sids.append(block_text(blk, store))
                    cells.append(sids)
                rows.append(cells)
            flow.append({"t": "table", "rows": rows,
                         "title": store.add(esc(b["title"]), []) if b.get("title") else None,
                         "caption": cap_segments(b.get("caption"), store)})
        elif t == "artifactEmbed":
            img = b.get("mobileFallbackImage") or {}
            flow.append({"t": "artifact", "artifact": b.get("artifactUrl") or (b.get("hostedArtifact") or {}).get("url"),
                         "url": img.get("url"), "alt": img.get("description") or "",
                         "w": img.get("width"), "h": img.get("height"),
                         "caption": cap_segments(b.get("caption"), store),
                         "label": b.get("captionLabel")})
        elif t == "mediaCarousel":
            items = []
            for it in b.get("items") or []:
                m = it.get("media") or {}
                im = m.get("image") or {}
                v = m.get("video") or {}
                items.append({"title": store.add(esc(it.get("tabTitle") or ""), []) if it.get("tabTitle") else None,
                              "image": im.get("url"), "alt": im.get("description") or "",
                              "video": v.get("url"), "thumb": (v.get("thumbnail") or {}).get("url"),
                              "caption": cap_segments(im.get("caption") if isinstance(im.get("caption"), list) else None, store)})
            flow.append({"t": "carousel", "items": items})
        elif t == "spotlight":
            flow.append({"t": "spotlight", "sid": store.add(esc(b.get("quote") or ""), []),
                         "attr": store.add(esc(b.get("attribution") or b.get("author") or ""), []) if (b.get("attribution") or b.get("author")) else None})
        elif t == "tabbedSection":
            tabs = []
            for tb in b.get("tabs") or []:
                tabs.append({"title": store.add(esc(tb.get("title") or ""), []),
                             "flow": blocks_to_flow(tb.get("body"), store)})
            flow.append({"t": "tabs", "tabs": tabs})
        elif t == "expandableSection":
            flow.append({"t": "expandable", "title": store.add(esc(b.get("title") or ""), []),
                         "flow": blocks_to_flow(b.get("body"), store)})
        elif t == "accordionList":
            items = []
            for it in b.get("items") or []:
                items.append({"title": store.add(esc(it.get("title") or ""), []),
                              "flow": blocks_to_flow(it.get("content"), store)})
            flow.append({"t": "accordion", "items": items})
        elif t == "latestUpdates":
            ups = []
            for u in b.get("updates") or []:
                ups.append({"title": store.add(esc(u.get("title") or ""), []),
                            "date": u.get("date"),
                            "summary": store.add(esc(u.get("summary") or ""), []) if u.get("summary") else None})
            flow.append({"t": "updates", "items": ups})
        elif t == "toutCallout":
            flow.append({"t": "callout",
                         "title": store.add(esc(b.get("title") or ""), []) if b.get("title") else None,
                         "summary": store.add(esc(b.get("summary") or ""), []) if b.get("summary") else None,
                         "cta": (b.get("cta") or {}).get("url"),
                         "cta_text": store.add(esc((b.get("cta") or {}).get("text") or ""), []) if (b.get("cta") or {}).get("text") else None})
        elif t == "hubspotFormSection":
            form = b.get("form") or {}
            flow.append({"t": "form", "title": store.add(esc(b.get("title") or ""), []) if b.get("title") else None,
                         "flow": blocks_to_flow(form.get("body"), store)})
        elif t == "chart":
            flow.append({"t": "chart",
                         "title": store.add(esc(b.get("title") or ""), []) if b.get("title") else None,
                         "subtitle": store.add(esc(b.get("subtitle") or ""), []) if b.get("subtitle") else None,
                         "xlabel": store.add(esc((b.get("xAxis") or {}).get("label") or ""), []) if (b.get("xAxis") or {}).get("label") else None,
                         "ylabel": store.add(esc((b.get("yAxis") or {}).get("label") or ""), []) if (b.get("yAxis") or {}).get("label") else None,
                         "series": [store.add(esc(s.get("name") or ""), []) for s in b.get("series") or [] if s.get("name")],
                         "footnote": cap_segments(b.get("footnote"), store)})
        elif t == "horizontalRule":
            flow.append({"t": "hr"})
        elif t in ("flyoutLink",):
            pass
        else:
            # unknown block: keep it visible in logs
            flow.append({"t": "unknown", "kind": t})
    return flow


def cap_segments(cap, store):
    """Caption: list of blocks -> list of segment ids."""
    if not cap:
        return []
    if isinstance(cap, str):
        return [store.add(esc(cap), [])]
    out = []
    for b in cap:
        if isinstance(b, dict) and b.get("_type") == "block":
            out.append(block_text(b, store))
    return out
