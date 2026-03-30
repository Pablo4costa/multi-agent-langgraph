from dotenv import load_dotenv
load_dotenv()

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.graph.workflow import workflow
import os

router = APIRouter()

# Verificar keys al arrancar
print(f"LANGFUSE_PUBLIC_KEY: {os.getenv('LANGFUSE_PUBLIC_KEY', 'NOT FOUND')[:10]}...")
print(f"LANGFUSE_SECRET_KEY: {os.getenv('LANGFUSE_SECRET_KEY', 'NOT FOUND')[:10]}...")
os.environ["LANGFUSE_HOST"] = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")

router = APIRouter()

class TaskRequest(BaseModel):
    task: str
    user_id: str = "anonymous"

class TaskResponse(BaseModel):
    final_answer: str
    plan: str
    steps_taken: list
    next_step: str

@router.post("/run", response_model=TaskResponse)
async def run_workflow(request: TaskRequest):
    try:
        result = workflow.invoke({
            "task": request.task,
            "plan": "",
            "research": "",
            "analysis": "",
            "final_answer": "",
            "next_step": "",
            "messages": []
        })

        return TaskResponse(
            final_answer=result["final_answer"],
            plan=result["plan"],
            steps_taken=result["messages"],
            next_step=result["next_step"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health():
    return {"status": "ok"}