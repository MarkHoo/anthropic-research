---
title: "通过Claude 3.5 Sonnet提升SWE-bench的验证标准"
lang: zh
source: "https://www.anthropic.com/research/swe-bench-sonnet"
published: 2025-01-06
updated: 2026-10-09T06:30:03Z
categories: ["engineering"]
tags: ["Benchmarks", "Coding", "Agents", "Tool use", "Claude Sonnet"]
---

# 通过Claude 3.5 Sonnet提升SWE-bench的验证标准

> 发布时间：2025-01-06 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/swe-bench-sonnet](https://www.anthropic.com/research/swe-bench-sonnet)

*我们最新的模型——升级版*[*Claude 3.5 Sonnet*](https://www.anthropic.com/news/3-5-models-and-computer-use)*，在软件工程评估SWE-bench Verified中获得了49%的评分，超过了之前最先进模型的45%。这篇文章介绍了我们围绕该模型构建的“代理”系统，旨在帮助开发者充分发挥Claude 3.5 Sonnet的最佳性能。*

[SWE-bench](https://www.swebench.com/)是一个人工智能评估基准，用于衡量模型完成实际软件工程任务的能力。具体来说，它测试模型如何解决来自热门开源Python代码库的GitHub问题。在基准测试中的每个任务中，AI模型都会得到一个Python环境设置以及问题解决前该代码库的最新本地工作副本。然后，模型需要理解、修改并测试代码，之后才提交其解决方案。

每个解决方案都会根据关闭原始GitHub问题的拉取请求中的真实单元测试进行评分。这旨在检验AI模型是否能够达到原始PR人类作者的相同功能水平。

SWE-bench不仅单独评估人工智能模型，而是评估整个“智能体”系统。在这里，“智能体”指的是人工智能模型及其周围的软件框架的组合。这个框架负责生成输入到模型中的提示，解析模型的输出以执行操作，并管理交互循环，即模型之前的操作结果被纳入其下一个提示中。即使使用相同的底层人工智能模型，智能体在SWE-bench上的表现也会因这个框架而有很大差异。

还有许多其他用于评估大语言模型编程能力的基准测试，但SWE-bench因其几个原因而变得受欢迎：

1. 它使用实际项目中的真实工程任务，而不是竞赛或面试式问题；
1. 它尚未达到饱和状态——还有很大的改进空间。目前还没有模型在 SWE-bench Verified 上完成度超过 50%，不过在撰写本文时，更新后的 Claude 3.5 Sonnet 已完成度为 49%；
1. 它衡量的是整个“代理”系统，而非单个模型。开源开发者和初创企业在优化框架方面取得了巨大成功，从而显著提升了同一模型的性能。

请注意，原始的 SWE-bench 数据集包含一些在没有 GitHub 问题之外的额外上下文的情况下无法解决的任务（例如，关于返回特定错误信息的任务）。[SWE-bench-Verified](https://openai.com/index/introducing-swe-bench-verified/) 是 SWE-bench 中的 500 个问题子集，经过人类审核以确保可解决，因此能最清晰地衡量编码代理的性能。这就是我们在本文中会引用的基准测试。

## 实现最先进水平

### 工具使用代理

我们为优化后的Claude 3.5 Sonnet创建代理框架的设计理念是，尽可能给予语言模型自身更多的控制权，并保持框架的简洁性。该代理包含提示词、用于执行Bash命令的Bash工具以及用于查看和编辑文件和目录的编辑工具。我们会持续采样，直到模型认为任务完成，或者超过其20万上下文长度限制。这种框架让模型能够自行判断如何解决问题，而不是被硬编码成特定的模式或工作流程。

提示框概述了模型的建议方法，但长度适中且内容不过于详细，适合此任务。模型可以自由选择每一步的执行方式，而非遵循严格的、明确的过渡步骤。如果您不介意token的影响，明确鼓励模型生成长回答会有所帮助。

以下代码展示了我们代理框架中的提示框：

```plaintext
$69
```

模型的第一个工具执行Bash命令。其模式很简单，只需提供要在环境中运行的命令即可。然而，该工具的描述更为重要，它包含了更详细的指导，包括输入转义、无法访问互联网以及如何在后台运行命令等。

接下来，我们展示Bash工具的规范说明：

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

模型的第二个工具（编辑工具）要复杂得多，它包含了模型查看、创建和编辑文件所需的所有功能。同样，我们的工具描述中包含了关于如何使用该工具的详细信息。

我们在这些工具的描述和规格上投入了大量精力，涵盖了各种代理任务。我们进行了测试，以发现模型可能误解规格的情况或使用工具时可能出现的问题，然后修改了描述以预防这些问题。我们认为，在设计模型工具界面方面应该投入更多的关注，就像为人类设计工具界面需要大量关注一样。

以下代码展示了我们的编辑工具的描述：

```plaintext
$6a
```

我们提升性能的一种方法是让工具具备“防错误”功能。例如，有时模型在代理离开根目录后可能会出错，导致相对文件路径不正确。为了防止这种情况，我们让工具始终要求使用绝对路径。

我们尝试了多种不同的策略来指定对现有文件的编辑操作，其中字符串替换的可靠性最高。在这种方法中，模型指定`old_str`将被`new_str`替换到给定文件中。只有当`old_str`恰好有一个匹配项时，替换才会发生。如果匹配项多于或少于一个，模型会收到相应的错误信息以便重新尝试。

我们的编辑工具的规范如下所示：

```plaintext
$6b
```

## 结果

通常而言，升级后的 Claude 3.5 Sonnet 在推理、编码和数学能力方面都优于我们之前的模型以及[之前的最先进模型](https://solverai.com/)。它还展现了更好的代理能力：各种工具和框架有助于充分发挥这些提升后的能力。

| 模型 | **Claude 3.5 Sonnet（新版本）** | 之前的最先进模型 | Claude 3.5 Sonnet（旧版本） | Claude 3 Opus |
|---|---|---|---|---|
| SWE-bench验证分数 | 49% | 45% | 33% | 22% |

*使用这一代理框架的一些模型在SWE-bench Verified上的分数。*

## 代理行为示例

为了运行基准测试，我们使用了[SWE-Agent](https://swe-agent.com/)框架作为我们代理代码的基础。在下面的日志中，我们将代理的文本输出、工具调用和工具响应分别呈现为THOUGHT、ACTION和OBSERVATION，尽管我们没有限制模型的固定顺序。

下面的代码块将展示Sonnet 3.5解决SWE-bench问题的典型案例。

在第一个模块中，你可以看到提供给模型的初始提示的一部分，其中 `{pr_description}` 填入了SWE-bench任务中的实际值。重要的是，该任务包含问题复现步骤，这将为模型提供一个有价值的调查起点。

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

模型做出回应，首先使用编辑工具查看仓库结构。你可以在“思考”和“行动”部分看到模型的文本输出和工具调用参数，在“观察”部分可以看到部分工具输出：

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

现在模型对仓库结构有了更好的理解，它使用编辑工具创建了一个新脚本，用于复现问题并测试其修复方案：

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

然后，模型使用Bash工具执行自己编写的脚本，成功复现了任务中的问题：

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

从此以后，模型使用编辑工具修改仓库中的源代码，然后重新运行脚本以验证更改是否解决了问题：

```plaintext
$6c
```

在这个具体例子中，模型经过12步操作后决定可以提交。随后任务测试成功进行，证明模型的解决方案确实解决了问题。有些任务需要超过100次迭代后，模型才提交其解决方案；而在其他任务中，模型则不断尝试直到上下文用尽为止。

通过对比更新后的Claude 3.5 Sonnet与旧模型的表现，发现更新后的3.5 Sonnet更频繁地自我纠正。它还表现出尝试多种不同解决方案的能力，而不是反复犯同样的错误。

## 挑战

SWE-bench Verified是一种强大的评估方法，但相比简单的单次迭代评估来说，其运行更为复杂。这些就是我们在使用它时遇到的挑战，其他AI开发者也可能遇到类似的挑战。

1. **时间长度和高token成本。**上述示例是在12步内成功完成的案例。然而，许多成功的运行需要数百次迭代，且使用了超过10万个token。更新的Claude 3.5 Sonnet却非常坚韧：只要给予足够的时间，它通常就能解决问题，但这可能会花费大量资源；
1. **评分。**在检查失败任务时，我们发现有些情况下模型表现正确，但存在环境设置问题，或者安装补丁被应用了两次的问题。解决这些系统问题对于准确评估AI代理的性能至关重要。
1. **隐藏测试。**由于模型无法看到用于评分的测试内容，它往往会“认为”自己成功了，而实际上任务却失败了。部分失败是因为模型在错误的抽象层次上解决了问题（只是临时修补而非深度重构）。其他失败则显得不太公平：它们确实解决了问题，但不符合原始任务的单元测试。
1. **多模态能力。**尽管更新的Claude 3.5 Sonnet具有出色的视觉和多模态能力，但我们没有实现其能够查看存储在文件系统中的文件或作为URL引用的文件的功能。这使得某些任务（尤其是来自Matplotlib的任务）的调试变得特别困难，也容易导致模型产生幻觉。对于开发者来说，这里肯定有容易改进的地方——SWE-bench已经推出了一个针对多模态任务的[评估项目](https://www.swebench.com/multimodal.html)。我们期待在不久的将来看到开发者使用Claude在这个评估中获得更高的分数。

升级后的Claude 3.5 Sonnet在SWE-bench Verified测试中获得了49%的评分，超过了之前的顶尖水平（45%），其优势在于简单的提示词和两种通用工具。我们相信，使用新版的Claude 3.5 Sonnet进行开发的开发者将很快找到新的、更好的方法来提高SWE-bench分数，超越我们最初展示的效果。
---

## 致谢

Erik Schluntz优化了SWE-bench代理程序并撰写了这篇博客文章。Simon Biggs、Dawn Drain和Eric Christiansen协助实施了该基准测试。Shauna Kravec、Dawn Drain、Felipe Rosso、Nova DasSarma、Ven Chandrasekaran以及许多其他人也参与了训练Claude 3.5 Sonnet以擅长代理式编码的工作。
