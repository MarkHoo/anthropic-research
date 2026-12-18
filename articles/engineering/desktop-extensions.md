---
title: "桌面扩展：Claude Desktop 的一键 MCP 服务器安装"
lang: zh
source: "https://www.anthropic.com/research/desktop-extensions"
published: 2025-06-26
updated: 2026-10-13T18:13:32Z
categories: ["engineering"]
tags: ["Model Context Protocol", "Claude apps", "Open source", "Tool use", "Claude for Enterprise"]
---

# 桌面扩展：Claude Desktop 的一键 MCP 服务器安装

> 发布时间：2025-06-26 ｜ 分类：工程

**摘要：** 今天，我们推出Desktop Extensions——一种新的包装格式，使得安装MCP服务器变得像点击按钮一样简单。

> 原文：[https://www.anthropic.com/research/desktop-extensions](https://www.anthropic.com/research/desktop-extensions)

**文件扩展名更新**（2025-09-11）

Claude Desktop Extensions 现在使用 .mcpb（MCP 捆绑包）文件扩展名而不是 .dxt。现有的 .dxt 扩展名将继续有效，但我们建议开发人员使用 .mcpb 来扩展新的扩展名。所有功能保持不变 - 这纯粹是命名约定更新。

---

当我们去年发布模型上下文协议 (MCP) 时，我们看到开发人员构建了令人惊叹的本地服务器，使 Claude 能够访问从文件系统到数据库的所有内容。但我们不断听到同样的反馈：安装太复杂。用户需要开发工具，必须手动编辑配置文件，并且经常陷入依赖问题。

今天，我们推出Desktop Extensions——一种新的包装格式，使得安装MCP服务器变得像点击按钮一样简单。

## 解决 MCP 安装问题

本地 MCP 服务器为 Claude Desktop 用户释放强大的功能。它们可以与本地应用程序交互、访问私有数据并与开发工具集成，同时将数据保留在用户的计算机上。然而，当前的安装过程存在很大的障碍：

- **所需的开发者工具**：用户需要安装 Node.js、Python 或其他运行时
- **手动配置**：每个服务器都需要编辑JSON配置文件
- **依赖管理**：用户必须解决包冲突和版本不匹配的问题
- **无发现机制**：查找有用的 MCP 服务器需要搜索 GitHub
- **更新复杂性**：保持服务器最新意味着手动重新安装

这些摩擦点意味着 MCP 服务器尽管功能强大，但对于非技术用户来说仍然基本上无法访问。

## 桌面扩展简介

桌面扩展（`.mcpb` 文件）通过将整个 MCP 服务器（包括所有依赖项）捆绑到单个可安装包中来解决这些问题。以下是对用户的更改：

**之前：**

```
# Install Node.js first 
npm install -g @example/mcp-server 
# Edit ~/.claude/claude_desktop_config.json manually 
# Restart Claude Desktop 
# Hope it works
```

**之后：**

1. 下载`.mcpb`文件
1. 双击用Claude Desktop打开
1. 点击“安装”

就是这样。没有终端，没有配置文件，没有依赖冲突。

## 架构概述

桌面扩展是一个 zip 存档，其中包含本地 MCP 服务器以及 `manifest.json`，它描述了 Claude Desktop 和其他支持桌面扩展的应用程序需要了解的所有内容。

```
$69
```

桌面扩展中唯一需要的文件是manifest.json。 Claude Desktop 可以处理所有的复杂性：

- **内置运行时**：我们将 Node.js 与 Claude Desktop 一起提供，消除了外部依赖
- **自动更新**：当有新版本可用时，扩展会自动更新
- **安全存储机密**：如API密钥这样的敏感配置信息存储在操作系统密钥链中

清单文件包含人类可读的信息（如名称、描述或作者），功能说明（工具、提示语），用户配置以及运行要求。大多数字段都是可选的，因此最小版本相当简短，不过实际上，我们期望所有三种支持的扩展类型（Node.js、Python和传统二进制/可执行文件）都能包含文件：

```
$6a
```

[清单规范中提供了许多便利选项](https://github.com/anthropics/dxt/blob/main/MANIFEST.md)，旨在简化本地 MCP 服务器的安装和配置。服务器配置对象的定义方式可以为模板文字形式的用户定义配置以及特定于平台的覆盖留出空间。扩展开发人员可以详细定义他们想要从用户收集什么样的配置。

让我们看一下清单如何帮助配置的具体示例。在下面的清单中，开发人员声明用户需要提供`api_key`。在用户提供该值之前，Claude 不会启用扩展，将其自动保存在操作系统的秘密保管库中，并在启动服务器时以用户提供的值透明地替换 `$${user_config.api_key}`。同样，`$${__dirname}`将替换为扩展解压目录的完整路径。

```
{
  "mcpb_version": "0.1",
  "name": "my-extension",
  "version": "1.0.0",
  "description": "A simple MCP extension",
  "author": {
    "name": "Extension Author"
  },
  "server": {
    "type": "node",
    "entry_point": "server/index.js",
    "mcp_config": {
      "command": "node",
      "args": ["${__dirname}/server/index.js"],
      "env": {
        "API_KEY": "${user_config.api_key}"
      }
    }
  },
  "user_config": {
    "api_key": {
      "type": "string",
      "title": "API Key",
      "description": "Your API key for authentication",
      "sensitive": true,
      "required": true
    }
  }
}
```

包含大多数可选字段的完整 `manifest.json` 可能如下所示：

```
$6b
```

要查看扩展和清单，请参阅[MCPB 存储库中的示例](https://github.com/anthropics/dxt/tree/main/examples)。

`manifest.json` 中所有必填和可选字段的完整规范可以作为我们的[开源工具链](https://github.com/anthropics/dxt/blob/main/MANIFEST.md)的一部分找到。

## 构建您的第一个扩展

让我们逐步了解如何将现有 MCP 服务器打包为桌面扩展。我们将使用一个简单的文件系统服务器作为示例。

### 第 1 步：创建清单

首先，初始化服务器的清单：

```
npx @anthropic-ai/mcpb init
```

该交互式工具会询问您的服务器并生成完整的manifest.json。如果您想快速运行到最基本的 manifest.json，您可以使用 --yes 参数运行该命令。

### 第 2 步：处理用户配置

如果您的服务器需要用户输入（例如 API 密钥或允许的目录），请在清单中声明：

```
"user_config": {
  "allowed_directories": {
    "type": "directory",
    "title": "Allowed Directories",
    "description": "Directories the server can access",
    "multiple": true,
    "required": true,
    "default": ["${HOME}/Documents"]
  }
}
```

Claude桌面将：

- 显示用户友好的配置 UI
- 在启用扩展之前验证输入
- 安全存储敏感值
- 根据开发人员配置，将配置作为参数或环境变量传递到服务器

在下面的示例中，我们将用户配置作为环境变量传递，但也可以作为参数传递。

```
"server": {
   "type": "node",
   "entry_point": "server/index.js",
   "mcp_config": {
   "command": "node",
   "args": ["${__dirname}/server/index.js"],
   "env": {
      "ALLOWED_DIRECTORIES": "${user_config.allowed_directories}"
   }
   }
}
```

### 步骤3：打包扩展程序

将所有内容打包到一个 `.mcpb`文件中：

```
npx @anthropic-ai/mcpb pack
```

此命令：

1. 会验证您的清单文件
1. 生成 `.mcpb`归档文件

### 步骤4：本地测试

将 `.mcpb`文件拖入 Claude Desktop 的设置窗口中。您将看到：

- 关于您的扩展程序的易于理解的信息
- 所需的权限和配置
- 一个简单的“安装”按钮

## 高级功能

### 跨平台支持

扩展程序可以适应不同的操作系统：

```
"server": {
  "type": "node",
  "entry_point": "server/index.js",
  "mcp_config": {
    "command": "node",
    "args": ["${__dirname}/server/index.js"],
    "platforms": {
      "win32": {
        "command": "node.exe",
        "env": {
          "TEMP_DIR": "${TEMP}"
        }
      },
      "darwin": {
        "env": {
          "TEMP_DIR": "${TMPDIR}"
        }
      }
    }
  }
}
```

### 动态配置

使用模板字面量来表示运行时值：

- `$${__dirname}`：扩展程序的安装目录
- `$${user_config.key}`：用户提供的配置
- `$${HOME}, ${TEMP}`：系统环境变量

### 功能声明

帮助用户提前了解功能特性：

```
"tools": [
  {
    "name": "read_file",
    "description": "Read contents of a file"
  }
],
"prompts": [
  {
    "name": "code_review",
    "description": "Review code for best practices",
    "arguments": ["file_path"]
  }
]
```

## 扩展程序目录

我们将推出内置于 Claude Desktop 中的精选扩展目录。用户可以一键浏览、搜索和安装，无需搜索 GitHub 或审查代码。

虽然我们预计桌面扩展规范以及 Claude 在 macOS 和 Windows 中的实现会随着时间的推移而不断发展，但我们期待看到可以使用扩展以创造性的方式扩展 Claude 功能的多种方式。

要提交您的扩展：

1. 确保遵循提交表格中的指南
1. 跨 Windows 和 macOS 进行测试
1. [提交您的附加信息](https://docs.google.com/forms/d/14_Dmcig4z8NeRMB_e7TOyrKzuZ88-BLYdLvS6LPhiZU/edit)
1. 我们的团队审查质量和安全性

## 构建开放生态系统

我们致力于MCP服务器周围的开放生态系统，相信其能被多种应用程序和服务广泛采用对社区有益。基于这一承诺，我们正在开源桌面扩展规范、工具链以及Claude在macOS和Windows上用于支持桌面扩展的架构和关键功能。我们希望MCPB格式不仅能使本地MCP服务器对Claude更具可移植性，也能适用于其他AI桌面应用。

我们正在开源：

- 完整的MCPB规范
- 打包和验证工具
- 参考实现代码
- TypeScript类型和架构

这意味着：

- **对于MCP服务器开发者**：只需一次打包，即可在支持MCPB的任何地方运行
- **对于应用程序开发者**：无需从头构建，即可添加扩展支持
- **对于用户**：在所有支持 MCP 的应用程序中获得一致的体验

该规范和工具链特意将版本定为 0.1，因为我们期待与更大的社区合作来发展和更改格式。我们期待您的来信。

## 安全和企业考虑因素

我们知道扩展会带来新的安全考虑，特别是对于企业而言。我们在桌面扩展预览版中内置了多项保护措施：

### 对于用户

- 敏感数据保留在操作系统钥匙串中
- 自动更新
- 能够审核安装了哪些扩展

### 对于企业

- 组策略 (Windows) 和 MDM (macOS) 支持
- 能够预安装批准的扩展
- 将特定扩展程序或发布者列入黑名单
- 完全禁用扩展目录
- 部署私有扩展目录

有关如何管理组织内的扩展程序的详细信息，请参阅我们的[文档](https://support.anthropic.com/en/articles/10949351-getting-started-with-model-context-protocol-mcp-on-claude-for-desktop)。

## 开始使用

准备好构建您自己的扩展了吗？开始方法如下：

**对于 MCP 服务器开发人员**：查看我们的[开发人员文档](https://github.com/anthropics/dxt) – 或通过在本地 MCP 服务器目录中运行以下命令来直接深入了解：

```
npm install -g @anthropic-ai/mcpb
mcpb init
mcpb pack
```

**对于 Claude Desktop 用户**：更新到最新版本并在“设置”中查找“扩展”部分

**对于企业**：查看我们的企业文档以了解部署选项

## 使用Claude Code构建

在Anthropic内部，我们发现Claude非常擅长在最少干预的情况下构建扩展功能。如果您也想使用Claude Code，我们建议您简要说明您希望扩展功能实现的功能，然后向提示词中添加以下上下文：

```
$6c
```

## 结论

桌面扩展功能代表了用户与本地AI工具互动方式的根本性变化。通过消除安装障碍，我们使强大的MCP服务器能够被所有人使用——而不仅仅是开发者。

内部，我们使用桌面扩展来共享高度实验性的MCP服务器——有些很有趣，有些则很有用。一个团队进行了实验，以了解我们的模型在直接连接到GameBoy时能达到什么水平，这与我们的[“Claude玩宝可梦”研究](https://www.anthropic.com/news/visible-extended-thinking)类似。我们使用桌面扩展打包了一个扩展程序，该程序可以打开流行的[PyBoy](https://github.com/Baekalfen/PyBoy) GameBoy模拟器，让Claude能够控制它。我们认为，有许多机会可以将模型的功能与用户已经在本地机器上的工具、数据和应用程序结合起来。

![A desktop showing the PyBoy MCP with Super Mario Land start screen](../../media/7e300ce9a924.webp)

我们迫不及待想看到你们构建的内容。同样的创造力让我们能够推出数千个MCP服务器，现在只需一次点击就能触及数百万用户。准备好分享你的MCP服务器了吗？[提交你的扩展程序进行审核](https://forms.gle/tyiAZvch1kDADKoP9)。

> **想了解更多吗？**
> 通过Anthropic Academy的课程掌握API开发、模型上下文协议和Claude Code技能。完成课程后可获得证书。
> [探索课程](https://anthropic.skilljar.com/)
