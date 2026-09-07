from fastapi import FastAPI

from app.config import settings

app = FastAPI(title="ReasonX", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "model": settings.ollama_model}