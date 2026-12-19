---
title: "用 Claude 3.5 Sonnet 刷新 SWE-bench Verified 的纪录"
lang: zh
source: "https://www.anthropic.com/research/swe-bench-sonnet"
published: 2025-01-06
updated: 2026-10-09T06:30:03Z
categories: ["engineering"]
tags: ["Benchmarks", "Coding", "Agents", "Tool use", "Claude Sonnet"]
---

# 用 Claude 3.5 Sonnet 刷新 SWE-bench Verified 的纪录

> 发布时间：2025-01-06 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/swe-bench-sonnet](https://www.anthropic.com/research/swe-bench-sonnet)

<i>我们最新的模型——升级版 </i>[<i>Claude 3.5 Sonnet</i>](https://www.anthropic.com/news/3-5-models-and-computer-use)<i>，在软件工程评估 SWE-bench Verified 上取得 49% 的成绩，超过了此前最优模型的 45%。本文介绍我们围绕该模型构建的“智能体”，希望帮助开发者充分发挥 Claude 3.5 Sonnet 的性能。</i>

[SWE-bench](https://www.swebench.com/) 是一项 AI 评估基准，用于衡量模型完成真实世界软件工程任务的能力。具体来说，它考察模型能否解决热门开源 Python 仓库中的 GitHub issue。基准中的每项任务都会为模型提供一个配置好的 Python 环境，以及该 issue 被修复前一刻的仓库检出副本（checkout，即本地工作副本）。随后模型需要理解、修改并测试代码，再提交自己提出的解决方案。

每份解答都会依照关闭该 GitHub issue 的 pull request 中的真实单元测试来评分，以此检验 AI 模型是否实现了与原 PR 人类作者相同的功能。

SWE-bench 评估的并非孤立的 AI 模型，而是一整套“智能体”系统。在这里，“智能体”指 AI 模型与围绕它的软件脚手架的组合。脚手架负责生成送入模型的提示词、解析模型输出以执行动作，并管理交互循环——把模型上一次动作的结果并入下一次提示词。即便底层用的是同一个 AI 模型，智能体在 SWE-bench 上的表现也会因脚手架不同而显著差异。

衡量大语言模型编程能力的基准还有很多，但 SWE-bench 之所以广受欢迎，有几个原因：

1. 它采用真实项目里的真实工程任务，而不是竞赛题或面试题式的题目；
1. 它尚未饱和——仍有很大提升空间。目前还没有模型在 SWE-bench Verified 上的完成率突破 50%（不过截至本文写作时，升级版 Claude 3.5 Sonnet 已达 49%）；
1. 它衡量的是一整套“智能体”，而非孤立的模型。开源开发者和初创公司在优化脚手架方面已取得显著成效，围绕同一个模型大幅提升了表现。

需要说明的是，最初的 SWE-bench 数据集中有些任务若没有 GitHub issue 之外的额外上下文便无法求解（例如关于应返回哪些特定错误信息）。[SWE-bench-Verified](https://openai.com/index/introducing-swe-bench-verified/) 是 SWE-bench 中经人工审核、确认可解的 500 道题的子集，因而能最清晰地衡量编程智能体的表现。本文所谈的正是这一基准。

## 达到当前最优水平

### 工具使用型智能体

我们在为升级版 Claude 3.5 Sonnet 设计最优智能体脚手架时，遵循的设计哲学是：把尽可能多的控制权交给语言模型本身，脚手架保持极简。智能体拥有一个提示词、一个用于执行 bash 命令的 Bash 工具，以及一个用于查看和编辑文件与目录的 Edit 工具。我们持续采样，直到模型判定任务完成，或超出其 20 万 token 的上下文长度。这样的脚手架让模型能自行判断如何推进问题，而不会被硬编码进某种固定模式或工作流。

提示词为模型勾勒了建议的做法，但针对这项任务并不冗长、也不过分细致。模型可以自由决定如何从一步走到下一步，而不必遵循严格、离散的状态切换。如果你对 token 消耗不敏感，明确鼓励模型生成较长的回复会有所帮助。

下面的代码展示了我们智能体脚手架中的提示词：

```plaintext
$69
```

模型的第一个工具用于执行 Bash 命令。它的模式很简单，只接收要在环境中运行的命令。不过工具描述的分量更重：其中包含了给模型的更详细指令，涉及输入转义、无法访问互联网，以及如何让命令在后台运行。

接下来展示 Bash 工具的规格说明：

```plaintext
{
   "name": "bash",
   "description": "Run commands in a bash shell\n
* When invoking this tool, the contents of the \"command\" parameter does NOT need to be XML-escaped.\n
* You don't have access to the internet via this tool.\n
* You do have access to a mirror of common linux and python packages via apt and pip.\n
* State is persistent across command calls and discussions with the user.\n
* To inspect a particular line range of a file, e.g. lines 10-25, try 'sed -n 10,25p /path/to/the/file'.\n
* Please avoid commands that may produce a very large amount of output.\n
* Please run long lived commands in the background, e.g. 'sleep 10 &' or start a server in the background.",
   "input_schema": {
       "type": "object",
       "properties": {
           "command": {
               "type": "string",
               "description": "The bash command to run."
           }
       },
       "required": ["command"]
   }
}
```

模型的第二个工具（Edit 工具）要复杂得多，涵盖了模型查看、创建和编辑文件所需的全部能力。同样，工具描述里也包含关于如何使用该工具的详细信息。

我们在大量各类智能体任务上，为这些工具的描述与规格投入了很多精力。通过测试找出模型可能误解规格的地方，或使用工具时可能踩的坑，再修改描述以预先规避这些问题。我们认为，为模型设计工具接口应当投入远多于现在的关注，就像为人类设计工具接口所投入的大量心力一样。

下面的代码展示了我们 Edit 工具的描述：

```plaintext
$6a
```

提升表现的一个办法是让工具“防错”。例如，智能体离开根目录后，模型有时会把相对文件路径搞错。为杜绝这一点，我们干脆要求该工具始终使用绝对路径。

对于如何指定对已有文件的编辑，我们试验了多种策略，最终发现字符串替换的可靠性最高：模型给出 `old_str`，并指定要用来替换它的 `new_str`，作用在给定文件上。只有当 `old_str` 恰好匹配一处时才会执行替换；匹配多于或少于一处，就向模型返回相应的错误信息让它重试。

我们 Edit 工具的规格说明如下：

```plaintext
$6b
```

## 结果

总体而言，升级版 Claude 3.5 Sonnet 在推理、编程和数学能力上都超过我们此前的模型以及[此前的最优](https://solverai.com/)模型。它的智能体能力也有提升：这些工具与脚手架有助于把增强后的能力发挥到极致。

| 模型 | <b>Claude 3.5 Sonnet（新版）</b> | 此前的最先进水平 | Claude 3.5 Sonnet（旧版） | Claude 3 Opus |
|---|---|---|---|---|
| SWE-bench Verified 得分 | 49% | 45% | 33% | 22% |

<em>我们若干模型在 SWE-bench Verified 上的得分，均使用这一智能体脚手架。</em>

## 智能体行为示例

运行基准时，我们以 [SWE-Agent](https://swe-agent.com/) 框架作为智能体代码的基础。在下面的日志里，我们把智能体的文本输出、工具调用和工具响应分别呈现为 THOUGHT、ACTION 和 OBSERVATION，尽管我们并没有强制模型遵循固定的顺序。

下面的代码块将走一遍 Sonnet 3.5 解决某道 SWE-bench 题目的典型过程。

在第一个代码块中，可以看到给模型的初始提示词的一部分，其中 `{pr_description}` 已被填入 SWE-bench 任务里的真实内容。重要的是，这项任务附带了复现问题的步骤，为模型提供了很有价值的调查起点。

```plaintext
<uploaded_files>
/repo
</uploaded_files>
I've uploaded a python code repository in the directory /repo (not in /tmp/inputs). Consider the following PR description:

<pr_description>
linear_model.RidgeClassifierCV's Parameter store_cv_values issue
#### Description
Parameter store_cv_values error on sklearn.linear_model.RidgeClassifierCV

#### Steps/Code to Reproduce
import numpy as np
from sklearn import linear_model as lm

#test database
n = 100
x = np.random.randn(n, 30)
y = np.random.normal(size = n)

rr = lm.RidgeClassifierCV(alphas = np.arange(0.1, 1000, 0.1), normalize = True, 
                                         store_cv_values = True).fit(x, y)

#### Expected Results
Expected to get the usual ridge regression model output, keeping the cross validation predictions as attribute.

#### Actual Results
TypeError: __init__() got an unexpected keyword argument 'store_cv_values'

lm.RidgeClassifierCV actually has no parameter store_cv_values, even though some attributes depends on it.
```

模型作出回应，先用 Edit 工具查看仓库结构。你可以在 THOUGHT 和 ACTION 下看到模型的文本输出与工具调用参数，在 OBSERVATION 下看到工具输出的一部分：

```plaintext
THOUGHT:
I'll help you implement the changes to satisfy the PR description. Let's follow the steps you outlined.

1. First, let's explore the repo structure:
ACTION (str_replace_editor):
command:
view

path:
/repo

OBSERVATION:
Here's the files and directories up to 2 levels deep in /repo, excluding hidden items:
/repo
/repo/PULL_REQUEST_TEMPLATE.md
/repo/ISSUE_TEMPLATE.md
/repo/sklearn
/repo/sklearn/decomposition
/repo/sklearn/kernel_ridge.py
/repo/sklearn/model_selection
/repo/sklearn/covariance
/repo/sklearn/cluster
/repo/sklearn/base.py
/repo/sklearn/dummy.py
/repo/sklearn/naive_bayes.py
...
```

对仓库结构有了更清楚的认识后，模型用 Edit 工具新建一个脚本，用来复现问题并检验自己的修复：

```plaintext
THOUGHT:
Based on the repository structure, we'll need to modify the Ridge Classifier in the `sklearn/linear_model` directory.

Let's create a script to reproduce the error:
ACTION (str_replace_editor):
command:
create

path:
/repo/reproduce_error.py

file_text:
import numpy as np
from sklearn import linear_model as lm

#test database
n = 100
x = np.random.randn(n, 30)
y = np.random.normal(size = n)

rr = lm.RidgeClassifierCV(alphas=np.arange(0.1, 1000, 0.1), normalize=True, 
                         store_cv_values=True).fit(x, y)

OBSERVATION:
File created successfully at: /repo/reproduce_error.py
```

随后模型用 Bash 工具运行刚写好的脚本，成功复现了任务中描述的问题：

```plaintext
THOUGHT:
Let's verify that we can reproduce the error:
ACTION (bash):
command:
python3 /repo/reproduce_error.py

OBSERVATION:
Traceback (most recent call last):
  File "/repo/reproduce_error.py", line 10, in <module>
    store_cv_values=True).fit(x, y)
TypeError: __init__() got an unexpected keyword argument 'store_cv_values'
```

从这里开始，模型用 Edit 工具修改仓库中的源代码，并反复运行脚本，验证改动是否解决了问题：

```plaintext
$6c
```

在这个具体例子里，模型工作了 12 步后判定可以提交。任务的测试随后全部通过，证明模型的方案确实解决了问题。有些任务要超过 100 轮模型才提交方案；还有些任务里，模型不断尝试直到耗尽上下文。

对比升级版 Claude 3.5 Sonnet 与旧模型的尝试记录，可以发现升级版 3.5 Sonnet 自我纠正的次数更多，也更能尝试多种不同解法，而不是反复卡在同一个错误上。

## 挑战

SWE-bench Verified 是很有力的评估，但相比简单的单轮评估，运行起来也更复杂。以下是我们使用它时遇到的一些挑战，其他 AI 开发者可能也会碰到。

1. <b>耗时与高昂的 token 成本。</b>上面的例子来自一次 12 步就成功完成的运行。但许多成功的运行需要模型花上数百轮、消耗超过 10 万 token 才能解决。升级版 Claude 3.5 Sonnet 很有韧劲：只要给足时间，它往往能绕开障碍找到出路，但这可能代价不菲；
1. <b>评分。</b>在检查失败的任务时，我们发现有些情况下模型行为是正确的，但环境配置出了问题，或者安装补丁被重复应用。解决这类系统性问题，对于准确刻画 AI 智能体的表现至关重要。
1. <b>隐藏测试。 </b>由于模型看不到用于评分的测试，它常常“以为”自己成功了，而任务实际是失败的。有些失败是因为模型在错误的抽象层次上解决问题（打了补丁而不是做更深层的重构）。另一些失败则显得不那么公平：它解决了问题，却与原始任务的单元测试对不上。
1. <b>多模态。 </b>尽管升级版 Claude 3.5 Sonnet 具备出色的视觉与多模态能力，我们并没有实现让它查看保存在文件系统里或以 URL 引用的文件的方式。这让某些任务（尤其是来自 Matplotlib 的任务）的调试格外困难，也更容易诱发模型幻觉。开发者在这里显然还有唾手可得的改进空间——SWE-bench 也已推出一个[专注多模态任务的评估](https://www.swebench.com/multimodal.html)。我们期待在不久的将来看到开发者用 Claude 在这项评估上取得更高分数。

升级版 Claude 3.5 Sonnet 仅凭一个简单的提示词和两个通用工具，就在 SWE-bench Verified 上取得 49%，超过了此前的最优水平（45%）。我们相信，使用新 Claude 3.5 Sonnet 进行开发的开发者，很快就会找到比我们这里初步展示的更好的办法，进一步提升 SWE-bench 成绩。
---

## 致谢

Erik Schluntz 优化了 SWE-bench 智能体并撰写了本文。Simon Biggs、Dawn Drain 和 Eric Christiansen 协助实现了该基准。Shauna Kravec、Dawn Drain、Felipe Rosso、Nova DasSarma、Ven Chandrasekaran 以及许多其他同事为把 Claude 3.5 Sonnet 训练成擅长智能体编程的模型做出了贡献。
