# 抓取与翻译流水线

所有脚本都可以直接重跑，输入/输出都在仓库内。

## 目录

```
scripts/
  fetch_articles.py   # 1. 抓取 7 个分类页 + 全部文章页 -> data/articles_raw.json
  fetch_media.py      # 2. 下载全部图片/视频（转 webp/mp4）-> media/ + data/media_manifest.json
  flow.py             # Sanity AST -> 归一化 flow（含图片/视频/表格/图表等）
  build_segments.py   # 3. 抽取出所有待翻译文本片段 -> data/work.json
  translate.py        # 4. 批量机器翻译（sogou/alibaba/caiyun/google，自动降级）
  repair.py           # 5. 校验内联 HTML/占位符，重翻坏片段 + 术语表修正
  render.py           # 6. flow -> Markdown（lang=zh/en）
  build_docs.py       # 7. 生成 articles/<分类>/<slug>.md 与 articles_en/（英文原文）
  build_site.py       # 8. 生成可部署的静态站点（中文在根目录，英文在 /en/）
```

## 重跑

```bash
python3 scripts/fetch_articles.py
python3 scripts/fetch_media.py        # 需要 ffmpeg（可用 FFMPEG 环境变量指定）
python3 scripts/build_segments.py
python3 scripts/translate.py          # 命中 data/zh_segments.json 缓存，只翻新增段落
python3 scripts/repair.py
python3 scripts/build_docs.py
python3 scripts/build_site.py
```

## 约定

- `data/articles_raw.json` 是原始 Sanity 数据（英文），保留完整结构。
- `data/zh_segments.json` 是 `片段ID -> 中文` 缓存，增量翻译时复用。
- 文章里的 `⟦Cn⟧` 是行内代码占位符，翻译后还原为反引号代码。
- 媒体文件以 `sha1(原始URL)[:12]` 命名，便于增量。
- 英文版直接渲染 `data/work.json` 里的英文片段（`Renderer(..., lang="en")`），与中文版共用同一份媒体和同一套 slug。
