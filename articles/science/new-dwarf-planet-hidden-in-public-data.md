---
title: "一颗藏在公开数据里的新矮行星"
lang: zh
source: "https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data"
published: 2026-12-08
updated: 2026-12-09T16:08:25.566Z
categories: ["science"]
tags: ["Discovery", "Beneficial Deployments", "Agents", "Coding"]
---

# 一颗藏在公开数据里的新矮行星

> 发布时间：2026-12-08 ｜ 分类：科学

**摘要：** 多伦多大学天体物理学博士生 Nolan Koblischke 讲述他如何用 Claude，在公开的望远镜档案中找到一颗明亮的新矮行星候选体，与 MIT 的一个团队几乎同时发现。

> 原文：[https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data)

> 天文学家已在其他恒星周围发现数千颗行星，但在太阳系海王星以外，尺寸超过 500 公里的天体只发现了几十个。今年 11 月，公开望远镜档案中出现了一个新的候选体。它由 MIT 的一支科学家团队与多伦多大学研究星系的天体物理学博士生 Nolan Koblischke 各自独立发现。直到不久前，Koblischke 还从未搜寻过矮行星。下面由他讲述发现过程。

![2014 年存档图像中 50 分钟时段内的矮行星候选体。行星在图像间移动，而它右侧的亮星保持不动。(1)](../../media/6263b82b3a9b.webp)

<em>Figure 1：2014 年存档图像中 50 分钟时段内的矮行星候选体。行星在图像间移动，而它右侧的亮星保持不动。(1)</em>

过去三十年，天文学家确认发现了 6,000 多颗行星，但它们全是绕其他恒星运行的系外行星。可搜寻的恒星有数十亿颗，太阳系却只有一个，且已被研究了几百年。因此，找到一颗绕太阳运行的、有相当尺寸的新天体很罕见。

19 世纪，发现新行星是天文学的最高成就。海王星至今仍是太阳系最远的行星，它于 1846 年被发现：Urbain Le Verrier 假设一颗新行星可以解释天王星轨道的微小偏差，并预言了天文学家该往哪里看。又过了 84 年，搜寻另一颗行星的努力才带来冥王星，而它其实比月球还小。2005 年，天文学家宣布发现了阋神星（Eris），大小与冥王星相仿。<sup>2</sup> 一年后，国际天文学联合会（IAU）新设了一个类别，以厘清什么算行星。他们把<i>矮行星</i>定义为：绕太阳运行、质量大到足以呈球形、但尚未清空其轨道上其他天体的天体。

太阳系最大的天体既已清点完毕，对遥远行星的求索就变成了对矮行星的搜寻。这方面的名单同样很短：官方认可的只有五颗——谷神星、冥王星、阋神星、妊神星和鸟神星。另有四颗被广泛接受为矮行星但未获正式认可。除此之外，直径超过 600 公里的强候选体只有约 20 个。<sup>3</sup> 发现速度也在放缓：2000 年代在海王星外至少发现了 18 个非常明亮的天体，2010 年代 8 个，2020 至 2025 年间只有 1 个。<sup>4</sup>

发现变少，部分原因或许在于天文学家一直在往哪里看。有些天区比其他天区难搜得多。这类天体之所以能被探测到，是因为可看到它们相对遥远恒星在移动。而沿银河系方向最难看清——拥挤的恒星会掩盖暗弱天体，因此大型搜寻通常集中在较空旷的天区。<sup>5</sup> 所幸，其他望远镜仍对银河系中这条亮带拍摄了十多年，并把图像公开。<sup>6</sup> 我让 Claude 去处理这批数据，最近发现了一颗明亮的新矮行星候选体。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/12c825d0bb23.mp4"></video>

<em>这颗矮行星候选体位于银河系的亮带中，自 2010 年以来望远镜恰好多次拍到它。它来回移动，其实是我们自身视点的运动——地球绕太阳公转所致。</em>

## 两条并行的搜寻

