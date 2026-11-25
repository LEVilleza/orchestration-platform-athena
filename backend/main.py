
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import OpenAI, OpenAIError
from pydantic import BaseModel
from orchestrator.engine import orchestrate
from plugins.registry import PluginRegistry
from plugins.unity_analysis import UnityAnalysisPlugin

load_dotenv()

app = FastAPI(
    title="Athena API",
    description="Backend API for the Athena AI Orchestration Platform",
    version="0.1.0"
)

plugin_registry = PluginRegistry()
plugin_registry.register(UnityAnalysisPlugin())

# Request model
class ChatRequest(BaseModel):
    message: str
    project_path: str | None = None


# Response model
class ChatResponse(BaseModel):
    response: str
    task_type: str | None = None
    status: str | None = None
    project_info: dict | None = None
    retrieved_context: dict | None = None
    context_counts: dict | None = None  


@app.get("/")
def root():
    return {
        "application": "Athena",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    orchestration_result = orchestrate(
        request.message,
        plugin_registry,
        request.project_path
    )

    if orchestration_result["task_type"] == "project_analysis":
        return ChatResponse(
            response=orchestration_result["response"],
            task_type=orchestration_result["task_type"],
            status=orchestration_result["status"],
            project_info=orchestration_result.get("project_info"),
            retrieved_context=orchestration_result.get("retrieved_context"),
            context_counts=orchestration_result.get("context_counts")
        )

    use_mock = os.getenv("USE_MOCK_AI", "true").lower() == "true"

    if use_mock:
        return ChatResponse(
            response=(
                "Hello! I am Athena, your AI orchestration "
                "platform for game development. "
                "This is a simulated response used for "
                "development and testing."
            )
        )

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-5.5")

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="OpenAI API key is not configured."
        )

    try:
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model=model,
            instructions=(
                "You are Athena, an AI orchestration platform "
                "designed to assist with game development. "
                "Be helpful, clear and technically accurate. "
                "Never claim to have performed actions that "
                "have not actually been executed."
            ),
            input=request.message
        )

        return ChatResponse(response=response.output_text)

    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="Unable to obtain a response from the AI service."
        )
