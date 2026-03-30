from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langfuse.langchain import CallbackHandler
from app.graph.state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def analyst_node(state: AgentState) -> AgentState:
    langfuse_handler = CallbackHandler()
    task = state["task"]
    research = state.get("research", "")
    plan = state.get("plan", "")

    prompt = f"""You are an analyst agent. Your job is to analyze information and extract insights.

Task: {task}
Plan: {plan}
Research available: {research if research else "No research available, analyze based on your knowledge"}

Analyze the information and provide:
1. Key insights
2. Patterns or trends
3. Conclusions
4. Recommendations

Be precise and actionable."""

    response = llm.invoke(prompt, config={"callbacks": [langfuse_handler]})

    return {
        **state,
        "analysis": response.content,
        "messages": [f"Analyst completed analysis: {len(response.content)} chars"]
    }