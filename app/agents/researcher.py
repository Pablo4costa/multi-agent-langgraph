from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langfuse.langchain import CallbackHandler
from app.graph.state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def researcher_node(state: AgentState) -> AgentState:
    langfuse_handler = CallbackHandler()
    task = state["task"]
    plan = state.get("plan", "")

    prompt = f"""You are a research agent. Your job is to gather relevant information about a topic.

Task: {task}
Plan: {plan}

Research this topic thoroughly and provide:
1. Key facts and information
2. Relevant context
3. Important details

Be comprehensive but concise."""

    response = llm.invoke(prompt, config={"callbacks": [langfuse_handler]})

    return {
        **state,
        "research": response.content,
        "messages": [f"Researcher completed research: {len(response.content)} chars"]
    }