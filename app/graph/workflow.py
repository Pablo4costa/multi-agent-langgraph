from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.agents.orchestrator import orchestrator_node
from app.agents.researcher import researcher_node
from app.agents.analyst import analyst_node
from app.agents.writer import writer_node

def decide_next_step(state: AgentState) -> str:
    next_step = state.get("next_step", "WRITE")
    if next_step == "RESEARCH":
        return "researcher"
    elif next_step == "ANALYZE":
        return "analyst"
    else:
        return "writer"

def create_workflow():
    graph = StateGraph(AgentState)

    # Agregar nodos
    graph.add_node("orchestrator", orchestrator_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("analyst", analyst_node)
    graph.add_node("writer", writer_node)

    # Entry point
    graph.set_entry_point("orchestrator")

    # El orquestador decide a dónde ir
    graph.add_conditional_edges(
        "orchestrator",
        decide_next_step,
        {
            "researcher": "researcher",
            "analyst": "analyst",
            "writer": "writer"
        }
    )

    # Researcher y analyst siempre van al writer
    graph.add_edge("researcher", "writer")
    graph.add_edge("analyst", "writer")

    # Writer termina el flujo
    graph.add_edge("writer", END)

    return graph.compile()

workflow = create_workflow()