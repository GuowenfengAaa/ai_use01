# 🏆 最受欢迎的 AI Agent 搭建框架：LangChain

## 概述

**LangChain** 是当前最主流的 AI Agent 开发框架，截至 2026 年 3 月，其月均 PyPI 下载量达到 **~2.23 亿次**，GitHub Stars 约 **134k**，远超其他框架。

LangChain 是一个用于构建由大语言模型（LLM）驱动的应用程序的开源框架，提供了标准化的组件接口、大量的第三方集成，以及用于构建复杂 Agent 工作流的 LangGraph 子框架。

---

## 核心特性

### 1. 丰富的集成生态
- **1000+ 第三方集成**：支持 OpenAI、Anthropic、Google、Azure 等几乎所有主流模型提供商
- **一行代码切换模型**：松耦合设计，轻松替换底层 LLM
- **向量数据库集成**：Pinecone、Weaviate、Chroma、Milvus 等

### 2. LangGraph — 复杂工作流引擎
- **图式工作流**：用节点（Node）和边（Edge）定义 Agent 行为
- **持久化执行**：支持 Checkpoint 持久化，Agent 中断后可恢复
- **时间旅行调试**：可回溯到任意步骤查看状态
- **Human-in-the-Loop**：内置人工审批节点

### 3. 模块化设计
| 模块 | 功能 |
|------|------|
| `langchain-core` | 基础抽象和接口 |
| `langchain-community` | 社区维护的集成 |
| `langgraph` | 有状态工作流编排 |
| `langsmith` | 可观测性、评估、调试平台 |

### 4. 核心组件
- **Chains（链）**：将多个 LLM 调用串联成流水线
- **Agents（智能体）**：LLM 自主决定使用哪些工具、以何种顺序执行
- **Tools（工具）**：搜索引擎、计算器、API 调用、数据库查询等
- **Memory（记忆）**：会话历史管理，支持多种存储后端
- **Retrievers（检索器）**：文档检索与 RAG（检索增强生成）

---

## 快速开始

### 安装

```bash
pip install langchain langchain-openai langgraph
```

### 基础示例：创建一个工具调用 Agent

```python
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langchain.tools import tool

# 1. 定义工具
@tool
def multiply(a: float, b: float) -> float:
    """将两个数字相乘"""
    return a * b

@tool
def add(a: float, b: float) -> float:
    """将两个数字相加"""
    return a + b

# 2. 初始化模型
model = ChatOpenAI(model="gpt-4o")

# 3. 创建 Agent
tools = [multiply, add]
agent = create_react_agent(model, tools)

# 4. 运行 Agent
result = agent.invoke({
    "messages": [("user", "3 乘以 4 再加 5 等于多少？")]
})

print(result["messages"][-1].content)
# 输出: 3 x 4 = 12, 12 + 5 = 17
```

### 使用 LangGraph 构建多步骤工作流

```python
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
import operator

class State(TypedDict):
    messages: Annotated[list, operator.add]
    final_result: str

def step_one(state: State) -> State:
    return {"messages": [("assistant", "步骤一完成")]}

def step_two(state: State) -> State:
    return {"messages": [("assistant", "步骤二完成")]}

def final_step(state: State) -> State:
    return {"final_result": "所有步骤已完成"}

graph = StateGraph(State)
graph.add_node("step_one", step_one)
graph.add_node("step_two", step_two)
graph.add_node("final", final_step)

graph.add_edge(START, "step_one")
graph.add_edge("step_one", "step_two")
graph.add_edge("step_two", "final")
graph.add_edge("final", END)

app = graph.compile()
result = app.invoke({"messages": []})
print(result["final_result"])
```

---

## 性能基准（AgentMail 2026 测试）

同任务条件下（Claude Haiku 4.5，10 次运行）：

| 指标 | LangGraph |
|------|-----------|
| 中位延迟 | **2.5s** |
| 平均输入 Token | **1,288**（所有框架中最低） |
| 平均输出 Token | 127 |
| 可靠性 | **10/10** |

LangGraph 在 Token 开销方面表现最优，比 CrewAI 节省约 11% 的 Token 消耗。

---

## 适用场景

| 场景 | 推荐原因 |
|------|----------|
| 生产级 Agent 系统 | 持久化执行、故障恢复、人工审批 |
| 复杂多步骤工作流 | LangGraph 图式编排，支持条件分支、循环 |
| 多模型/多提供商 | 1000+ 集成，模型切换无痛 |
| RAG 应用 | 完整的文档加载、分割、向量化、检索流水线 |
| 调试与可观测性 | LangSmith 平台提供全链路追踪 |

---

## 与其他框架对比

| 框架 | 月下载量 | Stars | 擅长领域 |
|------|----------|-------|----------|
| **LangChain** | ~223M | ~134k | 全面领先，生态最丰富 |
| CrewAI | ~5.4M | ~50k | 角色扮演式多 Agent 协作 |
| OpenAI Agents SDK | ~14M | -- | OpenAI 原生工具调用 |
| Pydantic AI | ~13M | ~15k | 类型安全的 Python Agent |
| LlamaIndex | ~9.5M | ~47k | 数据密集型 RAG 应用 |
| AutoGen | ~883k | ~58k | 已进入维护模式 |

---

## 学习资源

- **官方文档**：[https://python.langchain.com](https://python.langchain.com)
- **GitHub**：[https://github.com/langchain-ai/langchain](https://github.com/langchain-ai/langchain)
- **LangGraph 文档**：[https://langchain-ai.github.io/langgraph](https://langchain-ai.github.io/langgraph)
- **LangSmith 平台**：[https://smith.langchain.com](https://smith.langchain.com)

---

> 数据来源：FutureAGI、AgentMail、Signadot、LangChain 官方等多方 2026 年评测报告。
