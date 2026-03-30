from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    task: str                          # tarea original del usuario
    plan: str                          # plan decidido por el orquestador
    research: str                      # resultado del investigador
    analysis: str                      # resultado del analista
    final_answer: str                  # respuesta final del escritor
    next_step: str                     # próximo agente a ejecutar
    messages: Annotated[list, operator.add]  # historial completo