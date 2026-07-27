"""
一个基于 LangChain 的极简 Agent 骨架
===============================
- 加载 .env 配置模型
- 内置 2 个工具：计算器 + 当前时间
- 终端 REPL 交互循环，输入 quit 退出
"""

import os
from datetime import datetime

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langchain.tools import tool

# ── 1. 加载环境变量 ──────────────────────────────────────────
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

if not OPENAI_API_KEY:
    print("❌ 请先配置 .env 文件，设置 OPENAI_API_KEY")
    print("   复制 .env.example → .env，填入你的 API Key")
    exit(1)


# ── 2. 配置模型 ──────────────────────────────────────────────
model = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL,
    model=OPENAI_MODEL,
    temperature=0,
)


# ── 3. 定义工具 ──────────────────────────────────────────────
@tool
def calculator(expression: str) -> str:
    """
    计算一段数学表达式，支持 + - * / 等基本运算。
    例如输入 "3*4+5" 返回 17。
    """
    try:
        # 只允许数字和基本运算符，防止代码注入
        allowed = set("0123456789+-*/.() ")
        if not all(c in allowed for c in expression):
            return f"错误：表达式包含不允许的字符"
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"计算出错：{e}"


@tool
def current_time() -> str:
    """返回当前的日期和时间"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


tools = [calculator, current_time]


# ── 4. 创建 Agent ────────────────────────────────────────────
agent = create_react_agent(model, tools)


# ── 5. 交互循环 ──────────────────────────────────────────────
def main():
    print("=" * 50)
    print("🤖 LangChain Agent 已就绪")
    print(f"   模型: {OPENAI_MODEL}")
    print(f"   工具: 计算器 | 当前时间")
    print("   输入 quit 退出")
    print("=" * 50)

    while True:
        try:
            user_input = input("\n🧑 > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 再见！")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("👋 再见！")
            break

        print("🤖 ", end="", flush=True)
        result = agent.invoke({"messages": [("user", user_input)]})
        print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
