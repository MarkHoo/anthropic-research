---
title: "用 Claude 与基于属性的测试在整个 Python 生态中查 bug"
lang: zh
source: "https://www.anthropic.com/research/property-based-testing"
published: 2026-01-14
updated: 2026-10-23T20:56:38Z
categories: ["frontier-red-team"]
tags: ["Coding", "Agents", "Claude Code", "Open source", "Cybersecurity", "Research programs"]
---

# 用 Claude 与基于属性的测试在整个 Python 生态中查 bug

> 发布时间：2026-01-14 ｜ 分类：前沿红队

**摘要：** 确保程序没有 bug 是软件工程最具挑战的方面之一。我们开发了一个能高效识别大型软件项目中 bug 的智能体。

> 原文：[https://www.anthropic.com/research/property-based-testing](https://www.anthropic.com/research/property-based-testing)

<em><i>Muhammad Maaz</i><i><sup>1,2</sup></i><i>、Liam DeVoe</i><i><sup>3</sup></i><i>、Zac Hatfield-Dodds</i><i><sup>2</sup></i><i>、Nicholas Carlini</i><i><sup>2</sup></i><i>
</i><i><sup>1</sup></i><i>MATS，</i><i><sup>2</sup></i><i>Anthropic，</i><i><sup>3</sup></i><i>东北大学</i></em>

<b><i>我们开发了一个能高效识别大型软件项目中 bug 的智能体。做法是让智能体推断代码应当成立的通用属性，再施以基于属性的测试（一种类似模糊测试的技术），由此在 NumPy、SciPy、Pandas 等头部 Python 包中发现 bug。经过大量人工验证，我们正在把这些 bug 报告给开发者，其中若干个已被修补。</i></b>

更多信息可阅读[完整论文](https://arxiv.org/abs/2510.09907)、查看 [GitHub 仓库](https://github.com/mmaaz-git/agentic-pbt)，或在我们[站点](https://mmaaz-git.github.io/agentic-pbt-site/)上浏览所发现的 bug。

## 引言

确保程序没有 bug 是软件工程最具挑战的方面之一。即便开发者竭尽全力，bug 仍常常潜伏。测试代码最常见的做法是用<i>基于示例的测试</i>：开发者写出一个具体用例，再核实实际输出与预期输出是否一致。例如，开发者可能验证对一个列表 [2, 10, 5, 4] 调用排序函数会返回 [2, 4, 5, 10]。然而用这类测试穷尽覆盖一个程序很有挑战：bug 常常留在开发者没测到的边界情形里。毕竟，如果开发者没想到要测某个边界情形，他很可能也没在实现里考虑到它！

相比之下，<i>基于属性的测试</i>是一种软件测试范式，目标是检验代码的某条通用性质是否对全部（或绝大多数）输入成立。开发者指定一条关于程序的性质或不变量——例如「JSON 反序列化是序列化的逆操作」——以及该性质所接受输入的种类描述（如任意可 JSON 序列化的对象）。随后，基于属性的测试框架用类似模糊测试的技术自动生成合法输入作为测试用例，搜索这条性质的反例。由于开发者指定的是通用输入域而非单个测试用例，基于属性的测试把开发者从「想出每一个边界情形」中解放出来，让他们在更高的抽象层次上工作。

在我们发表于 2025 年 NeurIPS <i>[Deep Learning for Code](https://dl4c.github.io/)</i> 工作坊的论文中（这是一项 [MATS](https://www.matsprogram.org/) 项目的成果），我们开发了一个为既有代码自主编写基于属性测试的 AI 智能体。我们让智能体通过阅读类型标注、文档字符串、函数名与注释来发现性质，随后用 Hypothesis 写出相应的基于属性测试。

这项工作中，我们聚焦的是「识别一般意义上的 bug」，而不仅是安全漏洞。许多导致安全漏洞的逻辑 bug 类别都适合用基于属性的测试处理。例如，在近期一篇[博客文章](https://red.anthropic.com/2025/smart-contracts/)里，我们专注于识别<i>智能合约</i>中的 bug；那些漏洞几乎全都源于逻辑错误。未来我们设想，或许可以把本文所述这类技术用于在部署之前主动发现 bug。

我们用这个智能体在 NumPy、SciPy、Pandas 等热门开源 Python 仓库中发现了数百个潜在 bug。为了负责任地披露这些 bug、并避免给维护者带来不必要的负担，我们逐一仔细复核。

我们采用的复核流程比给自己代码做评审时繁琐得多，但我们强烈倾向于压低误报数量。流程如下：先只挑出优先级最高的 bug 复核；把这些潜在 bug 交给三位人类专家评审（平均每个 bug 一小时评审）；随后，只要三位人工评审者中任何一位对其有效性存疑，就丢弃该 bug；最后，由我们（本文作者）逐一人工复核候选 bug，只有同样确信其正确时才手动向仓库维护者提交 issue。我们已提交若干份这样的 bug 报告，还有更多正在提交中。

我们把全部数据都公开了，包括尚未验证的 bug，以及为完整起见连我们判定为无效的 bug 也一并给出，以便维护者在这个[站点](https://mmaaz-git.github.io/agentic-pbt-site/)上查看。未来几周，我们打算（在追加验证后）提交其中许多剩余 bug，并把项目扩展到更多 PyPI 项目。

```
# example-based test
def test_sort():
    assert my_sort([1,3,2]) == [1,2,3]
    assert my_sort([1,0,-5]) == [-5,0,1]

# property-based test in Hypothesis
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_sort(lst):
    result = my_sort(lst)
    for i in range(len(result)-1):
        assert result[i] <= result[i+1]
```

<em>两种测试代码的方式。基于示例的单元测试验证人工指定的具体输入；基于属性的测试则相反，它指定一条通用性质（例如「已排序列表」的定义），并依靠框架自动构造可能违反该性质的输入。</em>

## 我们的基于属性测试智能体

我们的基于属性测试智能体以自定义 Claude Code 命令的形式构建。智能体只接受一个参数，把它指向某个目标：可以是单个 Python 文件（如 normalizers.py）、一个模块（如 numpy、scipy.signal），或一个函数（如 requests.get、json.loads）。随后智能体按以下流程识别潜在 bug：

1. 阅读并理解目标：读代码、拉取相关文档、探索它与代码库其余部分的关系。
1. 基于这些发现提出性质。
1. 在 Hypothesis 中写出相应的基于属性测试。
1. 运行测试并反思：如果失败，是测试真的发现了 bug，还是需要调整测试？如果通过，测试究竟测到了有价值的东西，还是只是平凡无意义？
1. 若智能体确信找到了真 bug，就写出一份格式化的 bug 报告。

![智能体的工作流。](../../media/760091e643ff.webp)

<em>Figure 2：智能体的工作流。</em>

为帮助智能体做长程多步推理，我们让它用一份待办清单跟踪进度。

设计智能体时，压低误报数量是优先事项——按我们的经验，好用的开发者工具会把呈给开发者的错误报告降到最少。自我反思循环有助于减少误报，把任何性质都扎根于目标的显式用法与文档同样如此。例如某次运行中，智能体写出一条先是通过了的性质；但经自我反思，它意识到自己把整个测试包在了 try-catch 块里。去掉之后测试失败，智能体找到了 bug。我们还观察到，相比 Sonnet 4，Opus 4.1 与 Sonnet 4.5 的自我反思有显著提升。

### 一次示例运行

为展示智能体如何逐步测试一个目标，下面给出一段转述的对话记录，其中 Claude 在 numpy.random.wald 的实现里发现了一个 bug。智能体从调查该函数、其签名、文档字符串乃至既有测试开始：



> 交互式图表：[https://assets.claude.ai/brand/artifacts/research/frontier-red-team/property-based-testing.html?embed=true](https://assets.claude.ai/brand/artifacts/research/frontier-red-team/property-based-testing.html?embed=true)

注意那个修复并不正确；我们修这个 bug 时，把错误源头追溯到一处数值不稳定的计算，见我们[已合并的修复](https://github.com/numpy/numpy/pull/29609)。

## 在真实 PyPI 包里搜 bug

为在真实世界检验智能体能力，我们策展了一组多样化的 100 多个热门 Python 包，涵盖数值计算、解析到数据库等多个领域。我们对每个包调用智能体，收集其生成的所有 bug 报告。

### 评估智能体

评估第一阶段（论文所述）用 Claude Opus 4.1 在每个包上运行智能体，收集所有生成的 bug 报告。为评估这些报告，我们定下两条标准：其一「这是有效 bug 吗？」，其二「这既是有效 bug、又是我们会合理报告给库维护者的东西吗？」第二条比第一条更严格，例如某个 bug 可能有效，但过于轻微而不值得提交报告。

在 984 份 bug 报告中，我们人工挑出 50 份复核，发现其中 56% 是有效 bug，32% 是有效且我们也会上报的 bug。

基于这次人工复核，我们制定了一套 15 分制评分标准，意图把最可能有效、也最值得开发者修复的 bug 排到前面。我们用 Opus 4.1 按该标准给所有 bug 报告打分，发现排序这一步相当有效：得分最高的报告中 86% 有效，81% 既有效又值得上报。

评估第二阶段，我们用 Sonnet 4.5 在 10 个重要包的子集上运行智能体，每个包跑多次。我们还开发了一个评估智能体，用 Sonnet 4.5 阅读代码与 bug 报告，检查 bug 的正确性与严重性，比第一阶段的评分标准更精细。最后，我们付酬请 3 位人类专家评审高严重性 bug 的正确性。

智能体发现的全部 bug 报告见 [https://mmaaz-git.github.io/agentic-pbt-site/](https://mmaaz-git.github.io/agentic-pbt-site/)。

### 维护者验证

评估任何「在代码中发现 bug」的工具有多有效都不容易。尽管我们尽力验证 bug 报告的正确性，包维护者才是最终的仲裁者。为验证智能体找到的 bug 确属维护者认为有效且值得修复之列，我们挑出五个特别有意思的 bug，连同建议补丁一起手动报到各自的 GitHub 上。未来几周，我们打算在验证的同时继续上报更多 bug。

### numpy

numpy.random.wald 有时返回负数，这是 bug，因为来自 Wald 分布的样本本应只返回正数。这正是上文示例运行里演示的 bug。Claude 把「Wald 分布样本为正」当作一条性质，写了一个直白的 PBT 检查是否所有生成样本都为正。我们把错误追溯到代码里发生的灾难性抵消，并在提交 PR 时给出了数值上更稳定的表述。正如 NumPy 维护者在该 PR 中所示，我们的新表述相对误差比原算法低了近十个数量级。

<i>补丁已合并： </i><i>[https://github.com/numpy/numpy/pull/29609](https://github.com/numpy/numpy/pull/29609)</i>

### aws-lambda-powertools

slice_dictionary() 因为没有递增迭代器而反复返回第一个分片。智能体通过识别出「切片后再重建字典应还原原字典」抓到了它。

<i>补丁已合并： </i><i>[https://github.com/aws-powertools/powertools-lambda-python/pull/7246](https://github.com/aws-powertools/powertools-lambda-python/pull/7246)</i>

### cloudformation-cli-java-plugin

item_hash() 对所有列表都产生与 hash(None) 相同的值，原因是用了返回 None 的原地 .sort() 方法。智能体通过测试「不同输入的哈希应不同」抓到了它。

<i>补丁已提交： </i><i>[https://github.com/aws-cloudformation/cloudformation-cli/pull/1106](https://github.com/aws-cloudformation/cloudformation-cli/pull/1106)</i>

### tokenizers

EncodingVisualizer.calculate_label_colors() 少了一个右括号，返回无效的 HSL CSS。智能体通过测试输出应匹配 HSL 颜色码的正则抓到了它。

补丁已合并：[https://github.com/huggingface/tokenizers/pull/1853](https://github.com/huggingface/tokenizers/pull/1853)

### python-dateutil

easter() 在使用儒略历时，某些年份会返回非星期日的日期。维护者认定此行为因历法体系差异而有意为之，并承认其语义微妙。

<i>问题无效： </i><i>[https://github.com/dateutil/dateutil/issues/1437](https://github.com/dateutil/dateutil/issues/1437)</i>

对 python-dateutil 的这份报告暴露了智能体一个重要局限：从语义微妙或复杂的代码中推导性质依然困难。如果代码带有隐含假设，只有库维护者才能判定该测的正确性质是什么。

## 结论

随着语言模型持续进步，我们认为智能体式基于属性测试会成为人工编写测试越来越有价值的补充。基于属性测试的高层语义保证，使其天然适合在开发过程中搭配使用。我们发现 LLM 尤其擅长从上下文（函数名、文档字符串、被其他函数调用的方式等）识别某段代码<i>应当</i>成立的性质，这使 LLM 能高效写出高质量的基于属性测试。

往前看，我们相信把 LLM 用于测试与找 bug 是重要的研究方向。尤其当 LLM 在利用漏洞方面越来越强时，抢在用 LLM 做攻击的人前面就很有必要。

虽然本文不聚焦自动生成补丁，这显然是未来工作的方向。如果能够（近乎）完整地指定一段代码的正确性性质，那么修正 bug 就会容易得多；我们相信在不久将来，LLM 能有效提出值得维护者考虑的高质量补丁。
