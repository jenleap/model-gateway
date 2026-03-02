from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import threading

OLLAMA_URL = "http://localhost:11434"

app = FastAPI()

active_model = None
lock = threading.Lock()


class AskRequest(BaseModel):
    model: str
    prompt: str


def get_installed_models():
    response = requests.get(f"{OLLAMA_URL}/api/tags")
    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Cannot fetch models from Ollama")
    return [m["name"] for m in response.json().get("models", [])]


@app.get("/list")
def list_models():
    models = get_installed_models()
    return {
        "models": models,
        "active_model": active_model
    }


@app.post("/ask")
def ask(req: AskRequest):
    global active_model

    models = get_installed_models()
    if req.model not in models:
        raise HTTPException(status_code=400, detail="Model not installed")

    with lock:
        if active_model != req.model:
            active_model = req.model

        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": req.model,
                "prompt": req.prompt,
                "stream": False
            }
        )

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Ollama generation failed")

        result = response.json()

        return {
            "model": req.model,
            "response": result.get("response")
        }