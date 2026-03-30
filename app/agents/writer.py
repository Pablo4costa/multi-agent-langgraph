from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langfuse.langchain import CallbackHandler
from app.graph.state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def writer_node(state: AgentState) -> AgentState:
    langfuse_handler = CallbackHandler()
    task = state["task"]
    research = state.get("research", "")
    analysis = state.get("analysis", "")
    plan = state.get("plan", "")

    prompt = f"""You are a writer agent. Your job is to compose a clear and helpful final answer.

Task: {task}
Plan: {plan}
Research: {research if research else "Not available"}
Analysis: {analysis if analysis else "Not available"}

Write a comprehensive, well-structured final answer that:
1. Directly addresses the task
2. Incorporates the research and analysis
3. Is clear and easy to understand
4. Provides actionable conclusions"""

    response = llm.invoke(prompt, config={"callbacks": [langfuse_handler]})

    return {
        **state,
        "final_answer": response.content,
        "messages": [f"Writer completed final answer: {len(response.content)} chars"]
    }