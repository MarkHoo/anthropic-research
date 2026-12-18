# 抓取与翻译流水线

所有脚本都可以直接重跑，输入/输出都在仓库内。

## 目录

```
scripts/
  fetch_articles.py   # 1. 抓取 7 个分类页 + 全部文章页 -> data/articles_raw.json
  fetch_media.py      # 2. 下载全部图片/视频（转 webp/mp4）-> media/ + data/media_manifest.json
  flow.py             # Sanity AST -> 归一化 flow（含图片/视频/表格/图表等）
  build_segments.py   # 3. 抽取出所有待翻译文本片段 -> data/work.json
  translate.py        # 已停用：禁止第三方翻译接口，直接运行会报错
  repair.py           # 校验译文 HTML/占位符 + 术语表统一（不翻译、不重翻）
  zh_workflow.py      # 人工翻译工作流：export / status / merge 三个子命令
  render.py           # flow -> Markdown（lang=zh/en）
  build_docs.py       # 生成 articles/<分类>/<slug>.md 与 articles_en/（英文原文）
  build_site.py       # 生成可部署的静态站点（中文在根目录，英文在 /en/）
```

## 翻译流程（人工，禁止第三方接口）

中文译文全部由人工（LLM 自身）逐段翻译并校对，**不使用任何第三方翻译 API**。

```bash
python3 scripts/zh_workflow.py export b01 <slug1> <slug2> ...   # 导出英文段落到 _work/b01_source.json
# 人工逐段翻译，结果写入 _work/b01_zh.json：{"<sid>": "中文译文", ...}
python3 scripts/zh_workflow.py merge b01                        # 合并进 data/zh_segments.json
python3 scripts/zh_workflow.py status                           # 查看进度
python3 scripts/repair.py                                       # 校验 + 术语统一
python3 scripts/build_docs.py                                   # 重建中英文 Markdown
python3 scripts/build_site.py                                   # 重建静态站点
```

`_work/` 为中间工作目录，不纳入站点发布；合并后可清理。

## 重跑抓取/构建

```bash
python3 scripts/fetch_articles.py
python3 scripts/fetch_media.py        # 需要 ffmpeg（可用 FFMPEG 环境变量指定）
python3 scripts/build_segments.py     # 注意：会重建 work.json，若英文原文未变则无需重跑
python3 scripts/build_docs.py
python3 scripts/build_site.py
```

## 约定

- `data/articles_raw.json` 是原始 Sanity 数据（英文），保留完整结构。
- `data/work.json` 的 `segments` 是英文原文（`h` 字段），是唯一的翻译依据，任何重建都不会改动它。
- `data/zh_segments.json` 是 `片段ID -> 中文` 的人工译文缓存。缺失的段落渲染时回退英文原文，绝不含机翻。
- `data/translation_state.json` 记录已完成的批次与进度。
- 文章里的 `⟦Cn⟧` 是行内代码占位符，译文必须原样保留。
- 媒体文件以 `sha1(原始URL)[:12]` 命名，便于增量。
- 英文版直接渲染 `data/work.json` 里的英文片段（`Renderer(..., lang="en")`），与中文版共用同一份媒体和同一套 slug。
