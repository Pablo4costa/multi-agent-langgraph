from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langfuse.langchain import CallbackHandler
from app.graph.state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def orchestrator_node(state: AgentState) -> AgentState:
    langfuse_handler = CallbackHandler()
    task = state["task"]

    prompt = f"""You are an orchestrator agent. Your job is to analyze a task and decide the next step.

Task: {task}

Based on the task, decide what to do next:
- If the task requires gathering information or facts, respond with: RESEARCH
- If the task requires analyzing data or making calculations, respond with: ANALYZE  
- If the task is simple and can be answered directly, respond with: WRITE

Respond with ONLY one word: RESEARCH, ANALYZE, or WRITE.
Also provide a brief plan (1-2 sentences) after the word.

Format:
NEXT: <RESEARCH|ANALYZE|WRITE>
PLAN: <brief plan>"""

    response = llm.invoke(prompt, config={"callbacks": [langfuse_handler]})
    content = response.content

    lines = content.strip().split("\n")
    next_step = "WRITE"
    plan = ""

    for line in lines:
        if line.startswith("NEXT:"):
            next_step = line.replace("NEXT:", "").strip()
        if line.startswith("PLAN:"):
            plan = line.replace("PLAN:", "").strip()

    return {
        **state,
        "next_step": next_step,
        "plan": plan,
        "messages": [f"Orchestrator decided: {next_step} - {plan}"]
    }