---
title: "MCP下的代码执行：构建更高效的智能体"
lang: zh
source: "https://www.anthropic.com/research/code-execution-with-mcp"
published: 2025-11-04
updated: 2026-10-18T21:26:15Z
categories: ["engineering"]
tags: ["Model Context Protocol", "Context engineering", "Agents", "Tool use", "Coding"]
---

# MCP下的代码执行：构建更高效的智能体

> 发布时间：2025-11-04 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/code-execution-with-mcp](https://www.anthropic.com/research/code-execution-with-mcp)

[模型上下文协议（MCP）](https://modelcontextprotocol.io/)是一种用于连接人工智能代理与外部系统的开放标准。传统上，将代理与工具和数据连接需要为每一对进行定制集成，这导致了分裂和重复工作，使得真正互联的系统难以扩展。MCP提供了一个通用协议——开发者只需在代理中一次实现MCP，就能解锁整个集成生态系统。

自2024年11月推出MCP以来，其采用速度非常快：社区已经构建了数千个[MCP服务器](https://github.com/modelcontextprotocol/servers)，多种[SDK](https://modelcontextprotocol.io/docs/sdk)适用于所有主要编程语言，行业已经将MCP作为连接代理与工具及数据的默认标准。

如今，开发人员通常会构建能够访问数十台 MCP 服务器上的数百或数千种工具的代理。然而，随着连接工具数量的增长，预先加载所有工具定义并通过上下文窗口传递中间结果会减慢代理速度并增加成本。

在本博客中，我们将探讨代码执行如何使代理能够更有效地与 MCP 服务器交互，在使用更少令牌的同时处理更多工具。

## 工具过度消耗代币会导致代理效率降低

随着 MCP 使用规模的扩大，有两种常见模式可能会增加代理成本和延迟：

1. 工具定义使上下文窗口过载；
1. 中间工具结果消耗额外的令牌。

### 1. 工具定义使上下文窗口超载

大多数 MCP 客户端将所有工具定义直接加载到上下文中，使用直接工具调用语法将它们暴露给模型。这些工具定义可能如下所示：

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

工具描述占用更多上下文窗口空间，增加响应时间和成本。如果代理连接到数千个工具，他们在读取请求之前需要处理数十万个令牌。

### 2. 中间工具结果消耗额外代币

大多数MCP客户端允许模型直接调用MCP工具。例如，您可能会询问您的代理：“从 Google 云端硬盘下载我的会议记录并将其附加给 Salesforce 领导。”

该模型将进行如下调用：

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

每个中间结果都必须通过模型处理。在这个例子中，完整的调用记录会经过两次处理。对于2小时的销售会议，这意味着需要处理额外的50,000个标记。更大的文档可能会超出上下文窗口限制，从而破坏工作流程。

对于大文档或复杂的数据结构，模型在工具调用之间复制数据时更容易出错。

![MCP客户端将工具定义加载到模型的上下文窗口中，并安排一个消息循环，其中每次工具调用和结果都在操作之间通过模型进行处理。](../../media/9bfdf3607821.webp)

*MCP客户端将工具定义加载到模型的上下文窗口中，并安排一个消息循环，其中每次工具调用和结果都在操作之间通过模型进行处理。*

## 使用MCP执行代码可以提高上下文效率

随着代码执行环境在代理中越来越常见，一种解决方案是将MCP服务器作为代码API提供，而不是直接调用工具。然后，代理可以编写代码与MCP服务器交互。这种方法解决了两个问题：代理只能加载所需的工具，并在执行环境中处理数据，然后再将结果返回给模型。

有多种实现方式。一种方法是从连接的MCP服务器生成所有可用工具的文件树。以下是使用TypeScript的实现示例：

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

我们上面的Google Drive到Salesforce示例就变成了代码：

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

代理通过探索文件系统来发现工具：列出`./servers/ `目录以查找可用服务器（如`google-drive`和`salesforce`），然后读取其所需的特定工具文件（如`getDocument.ts`和`updateRecord.ts`）以了解每个工具的接口。这使得代理仅加载当前任务所需的定义。这将令牌使用量从 150,000 个令牌减少到 2,000 个令牌，节省了 98.7% 的时间和成本**。**

Cloudflare [发布了类似的发现](https://blog.cloudflare.com/code-mode/)，将 MCP 的代码执行称为“代码模式”。核心见解是相同的：LLM 擅长编写代码，开发人员应该利用这一优势来构建能够更有效地与 MCP 服务器交互的代理。

## 使用 MCP 执行代码的好处

使用 MCP 执行代码使代理能够通过按需加载工具、在数据到达模型之前过滤数据以及在一个步骤中执行复杂的逻辑来更有效地使用上下文。使用这种方法还具有安全性和状态管理优势。

### 渐进式披露

模型非常擅长导航文件系统。将工具呈现为文件系统上的代码允许模型按需读取工具定义，而不是预先读取它们。

或者，可以在服务器中添加`search_tools`工具来查找相关定义。例如，当使用上面使用的假设 Salesforce 服务器时，代理会搜索“salesforce”并仅加载当前任务所需的工具。在`search_tools`工具中包含一个详细级别参数，允许代理选择所需的详细级别（例如仅名称、名称和描述，或带有模式的完整定义），也有助于代理保存上下文并有效地查找工具。

### 上下文有效的工具结果

在处理大型数据集时，代理可以在返回结果之前过滤和转换代码中的结果。考虑获取一个 10,000 行的电子表格：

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

代理看到的是 5 行而不是 10,000 行。类似的模式适用于聚合、跨多个数据源的联接或提取特定字段，所有这些都不会使上下文窗口膨胀。

#### 更强大且上下文高效的控制流

循环、条件和错误处理可以使用熟悉的代码模式来完成，而不是链接单个工具调用。例如，如果您需要 Slack 中的部署通知，代理可以编写：

```
let found = false;
while (!found) {
  const messages = await slack.getChannelHistory({ channel: 'C123456' });
  found = messages.some(m => m.text.includes('deployment complete'));
  if (!found) await new Promise(r => setTimeout(r, 5000));
}
console.log('Deployment notification received');
```

这种方法比通过代理循环在 MCP 工具调用和睡眠命令之间交替进行更有效。

此外，能够写出执行的条件树还可以节省“第一个令牌的时间”延迟：代理可以让代码执行环境执行此操作，而不必等待模型评估 if 语句。

### 隐私保护操作

当代理使用 MCP 执行代码时，中间结果默认保留在执行环境中。这样，代理只能看到您显式记录或返回的内容，这意味着您不希望与模型共享的数据可以流经您的工作流程，而无需进入模型的上下文。

对于更敏感的工作负载，代理工具可以自动标记敏感数据。例如，假设您需要将客户联系详细信息从电子表格导入 Salesforce。代理人写道：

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

MCP 客户端在数据到达模型之前拦截数据并标记 PII：

```
// What the agent would see, if it logged the sheet.rows:
[
  { salesforceId: '00Q...', email: '[EMAIL_1]', phone: '[PHONE_1]', name: '[NAME_1]' },
  { salesforceId: '00Q...', email: '[EMAIL_2]', phone: '[PHONE_2]', name: '[NAME_2]' },
  ...
]
```

然后，当数据在另一个 MCP 工具调用中共享时，它将通过 MCP 客户端中的查找进行去标记化。真实的电子邮件地址、电话号码和姓名从 Google Sheets 流向 Salesforce，但绝不会通过模型。这可以防止代理意外记录或处理敏感数据。你也可以使用这个来定义确定性安全规则，选择数据可以流入和流出的位置。

### 状态持久性与技能

通过文件系统访问进行代码执行，使代理能够在操作过程中保持状态。代理可以将中间结果写入文件，从而能够继续工作并跟踪进度：

```
const leads = await salesforce.query({ 
  query: 'SELECT Id, Email FROM Lead LIMIT 1000' 
});
const csvData = leads.map(l => `${l.Id},${l.Email}`).join('\n');
await fs.writeFile('./workspace/leads.csv', csvData);

// Later execution picks up where it left off
const saved = await fs.readFile('./workspace/leads.csv', 'utf-8');
```

代理也可以将自己的代码作为可复用函数保留下来。一旦代理为某个任务编写出有效的代码，就可以保存该实现以便将来使用：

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

这与[技能](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)的概念密切相关，技能文件夹包含了可重用的指令、脚本和资源，帮助模型在特定任务上提升性能。将SKILL.md文件添加到这些保存的函数中，可以创建出结构化的技能，模型可以引用和使用它们。随着时间的推移，这使得你的智能体能够构建出更高层次的能力工具箱，从而完善其有效运作所需的框架。

请注意，代码执行本身会带来复杂性。运行代理生成的代码需要一个安全的执行环境，包括适当的[沙箱环境](https://www.anthropic.com/engineering/claude-code-sandboxing)、资源限制和监控机制。这些基础设施要求增加了运营负担和安全考虑因素，而工具调用则避免了这些问题。代码执行的优势——减少令牌成本、降低延迟以及改善工具组合——应与这些实施成本进行权衡。

## 总结

MCP为代理与多种工具和系统连接提供了基础协议。然而，一旦连接了太多服务器，工具定义和结果可能会消耗大量令牌，从而降低代理的效率。

尽管这里的许多问题感觉很新奇——上下文管理、工具组合、状态持久性——但他们已经从软件工程中找到了已知的解决方案。代码执行将这些已建立的模式应用于代理，让它们使用熟悉的编程结构更有效地与 MCP 服务器交互。如果您实施此方法，我们鼓励您与 [MCP 社区](https://modelcontextprotocol.io/community/communication)分享您的发现。
---

## 致谢

本文由亚当·琼斯和康纳·凯利撰写。感谢 Jeremy Fox、Jerome Swannack、Stuart Ritchie、Molly Vorwerck、Matt Samuels 和 Maggie Vo 对本文草稿的反馈。
