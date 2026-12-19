---
title: "用 MCP 实现代码执行：构建更高效的智能体"
lang: zh
source: "https://www.anthropic.com/research/code-execution-with-mcp"
published: 2025-11-04
updated: 2026-10-18T21:26:15Z
categories: ["engineering"]
tags: ["Model Context Protocol", "Context engineering", "Agents", "Tool use", "Coding"]
---

# 用 MCP 实现代码执行：构建更高效的智能体

> 发布时间：2025-11-04 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/code-execution-with-mcp](https://www.anthropic.com/research/code-execution-with-mcp)

[模型上下文协议（MCP）](https://modelcontextprotocol.io/)是把 AI 智能体连接到外部系统的开放标准。过去，把智能体接到工具和数据上，每一对组合都要做一次定制集成，由此产生的碎片化与重复劳动，让真正互联的系统难以规模化。MCP 提供了一套通用协议——开发者只需在智能体里实现一次 MCP，就能解锁整个集成生态。

自 2024 年 11 月发布 MCP 以来，普及速度很快：社区已经构建了数千个 [MCP 服务器](https://github.com/modelcontextprotocol/servers)，所有主流编程语言都有 [SDK](https://modelcontextprotocol.io/docs/sdk)，业界也把 MCP 当作连接智能体与工具、数据的事实标准。

如今开发者构建的智能体，常常能跨数十个 MCP 服务器调用成百上千个工具。但随着接入工具越来越多，把全部工具定义一次性加载进来、又让中间结果穿过上下文窗口，会拖慢智能体并抬高成本。

在这篇博客里，我们会探讨代码执行如何让智能体更高效地与 MCP 服务器交互：用更少的 token 处理更多的工具。

## 工具的 token 消耗过高，会拉低智能体效率

随着 MCP 使用规模扩大，有两种常见模式会抬高智能体的成本与延迟：

1. 工具定义挤占上下文窗口；
1. 中间工具结果额外消耗 token。

### 1. 工具定义挤占上下文窗口

大多数 MCP 客户端会把所有工具定义预先直接加载进上下文，用直接工具调用的语法暴露给模型。这些工具定义大致长这样：

```
gdrive.getDocument
     Description: Retrieves a document from Google Drive
     Parameters:
                documentId (required, string): The ID of the document to retrieve
                fields (optional, string): Specific fields to return
     Returns: Document object with title, body content, metadata, permissions, etc.
```

```
salesforce.updateRecord
    Description: Updates a record in Salesforce
    Parameters:
               objectType (required, string): Type of Salesforce object (Lead, Contact,      Account, etc.)
               recordId (required, string): The ID of the record to update
               data (required, object): Fields to update with their new values
     Returns: Updated record object with confirmation
```

工具描述会占用更多上下文窗口空间，拉长响应时间、增加成本。当智能体接入数千个工具时，它在读到用户请求之前就得先处理几十万 token。

### 2. 中间工具结果额外消耗 token

大多数 MCP 客户端允许模型直接调用 MCP 工具。例如，你可能会这样要求智能体：「从 Google Drive 下载我的会议逐字稿，并附加到 Salesforce 线索里。」

模型会发起类似这样的调用：

```
TOOL CALL: gdrive.getDocument(documentId: "abc123")
        → returns "Discussed Q4 goals...\n[full transcript text]"
           (loaded into model context)

TOOL CALL: salesforce.updateRecord(
			objectType: "SalesMeeting",
			recordId: "00Q5f000001abcXYZ",
  			data: { "Notes": "Discussed Q4 goals...\n[full transcript text written out]" }
		)
		(model needs to write entire transcript into context again)
```

每个中间结果都必须经由模型。在这个例子中，完整的通话逐字稿要来回穿过模型两次。一场两小时的销售会议，可能意味着额外处理 5 万个 token。更大的文档甚至可能超出上下文窗口上限，让整个流程中断。

面对大文档或复杂数据结构，模型在不同工具调用之间搬运数据时更容易出错。

![MCP 客户端把工具定义加载进模型的上下文窗口，并编排一个消息循环：每一步操作之间，工具调用与结果都要经过模型。](../../media/9bfdf3607821.webp)

<em>MCP 客户端把工具定义加载进模型的上下文窗口，并编排一个消息循环：每一步操作之间，工具调用与结果都要经过模型。</em>

## 用 MCP 做代码执行，提升上下文效率

随着代码执行环境在智能体中越来越常见，一种解法是把 MCP 服务器呈现为代码 API，而不是直接的工具调用。智能体随后可以写代码与 MCP 服务器交互。这种做法同时解决两个难题：智能体只加载自己需要的工具，并且先在执行环境里处理数据，再把结果交回模型。

实现方式有多种。其中一种是为已连接的 MCP 服务器生成一棵包含所有可用工具的文件树。下面是用 TypeScript 的实现：

```
servers
├── google-drive
│   ├── getDocument.ts
│   ├── ... (other tools)
│   └── index.ts
├── salesforce
│   ├── updateRecord.ts
│   ├── ... (other tools)
│   └── index.ts
└── ... (other servers)
```

然后每个工具对应一个文件，大致如下：

```
// ./servers/google-drive/getDocument.ts
import { callMCPTool } from "../../../client.js";

interface GetDocumentInput {
  documentId: string;
}

interface GetDocumentResponse {
  content: string;
}

/* Read a document from Google Drive */
export async function getDocument(input: GetDocumentInput): Promise<GetDocumentResponse> {
  return callMCPTool<GetDocumentResponse>('google_drive__get_document', input);
}

```

上面那个 Google Drive 到 Salesforce 的例子就变成了这样的代码：

```
// Read transcript from Google Docs and add to Salesforce prospect
import * as gdrive from './servers/google-drive';
import * as salesforce from './servers/salesforce';

const transcript = (await gdrive.getDocument({ documentId: 'abc123' })).content;
await salesforce.updateRecord({
  objectType: 'SalesMeeting',
  recordId: '00Q5f000001abcXYZ',
  data: { Notes: transcript }
});

```

智能体通过探索文件系统来发现工具：列出 `./servers/ `目录找到可用的服务器（如 `google-drive` 和 `salesforce`），再读取它需要的具体工具文件（如 `getDocument.ts` 和 `updateRecord.ts`）以了解每个工具的接口。这让智能体只加载当前任务所需的定义。token 用量由此从 15 万降到 2000——时间和成本节省 98.7%<b>.</b>

Cloudflare [发表了类似的发现](https://blog.cloudflare.com/code-mode/)，把用 MCP 做代码执行称为「Code Mode」。核心洞见一致：LLM 擅长写代码，开发者应当利用这一长处，构建能更高效地与 MCP 服务器交互的智能体。

## 用 MCP 做代码执行的好处

用 MCP 做代码执行，让智能体按需加载工具、在数据抵达模型前先做筛选、并在单步内执行复杂逻辑，从而更高效地使用上下文。这种做法还带来安全与状态管理方面的好处。

### 渐进式披露

模型很擅长在文件系统中导航。把工具以代码形式放在文件系统上，模型就能按需读取工具定义，而不必一次性全部读完。

另一种做法是在服务器上加一个 `search_tools` 工具来查找相关定义。例如，在使用上文假想的 Salesforce 服务器时，智能体搜索「salesforce」，只加载当前任务需要的那些工具。在 `search_tools` 工具里加入一个详细级别参数，让智能体选择所需的细节程度（如仅名称、名称加描述、或含 schema 的完整定义），同样有助于节省上下文、高效定位工具。

### 上下文高效的工具结果

处理大型数据集时，智能体可以在代码里先筛选、转换结果再返回。设想抓取一张 10,000 行的电子表格：

```
// Without code execution - all rows flow through context
TOOL CALL: gdrive.getSheet(sheetId: 'abc123')
        → returns 10,000 rows in context to filter manually

// With code execution - filter in the execution environment
const allRows = await gdrive.getSheet({ sheetId: 'abc123' });
const pendingOrders = allRows.filter(row => 
  row["Status"] === 'pending'
);
console.log(`Found ${pendingOrders.length} pending orders`);
console.log(pendingOrders.slice(0, 5)); // Only log first 5 for review
```

智能体看到的是五行，而不是一万行。同样的模式也适用于聚合、跨多个数据源的连接、或提取特定字段——都不会撑大上下文窗口。

#### 更强大且上下文高效的控制流

循环、条件与错误处理可以用熟悉的代码模式完成，而不必串联一次次工具调用。例如，若需要在 Slack 里收到部署通知，智能体可以写：

```
let found = false;
while (!found) {
  const messages = await slack.getChannelHistory({ channel: 'C123456' });
  found = messages.some(m => m.text.includes('deployment complete'));
  if (!found) await new Promise(r => setTimeout(r, 5000));
}
console.log('Deployment notification received');
```

这比在智能体循环中交替进行 MCP 工具调用与 sleep 命令更高效。

此外，能写出一棵可执行的条件树，还能节省「首 token 延迟」：不必等模型去判断一个 if 语句，智能体可以让代码执行环境来做。

### 保护隐私的操作

当智能体用 MCP 做代码执行时，中间结果默认留在执行环境里。这样，智能体只能看到你显式记录或返回的内容，意味着你不希望交给模型的数据可以流经工作流，却始终不进入模型上下文。

对于更敏感的工作负载，智能体脚手架可以自动对敏感数据做标记化。例如，假设你需要把电子表格里的客户联系方式导入 Salesforce。智能体写：

```
const sheet = await gdrive.getSheet({ sheetId: 'abc123' });
for (const row of sheet.rows) {
  await salesforce.updateRecord({
    objectType: 'Lead',
    recordId: row.salesforceId,
    data: { 
      Email: row.email,
      Phone: row.phone,
      Name: row.name
    }
  });
}
console.log(`Updated ${sheet.rows.length} leads`);
```

MCP 客户端会在数据抵达模型前拦截并将个人身份信息标记化：

```
// What the agent would see, if it logged the sheet.rows:
[
  { salesforceId: '00Q...', email: '[EMAIL_1]', phone: '[PHONE_1]', name: '[NAME_1]' },
  { salesforceId: '00Q...', email: '[EMAIL_2]', phone: '[PHONE_2]', name: '[NAME_2]' },
  ...
]
```

之后，当数据在另一次 MCP 工具调用中被共享时，再由 MCP 客户端通过查表还原。真实邮箱、电话和姓名从 Google Sheets 流向 Salesforce，却从不经过模型。这可防止智能体意外记录或处理敏感数据。你也可以据此定义确定性的安全规则，决定数据可以流向何处、从何处流入。

### 状态持久化与技能

带文件系统访问的代码执行让智能体能够跨操作保持状态。智能体可以把中间结果写入文件，从而恢复工作、跟踪进度：

```
const leads = await salesforce.query({ 
  query: 'SELECT Id, Email FROM Lead LIMIT 1000' 
});
const csvData = leads.map(l => `${l.Id},${l.Email}`).join('\n');
await fs.writeFile('./workspace/leads.csv', csvData);

// Later execution picks up where it left off
const saved = await fs.readFile('./workspace/leads.csv', 'utf-8');
```

智能体还能把自己的代码持久化为可复用函数。一旦为某项任务写出可用代码，就可以把实现保存下来供日后使用：

```
// In ./skills/save-sheet-as-csv.ts
import * as gdrive from './servers/google-drive';
export async function saveSheetAsCsv(sheetId: string) {
  const data = await gdrive.getSheet({ sheetId });
  const csv = data.map(row => row.join(',')).join('\n');
  await fs.writeFile(`./workspace/sheet-${sheetId}.csv`, csv);
  return `./workspace/sheet-${sheetId}.csv`;
}

// Later, in any agent execution:
import { saveSheetAsCsv } from './skills/save-sheet-as-csv';
const csvPath = await saveSheetAsCsv('abc123');
```

这与[技能（Skills）](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)的概念紧密相关：技能是可复用的指令、脚本与资源文件夹，用来提升模型在专门任务上的表现。给这些保存下来的函数加上一个 SKILL.md 文件，就形成了模型可以引用和使用的结构化技能。随着时间推移，这让你的智能体能搭建起一套更高层能力的工具箱，逐步演化出最适合自己的脚手架。

要注意，代码执行本身也会引入复杂性。运行智能体生成的代码需要带适当[沙箱隔离](https://www.anthropic.com/engineering/claude-code-sandboxing)、资源限制与监控的安全执行环境。这些基础设施要求带来运维开销与安全考量，而直接工具调用可以避开它们。应当把代码执行的好处（更低的 token 成本、更低的延迟、更好的工具组合）与这些实现成本一并权衡。

## 总结

MCP 为智能体连接众多工具与系统提供了基础协议。但一旦接入的服务器过多，工具定义与结果就会消耗过多 token，拉低智能体效率。

尽管这里的许多问题看似新颖——上下文管理、工具组合、状态持久化——软件工程中早已有已知解法。代码执行把这些成熟模式应用到智能体上，让它们用熟悉的编程结构与 MCP 服务器更高效地交互。如果你实现了这一方案，我们鼓励你把发现分享给 [MCP 社区](https://modelcontextprotocol.io/community/communication)。
---

## 致谢

本文由 Adam Jones 与 Conor Kelly 撰写。感谢 Jeremy Fox、Jerome Swannack、Stuart Ritchie、Molly Vorwerck、Matt Samuels 与 Maggie Vo 对初稿提供反馈。