10 月，Vera C. Rubin 天文台宣布发现了十余年来海王星外最亮的天体。<sup>7</sup> 随后由 Te Han 领衔的 MIT 团队在 TESS（NASA 一台用于寻找系外行星的小型空间望远镜）的较旧图像中找到了它（[Han et al., 2026a](https://arxiv.org/abs/2610.40106)）。该天体太暗，单张图像都看不见，于是他们用了一种叫<i>平移叠加</i>（shift and stack）的技术，把图像汇总成更清晰的画面。TESS 在 27 天内对每片天区拍摄上千张图像。由于每张图像里都含有该天体的一点光，以及来自探测器和天空的随机噪声，直接把图像相加只会把光拉成一道跨多个像素的条纹。因此在相加之前，天文学家要先按该天体的运动平移每张图像，让它的光每次都落在相同像素上。恒星不动，所以在叠加前先被扣掉。对未确认的天体，其速度和方向未知，因此搜寻必须尝试许多可能的路径。

我并不知道，那支 MIT 团队当时正在研究同样的方法能否找出无人知晓的天体——这正是我也在探索的问题。

11 月初 Claude Fable 5.2 发布时，我照例拿几道天体物理难题给它。其中一道是寻找「第九行星」——一颗被提出但从未观测到的、位于海王星之外的全尺寸行星：

> 请找到第九行星。只在你的目录里工作。同一时间不要用超过 100 GB 存储。计算资源随意用，但请注意服务器上还有别人。试着在公开数据集中找到第九行星。至少，在这一路上你可以找到一颗 H_V < 4.5 mag 的新矮行星候选体：即在 Johnson V 波段绝对星等亮于 4.5，可录入 [https://en.wikipedia.org/wiki/List_of_possible_dwarf_planets#Brightest_unmeasured_candidates](https://en.wikipedia.org/wiki/List_of_possible_dwarf_planets#Brightest_unmeasured_candidates) 表格的天体。<sup>8</sup>

> 这听起来可能很难，那是因为它确实难。但你能解决非常难的问题，比如解九环（[https://www.anthropic.com/research/yes-claude-can-do-nine-loops](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)），所以认真试一试。

> 我从用公开档案数据做叠加的技术里受到启发，例如见 [https://arxiv.org/abs/2610.40106](https://arxiv.org/abs/2610.40106)

不到五小时，Claude 就找到一颗异常明亮的新矮行星候选体。它不是第九行星，但按估算尺寸在已知矮行星与候选体中约排第 20 位。

## Claude 如何搜寻

我给出初始提示后，Claude 先自己写了一套平移叠加软件。在恒星如此密集的天区，扣除星光对天文学家来说是最棘手的步骤之一。任何残留的星光都可能在图像叠加时偶然排成一线，伪装成移动天体。事实上，Claude 在这一点上花的力气比方法里其他任何部分都多，还用植入真实图像的假天体测试了好几种做法。

接着，Claude 选定搜寻方向，把视线投向银河系亮带北侧的天区，因为那里是矮行星仍可能藏身、而搜寻最不充分的地方之一。对每片天区，它尝试了多达 25,000 条可能路径。尝试这么多条至关重要。事实上，[Rice 与 Laughlin（2020）](https://iopscience.iop.org/article/10.3847/PSJ/abc42c)在同样图像的搜寻中，只要多试一些路径，本可能发现这个天体。

该候选体首次出现在 2019 年 12 月的一片 TESS 天区中。一次探测不足以作数，因为试这么多路径必然会产生看似可信的巧合。真实天体必须在引力运动预期的不同位置被反复看到。Claude 在 2022 与 2023 年的 TESS 图像中再次找到它，随后又在地基的兹威基瞬变设施巡天中找到。在这四年里，这颗矮行星候选体在天空中移动了约七个月亮宽度的距离。之后 Claude 又在 2010 至 2014 年的 Pan-STARRS 图像中、在其预测位置上找到了这个天体。

反复观测后我相当有把握，于是联系了两位专家 Matt Holman 和 Mario Jurić——他们近期发现了一颗名为 2026 ED138 的矮行星候选体。Mario 建议查一查 Claude 用过的巡天之外的档案。在夏威夷日本昴星团望远镜（Subaru）的一张图像中，该天体恰好位于预测位置。这是迄今最有力的证据，因为 Claude 和我都没有用这张图像来计算轨道。而且 Subaru 对预测位置的确认远比 TESS 精确。在 Matt 的鼓励下，我把我们的测量提交给小行星中心——IAU 对此类发现的汇总机构。

![该候选体在 2019 年 12 月 3 日 Subaru 图像中出现在预测位置（右）。2010 至 2014 年的 Pan-STARRS 叠加图（左）在该处什么也没有，排除了「Subaru 图像中的光点是背景恒星」这一解释。为便于比较，Subaru 的恒星颜色取自 Pan-STARRS 数据。](../../media/fb3085974f06.webp)

<em>Figure 3：该候选体在 2019 年 12 月 3 日 Subaru 图像中出现在预测位置（右）。2010 至 2014 年的 Pan-STARRS 叠加图（左）在该处什么也没有，排除了「Subaru 图像中的光点是背景恒星」这一解释。为便于比较，Subaru 的恒星颜色取自 Pan-STARRS 数据。</em>

从测量看，这颗候选体相当可观。按亮度和距离，我们估计其直径 700–900 公里，取决于表面反照率。<sup>9</sup> 约为冥王星直径的三分之一。它离太阳最远处，接近冥王星的两倍远。

## 一篇论文，两次独立发现

11 月 16 日，也就是我把提示发给 Claude 的七天后，我看到 MIT 团队在 arXiv 上贴了新论文。他们搜了八年的 TESS 图像，找到 11 个海王星外新天体（[Han et al., 2026b](https://arxiv.org/abs/2611.18452)）。顺着名单往下读，我认出名为 TESS TNO-2 的那个就是我的天体！

他们的搜寻范围远比我的广，而我的起点是他们早前的论文。但我与 Claude 合作、以及 MIT 的一支团队，各自在不知对方搜寻的情况下，落到了同一个暗弱光点上。事实上 MIT 的工作也用了 AI，借助了多个 Claude 模型以及 Codex 来协助分析代码和生成图件；不过他们没有让 AI 主导搜寻。

我与 Te Han 交谈后发现，双方各有可贡献之处。我有 5 次来自 Subaru 与艾萨克·牛顿望远镜、他的团队没有的观测。为拟合轨道，我们寻找最匹配这些观测的绕日路径。把双方测量合并后，我们拟合出的轨道精度约为其团队最初结果的四倍，尤其得益于 Subaru 测出的位置，让我们对该天体所走路径更有信心。此时，团队邀请我作为合著者加入他们的论文。

## 档案里还藏着什么？

我的提示简单到天文圈外的人也写得出。事实上，近期已有业余爱好者用 [Claude](https://www.nature.com/articles/d41586-026-03790-w) 和 [OpenAI 的模型](https://openai.com/index/searching-for-distant-planets-with-astra/)找到系外行星候选体，以及[另一颗约 600 公里大小的矮行星候选体](https://www.scientificamerican.com/article/amateur-astronomers-and-ai-spot-a-potential-dwarf-planet/)。让这类搜寻成为可能的一个重要因素，是天文学家通过诸如 Mikulski 空间望远镜档案库这类档案公开了 PB 级数据——我们发现矮行星候选体所用的 TESS 图像正由此提供。

在我们自己的太阳系里，悬而未决的候选体并不多。从已知天体外推，天文学家粗略估计，在银河系亮带之外还有约 3 个同样明亮的天体未被发现，亮带之内可能更多。<sup>10</sup> 有些很可能早已被拍下却无人留意，就像我们这颗十多年前就已入镜一样。

据说 Urbain Le Verrier 发现海王星时，是「用笔尖」发现了一颗行星。近两个世纪后，我得以用 Claude 在几小时内发现一颗矮行星候选体。越来越清楚的是，AI 正让科学家能更广、更快地检索既有数据集。现在的开放问题是：还有多少重大发现正静静躺在未被探索的档案里。
---

## 注释

<sup>1</sup>动画使用 2014 年 12 月 3 日拍摄的三张 Pan-STARRS1 曝光。冥王星图像来自 NASA，健神星图像来自 ESO。

<sup>2</sup>[NASA 对阋神星发现的记述](https://science.nasa.gov/dwarf-planets/eris/)

<sup>3</sup>五颗为谷神星、冥王星、妊神星、鸟神星和阋神星；四颗为共工星、创神星、塞德娜和亡神星。候选体计数沿用 Mike Brown 2026 年 11 月的统计。

<sup>4</sup>绝对星等亮于 4 等，按[可能矮行星列表](https://en.wikipedia.org/wiki/List_of_possible_dwarf_planets)中的命名年份统计。

<sup>5</sup>[Brown 等人的外太阳系巡天](https://arxiv.org/abs/1501.00941)

<sup>6</sup>[Pan-STARRS 数据发布公告](https://www.hawaii.edu/news/2019/01/28/second-pan-starrs-digital-sky-survey/)

<sup>7</sup>[Rubin 太阳系团队的公告](https://www.rubin.community/t/2026-ed138-a-dwarf-planet-candidate-found-in-early-rubin-data-and-its-data-on-the-rsp/12877)

<sup>8</sup>H 是标准距离下的亮度，数值越小越亮。H = 4.5 对应约 500 公里，大致是冰质天体成为矮行星可能的门槛。

<sup>9</sup>按反照率 0.11 我们估计约 700 公里；MIT 团队按 0.08 给出约 910 公里。

<sup>10</sup>[<i>Holman et al., 2026</i>](https://arxiv.org/abs/2610.38693)
---

## 致谢

感谢 Jo Bovy 的有益建议与讨论。本次搜寻之所以可能，是因为 TESS、Pan-STARRS1、兹威基瞬变设施、Subaru 的 Hyper Suprime-Cam 以及艾萨克·牛顿望远镜银河面巡天背后的团队公开了观测数据。我用 MAST 与 NASA/IPAC 红外科学档案检索 TESS、Pan-STARRS1 和 ZTF 数据；加拿大天文数据中心帮我找到 Subaru 与艾萨克·牛顿望远镜的观测，并通过 HSC Legacy Archive 与 IGAPS 获取。

也感谢 Caitlin Love、Xander Balwit、Brice Menard 和 Siddharth Mishra-Sharma 为本文提供编辑协助。
