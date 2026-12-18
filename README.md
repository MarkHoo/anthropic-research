# Anthropic Research 中文存档

把 <https://www.anthropic.com/research> 上 7 个分类的全部研究文章抓下来、翻译成中文、保存为 Markdown，并生成一个可直接部署到 Netlify 的静态阅读站点。

站点支持**简体中文 / English 两种阅读模式**：站点根目录（`/`）是中文，`/en/` 下是英文原文版，两版页面一一对应，右上角按钮可随时切换。

## 数据概览

| | |
|---|---|
| 文章 | 232 篇（7 个分类 + 7 篇未归类的综述类文章），中英双语各一份 |
| 英文原文字符 | 约 340 万 |
| 翻译文本片段 | 12,930 段 |
| 图片 | 1,320 张 WebP + 17 个 SVG |
| 视频 | 36 个 H.264 MP4 |
| 媒体总体积 | 93 MB（原始 1.2 GB） |

分类：对齐（Alignment）、经济学（Economics）、前沿红队（Frontier Red Team）、可解释性（Interpretability）、社会影响（Societal Impacts）、工程（Engineering）、科学（Science）。

## 目录结构

```
articles/<分类>/<slug>.md      中文 Markdown 正文（含 YAML frontmatter）
articles_en/<分类>/<slug>.md   英文原文 Markdown（与中文同结构、同 slug）
media/                         图片与视频（按内容哈希命名）
data/
  articles_raw.json            原始英文 Sanity 数据
  work.json                    归一化 flow + 全部文本片段
  zh_segments.json             片段 -> 中文 翻译缓存
  media_manifest.json          URL -> 本地文件
  index.json                   站点索引（中英双语字段）
scripts/                       抓取 / 翻译 / 生成 流水线
index.html, categories/, search.html ...   中文站点（站点根即仓库根）
en/                                        英文站点（index.html、categories/、search.html、各文章页）
```

## 本地预览

```bash
python3 -m http.server 8080
# 打开 http://localhost:8080
```

## 部署到 Netlify

仓库根目录即站点根目录。两种方式任选其一：

1. **连线仓库**：Netlify → New site from Git → 选本仓库，Build command 留空，Publish directory 填 `.`
2. **拖拽上传**：把仓库里除 `scripts/` `data/` `.git/` 之外的目录打包，直接拖到 Netlify Drop

已经在根目录放好 `netlify.toml`（静态发布 + 媒体长缓存 + 404 回退）和 `_redirects`。

## 重新抓取/更新

```bash
python3 scripts/fetch_articles.py    # 抓页面
python3 scripts/fetch_media.py       # 下载媒体（需 ffmpeg，可用 FFMPEG=... 指定）
python3 scripts/build_segments.py    # 抽文本片段（英文原文 -> data/work.json）
python3 scripts/zh_workflow.py export <批次> <slug ...>   # 导出待译英文段落
# 人工逐段翻译并校对，写入 _work/<批次>_zh.json
python3 scripts/zh_workflow.py merge <批次>              # 合并进译文缓存
python3 scripts/zh_workflow.py status                     # 查看进度
python3 scripts/repair.py            # 校验 HTML/占位符 + 术语统一（不翻译）
python3 scripts/build_docs.py        # 生成中英文 Markdown（articles/ + articles_en/）
python3 scripts/build_site.py        # 生成静态站点（中文根目录 + /en/ 英文）
```

> `scripts/translate.py` 已停用：本项目禁止调用任何第三方翻译接口，直接运行会报错。

## 翻译说明

- 中文译文全部由人工（LLM 自身）逐段翻译并校对，**不使用任何第三方翻译 API**
- 分批推进：未翻译的段落渲染时回退英文原文，绝不含机翻残留
- 行内代码用 `⟦Cn⟧` 占位，译文须原样保留，渲染时还原成反引号代码
- `scripts/repair.py` 逐段校验内联 HTML 标签与占位符，并统一术语
- 术语表：`Claude`、`Claude Code`、`Anthropic`、`LLM` 等专有名词保留英文
- 进度见 `data/translation_state.json`

## 版权

内容译自 Anthropic 公开研究页面，版权归 Anthropic 所有，本仓库仅供个人学习与离线阅读。
