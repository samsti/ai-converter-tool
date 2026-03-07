import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agents.conversion_agent import run_agent
from models.llm import OLLAMA_BASE_URL, DEFAULT_MODEL

app = FastAPI(title="Unit Conversion API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ConversionRequest(BaseModel):
    query: str
    model: str = DEFAULT_MODEL


class ConversionResponse(BaseModel):
    result: str
    steps: list[str] = []


class ModelsResponse(BaseModel):
    models: list[str]


@app.get("/models", response_model=ModelsResponse)
async def get_models():
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            response.raise_for_status()
            data = response.json()
            names = [m["name"] for m in data.get("models", [])]
            return ModelsResponse(models=names)
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Ollama is not running at " + OLLAMA_BASE_URL)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/convert", response_model=ConversionResponse)
async def convert(request: ConversionRequest):
    try:
        data = run_agent(request.query, request.model)
        return ConversionResponse(result=data["result"], steps=data["steps"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
