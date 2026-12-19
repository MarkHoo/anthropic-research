"""Render a document's flow into Chinese or English Markdown."""
import json, re, os

CODE_RE = re.compile(r"⟦C(\d+)⟧")
TOKEN_TXT_RE = re.compile(r"⟦C\d+⟧")


STRINGS = {
    "zh": {"label_sep": "：", "video": "视频", "figure": "交互式图表：", "attr": "—— ",
           "date_paren": "（%s）", "cta": "了解更多", "legend": "图例：", "item_sep": "；",
           "axes": "坐标轴：X = %s，Y = %s"},
    "en": {"label_sep": ": ", "video": "Video", "figure": "Interactive figure: ", "attr": "— ",
           "date_paren": " (%s)", "cta": "Learn more", "legend": "Legend: ", "item_sep": "; ",
           "axes": "Axes: X = %s, Y = %s"},
}


class Renderer:
    def __init__(self, zh, manifest, media_rel, docs, lang="zh"):
        self.lang = lang
        self.S = STRINGS[lang]
        self.zh = zh
        self.manifest = manifest
        self.media_rel = media_rel   # relative prefix from md file to media dir
        self.docs = docs
        self._segs = None

    # ---------- helpers ----------
    def t(self, sid):
        if not sid:
            return ""
        return self.zh.get(sid) or ""

    def restore_codes(self, text, sid):
        """Replace ⟦Cn⟧ tokens back with `code`."""
        seg = self._segs.get(sid) if hasattr(self, "_segs") else None
        return text

    def media_url(self, url):
        if not url:
            return None
        k = self._key(url)
        m = self.manifest.get(k)
        if m:
            return self.media_rel + m["file"]
        return url

    @staticmethod
    def _key(u):
        import hashlib
        return hashlib.sha1(u.encode()).hexdigest()[:12]

    def seg(self, sid, segs):
        """Render a segment to markdown-ish text with codes restored."""
        raw = self.zh.get(sid)
        src = segs.get(sid) if segs else None
        if raw is None:
            raw = src["h"] if src else ""
        if src:
            codes = src.get("codes") or []
            def rep(m):
                i = int(m.group(1))
                c = codes[i] if i < len(codes) else ""
                fence = "`" if "`" not in c else "``"
                pad = "" if (c and not c.startswith("`") and not c.endswith("`")) else " "
                return f"{fence}{pad}{c}{pad}{fence}"
            raw = CODE_RE.sub(rep, raw)
        # 保留 <b>/<i> 等内联 HTML：Markdown 的 **/* 定界符在中文相邻或
        # 标签内含尾空格时无法正确闭合（如 <b>勒索： </b> -> **勒索： **），
        # 而站点构建器启用了 html=True，直接输出 HTML 标签可稳定渲染。
        raw = re.sub(r"<(/?)u>", "", raw)
        raw = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", raw)
        return raw.strip()

    @staticmethod
    def plain(text):
        """用于图片 alt 等纯文本属性：剥掉内联 HTML 标签。"""
        return re.sub(r"<[^>]+>", "", text or "")

    def caption(self, sids, segs):
        if not sids:
            return ""
        return " ".join(x for x in (self.seg(s, segs) for s in sids) if x).strip()

    # ---------- flow ----------
    def render_flow(self, flow, segs, depth=0):
        out = []
        i = 0
        n = len(flow)
        while i < n:
            node = flow[i]
            t = node["t"]
            if t == "p":
                out.append(self.seg(node["sid"], segs))
            elif t in ("h2", "h3", "h4"):
                lvl = int(t[1])
                out.append("#" * lvl + " " + self.seg(node["sid"], segs))
            elif t == "byline":
                by = self.seg(node["sid"], segs)
                if by:
                    out.append("<em>%s</em>" % by)
            elif t == "quote":
                out.append("> " + self.seg(node["sid"], segs))
            elif t == "hr":
                out.append("---")
            elif t == "li":
                # gather consecutive list items
                items = []
                j = i
                while j < n and flow[j]["t"] == "li":
                    items.append(flow[j]); j += 1
                out.append(self._render_list(items, segs))
                i = j - 1
            elif t == "image":
                u = self.media_url(node.get("url"))
                txt = self.caption(node.get("caption"), segs)
                label = node.get("label") or ""
                alt = self.plain(txt or node.get("alt") or "").replace("]", ")").replace('"', "'").replace("\n", " ")
                if u:
                    block = f"![{alt}]({u})"
                else:
                    block = f"<em>[{alt}]</em>"
                if txt:
                    pfx = (label + self.S["label_sep"] if label else "")
                    block += f"\n\n<em>{pfx}{txt}</em>"
                out.append(block)
            elif t == "video":
                u = self.media_url(node.get("url")) if node.get("url") else None
                emb = node.get("embed")
                txt = self.caption(node.get("caption"), segs)
                parts = []
                if u:
                    attrs = "controls playsinline muted loop autoplay preload=\"metadata\""
                    poster = self.media_url(node.get("thumb")) or ""
                    parts.append(f'<video {attrs} src="{u}"{ (" poster=" + chr(34)+poster+chr(34)) if poster else ""}></video>')
                elif emb:
                    emb2 = emb.replace("youtu.be/", "www.youtube.com/watch?v=")
                    parts.append(f"[{self.S['video']}]({emb2})")
                if txt:
                    parts.append(f"<em>{txt}</em>")
                out.append("\n\n".join(parts) if parts else "")
            elif t == "code":
                code = node.get("code") or ""
                lang = (node.get("lang") or "").strip()
                fence = "```"
                while fence in code:
                    fence += "`"
                out.append(f"{fence}{lang}\n{code}\n{fence}")
                cap = self.caption(node.get("caption"), segs) or (self.seg(node["caption_text"], segs) if node.get("caption_text") else "")
                if cap:
                    out.append(f"<em>{cap}</em>")
            elif t == "table":
                out.append(self._render_table(node, segs))
            elif t == "artifact":
                u = self.media_url(node.get("url"))
                txt = self.caption(node.get("caption"), segs)
                label = node.get("label") or ""
                art = node.get("artifact")
                block = f"![{self.plain(txt or node.get('alt') or 'interactive figure').replace(']', ')')}]({u})" if u else ""
                if txt:
                    pfx = (label + self.S["label_sep"] if label else "")
                    block += f"\n\n<em>{pfx}{txt}</em>"
                if art:
                    block += f"\n\n> {self.S['figure']}[{art}]({art})"
                out.append(block)
            elif t == "carousel":
                for it in node.get("items") or []:
                    title = self.seg(it["title"], segs) if it.get("title") else ""
                    u = self.media_url(it.get("image"))
                    v = self.media_url(it.get("video")) if it.get("video") else None
                    txt = self.caption(it.get("caption"), segs)
                    if title:
                        out.append(f"<b>{title}</b>")
                    if u:
                        out.append(f"![{self.plain(txt or it.get('alt') or title).replace(']', ')')}]({u})")
                    if v:
                        out.append(f'<video controls playsinline muted loop src="{v}"></video>')
                    if txt:
                        out.append(f"<em>{txt}</em>")
            elif t == "spotlight":
                q = self.seg(node["sid"], segs)
                attr = self.seg(node["attr"], segs) if node.get("attr") else ""
                out.append(("> " + q + ("\n>\n> " + self.S["attr"] + attr if attr else "")))
            elif t == "tabs":
                for tb in node.get("tabs") or []:
                    _t = self.seg(tb["title"], segs)
                    if _t: out.append("<b>%s</b>" % _t)
                    body = self.render_flow(tb["flow"], segs, depth + 1)
                    if body:
                        out.append(body)
            elif t == "expandable":
                _t = self.seg(node["title"], segs)
                if _t: out.append("<b>%s</b>" % _t)
                body = self.render_flow(node["flow"], segs, depth + 1)
                if body:
                    out.append(body)
            elif t == "accordion":
                for it in node.get("items") or []:
                    _t = self.seg(it["title"], segs)
                    if _t: out.append("<b>%s</b>" % _t)
                    body = self.render_flow(it["flow"], segs, depth + 1)
                    if body:
                        out.append(body)
            elif t == "updates":
                for u in node.get("items") or []:
                    _t = self.seg(u["title"], segs)
                    if _t:
                        out.append(f"<b>{_t}</b>" + (self.S["date_paren"] % u["date"] if u.get("date") else ""))
                    if u.get("summary"):
                        out.append(self.seg(u["summary"], segs))
            elif t == "callout":
                lines = []
                if node.get("title"):
                    _t = self.seg(node["title"], segs)
                    if _t: lines.append("<b>%s</b>" % _t)
                if node.get("summary"):
                    lines.append(self.seg(node["summary"], segs))
                if node.get("cta"):
                    lines.append("[%s](%s)" % (self.seg(node["cta_text"], segs) if node.get("cta_text") else self.S["cta"], node["cta"]))
                out.append("> " + "\n> ".join(lines))
            elif t == "form":
                if node.get("title"):
                    _t = self.seg(node["title"], segs)
                    if _t: out.append("<b>%s</b>" % _t)
                body = self.render_flow(node["flow"], segs, depth + 1)
                if body:
                    out.append(body)
            elif t == "chart":
                lines = []
                if node.get("title"):
                    _t = self.seg(node["title"], segs)
                    if _t: lines.append("<b>%s</b>" % _t)
                if node.get("subtitle"):
                    lines.append(self.seg(node["subtitle"], segs))
                if node.get("series"):
                    lines.append(self.S["legend"] + self.S["item_sep"].join(self.seg(s, segs) for s in node["series"]))
                if node.get("xlabel") or node.get("ylabel"):
                    lines.append(self.S["axes"] % (self.seg(node.get("xlabel"), segs) if node.get("xlabel") else "—",
                                                    self.seg(node.get("ylabel"), segs) if node.get("ylabel") else "—"))
                if node.get("footnote"):
                    lines.append("<em>%s</em>" % self.caption(node["footnote"], segs))
                out.append("\n".join(lines))
            elif t == "unknown":
                pass
            i += 1
        return "\n\n".join(x for x in out if x and x.strip()).strip()

    def _render_list(self, items, segs):
        out = []
        num = 0
        for it in items:
            lvl = max(1, int(it.get("level") or 1))
            mark = "- " if not it.get("ordered") else "%d. " % (1 if True else num)
            txt = self.seg(it["sid"], segs)
            out.append("  " * (lvl - 1) + mark + txt)
        return "\n".join(out)

    def _render_table(self, node, segs):
        rows = node.get("rows") or []
        if not rows:
            return ""
        ncol = max(len(r) for r in rows)
        grid = []
        for r in rows:
            cells = []
            for c in r:
                txt = " ".join(self.seg(s, segs) for s in c if s)
                txt = txt.replace("\n", " ").replace("|", "\\|").strip()
                cells.append(txt)
            while len(cells) < ncol:
                cells.append("")
            grid.append(cells)
        aligns = "|" + "|".join(["---"] * ncol) + "|"
        lines = []
        lines.append("| " + " | ".join(grid[0]) + " |")
        lines.append(aligns)
        for g in grid[1:]:
            lines.append("| " + " | ".join(g) + " |")
        head = ""
        if node.get("title"):
            _t = self.seg(node["title"], segs)
            if _t: head += "<b>%s</b>\n\n" % _t
        cap = self.caption(node.get("caption"), segs)
        s = head + "\n".join(lines)
        if cap:
            s += "\n\n<em>%s</em>" % cap
        return s
