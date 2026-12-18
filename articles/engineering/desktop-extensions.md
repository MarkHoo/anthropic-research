---
title: "桌面扩展：为 Claude Desktop 一键安装 MCP 服务器"
lang: zh
source: "https://www.anthropic.com/research/desktop-extensions"
published: 2025-06-26
updated: 2026-10-13T18:13:32Z
categories: ["engineering"]
tags: ["Model Context Protocol", "Claude apps", "Open source", "Tool use", "Claude for Enterprise"]
---

# 桌面扩展：为 Claude Desktop 一键安装 MCP 服务器

> 发布时间：2025-06-26 ｜ 分类：工程

**摘要：** 今天，我们推出桌面扩展——一种新的打包格式，让安装 MCP 服务器简单到点一下按钮。

> 原文：[https://www.anthropic.com/research/desktop-extensions](https://www.anthropic.com/research/desktop-extensions)

**文件扩展名更新**（2025-09-11）

Claude 桌面扩展现在使用 .mcpb（MCP Bundle）文件扩展名，取代 .dxt。现有 .dxt 扩展仍可继续工作，但我们建议开发者今后为新扩展使用 .mcpb。所有功能保持不变——这纯粹是一次命名约定更新。

---

去年我们发布模型上下文协议（MCP）时，看到开发者构建出很棒的本地服务器，让 Claude 得以访问从文件系统到数据库的一切。但我们不断听到同样的反馈：安装太复杂。用户需要开发者工具、不得不手动编辑配置文件，还常被依赖问题卡住。

今天，我们推出桌面扩展——一种新的打包格式，让安装 MCP 服务器简单到点一下按钮。

## 解决 MCP 安装问题

本地 MCP 服务器为 Claude Desktop 用户解锁强大能力。它们可以与本地应用交互、访问私有数据、与开发工具集成——同时让数据留在用户机器上。然而，当前安装流程制造了显著障碍：

- **需要开发者工具**：用户得装好 Node.js、Python 或其他运行时
- **手动配置**：每个服务器都要编辑 JSON 配置文件
- **依赖管理**：用户必须解决包冲突与版本不匹配
- **没有发现机制**：找有用的 MCP 服务器得去 GitHub 上搜
- **更新繁琐**：让服务器保持最新意味着手动重装

这些摩擦点意味着，MCP 服务器尽管强大，对非技术用户而言基本仍不可及。

## 推出桌面扩展

桌面扩展（`.mcpb` 文件）通过把整个 MCP 服务器——连同全部依赖——打包进单个可安装包来解决这些问题。对用户而言变化如下：

**此前：**

```
# Install Node.js first 
npm install -g @example/mcp-server 
# Edit ~/.claude/claude_desktop_config.json manually 
# Restart Claude Desktop 
# Hope it works
```

**此后：**

1. 下载一个 `.mcpb` 文件
1. 双击用 Claude Desktop 打开
1. 点击「安装」

就这样。没有终端、没有配置文件、没有依赖冲突。

## 架构概览

桌面扩展是一个 zip 归档，内含本地 MCP 服务器以及一个 `manifest.json`，后者描述 Claude Desktop 与其他支持桌面扩展的应用所需知道的一切。

```
$69
```

桌面扩展中唯一必需的文件是 manifest.json。Claude Desktop 处理全部复杂性：

- **内置运行时**：我们随 Claude Desktop 一同交付 Node.js，省去外部依赖
- **自动更新**：有新版本可用时扩展自动更新
- **安全的密钥**：像 API 密钥这类敏感配置存放在操作系统钥匙串中

清单包含人类可读信息（如名称、描述、作者）、功能声明（工具、提示词）、用户配置与运行时要求。大多数字段可选，因此最小版本相当短，不过实践中，我们预期三种受支持的扩展类型（Node.js、Python 以及传统二进制／可执行文件）都会包含文件：

```
$6a
```

清单规范中[提供了](https://github.com/anthropics/dxt/blob/main/MANIFEST.md)若干便利选项，旨在让本地 MCP 服务器的安装与配置更轻松。服务器配置对象的定义方式，既为用户以模板字面量形式自定义配置留出空间，也为平台特定的覆盖留出空间。扩展开发者可详细定义想从用户那里收集哪类配置。

来看一个清单如何辅助配置的具体例子。在下面的清单里，开发者声明用户需要提供一个 `api_key`。在用户提供该值之前，Claude 不会启用扩展；随后自动把它保存在操作系统的秘密保管库中，并在启动服务器时把 `$${user_config.api_key}` 透明替换为用户所提供的值。类似地，`$${__dirname}` 会被替换为扩展解包目录的完整路径。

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

一份含多数可选字段的完整 `manifest.json` 可能长这样：

```
$6b
```

要查看扩展与清单，请[参考 MCPB 仓库中的示例](https://github.com/anthropics/dxt/tree/main/examples)。

`manifest.json` 中所有必填与可选字段的完整规范，可在我们的[开源工具链](https://github.com/anthropics/dxt/blob/main/MANIFEST.md)中找到。

## 构建你的第一个扩展

我们来走一遍把已有 MCP 服务器打包成桌面扩展的流程，以一个简单的文件系统服务器为例。

### 第 1 步：创建清单

首先，为你的服务器初始化一份清单：

```
npx @anthropic-ai/mcpb init
```

这个交互式工具会询问你的服务器情况，生成一份完整的 manifest.json。若想速通到最基本的 manifest.json，可以带 --yes 参数运行该命令。

### 第 2 步：处理用户配置

若你的服务器需要用户输入（如 API 密钥或允许的目录），就在清单里声明：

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

Claude Desktop 会：

- 显示用户友好的配置界面
- 在启用扩展前校验输入
- 安全存放敏感值
- 按开发者配置，把配置以参数或环境变量形式传给你的服务器

在下面的例子里，我们把用户配置作为环境变量传入，但它也可以是一个参数。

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

### 第 3 步：打包扩展

把一切捆成一个 `.mcpb` 文件：

```
npx @anthropic-ai/mcpb pack
```

该命令会：

1. 校验你的清单
1. 生成 `.mcpb` 归档

### 第 4 步：本地测试

把 `.mcpb` 文件拖进 Claude Desktop 的设置窗口。你会看到：

- 关于你的扩展的人类可读信息
- 所需权限与配置
- 一个简单的「安装」按钮

## 进阶特性

### 跨平台支持

扩展可以适配不同操作系统：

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

用模板字面量表示运行时值：

- `$${__dirname}`：扩展的安装目录
- `$${user_config.key}`：用户提供的配置
- `$${HOME}, ${TEMP}`：系统环境变量

### 功能声明

帮助用户事先理解能力：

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

## 扩展目录

我们发布时会在 Claude Desktop 内置一个精选扩展目录。用户可浏览、搜索并一键安装——不必去 GitHub 搜，也不必审查代码。

虽然我们预期桌面扩展规范，以及 macOS 与 Windows 版 Claude 中的实现都会随时间演进，但我们期待看到扩展以各种富有创意的方式被用来拓展 Claude 的能力。

提交你的扩展：

1. 确保它符合提交表单中的指南
1. 在 Windows 与 macOS 上跨端测试
1. [提交你的扩展](https://docs.google.com/forms/d/14_Dmcig4z8NeRMB_e7TOyrKzuZ88-BLYdLvS6LPhiZU/edit)
1. 我们的团队会就质量与安全做审核

## 构建开放生态

我们致力于 MCP 服务器周围的开放生态，并相信它能被多个应用与服务普遍采用这件事已让社区受益。本着这一承诺，我们正开源桌面扩展规范、工具链，以及 macOS 与 Windows 版 Claude 用来实现自身桌面扩展支持的 schema 与关键函数。我们希望 MCPB 格式不只是让本地 MCP 服务器对 Claude 更可移植，也能惠及其他 AI 桌面应用。

我们开源的内容：

- 完整的 MCPB 规范
- 打包与校验工具
- 参考实现代码
- TypeScript 类型与 schema

这意味着：

- **对 MCP 服务器开发者**：打包一次，在任何支持 MCPB 的地方运行
- **对应用开发者**：无需从零构建即可加入扩展支持
- **对用户**：在所有支持 MCP 的应用里获得一致体验

规范与工具链特意定为 0.1 版，因为我们期待与更广泛的社区一起演进、改变这一格式。我们期待听到你的声音。

## 安全与企业考量

我们理解扩展带来新的安全考量，对企业尤甚。在桌面扩展的预览发布中，我们已内置若干保障：

### 对用户

- 敏感数据留在操作系统钥匙串中
- 自动更新
- 可审计已安装哪些扩展

### 对企业

- 支持组策略（Windows）与 MDM（macOS）
- 可预装获批的扩展
- 可拉黑特定扩展或发布者
- 可彻底禁用扩展目录
- 可部署私有扩展目录

关于如何在组织内管理扩展的更多信息，参见我们的[文档](https://support.anthropic.com/en/articles/10949351-getting-started-with-model-context-protocol-mcp-on-claude-for-desktop)。

## 开始使用

准备好构建自己的扩展？从这里开始：

**对 MCP 服务器开发者**：查阅我们的[开发者文档](https://github.com/anthropics/dxt)——或直接在你本地 MCP 服务器目录里运行以下命令上手：

```
npm install -g @anthropic-ai/mcpb
mcpb init
mcpb pack
```

**对 Claude Desktop 用户**：更新到最新版本，在设置里找「扩展」区

**对企业**：查阅我们的企业文档了解部署选项

## 用 Claude Code 构建

在 Anthropic 内部，我们发现 Claude 很擅长在极少干预下构建扩展。如果你也想用 Claude Code，我们建议先简要说明你希望扩展做什么，再把以下上下文加进提示词：

```
$6c
```

## 结论

桌面扩展代表着用户与本地 AI 工具交互方式的一次根本转变。通过消除安装摩擦，我们让强大的 MCP 服务器对每个人都可及——而不只是开发者。

在内部，我们用桌面扩展来分享高度实验性的 MCP 服务器——有些好玩，有些实用。 有一个团队试验我们的模型直接连到 GameBoy 时能走多远，类似我们的[「Claude 玩 Pokémon」研究](https://www.anthropic.com/news/visible-extended-thinking)。我们用桌面扩展打包了单个扩展，打开流行的 [PyBoy](https://github.com/Baekalfen/PyBoy) GameBoy 模拟器并让 Claude 接管。我们相信，把模型能力连到用户本机已有的工具、数据与应用上，存在无数机会。

![A desktop showing the PyBoy MCP with Super Mario Land start screen](../../media/7e300ce9a924.webp)

我们迫不及待想看到你构建的东西。那份曾带来数千个 MCP 服务器的创造力，如今只需一次点击就能触达数百万用户。准备好分享你的 MCP 服务器了吗？[提交你的扩展以供审核](https://forms.gle/tyiAZvch1kDADKoP9)。

> **想了解更多？**
> Master API development, Model Context Protocol, and Claude Code with courses on Anthropic Academy. Earn certificates upon completion.
> [探索课程](https://anthropic.skilljar.com/)
