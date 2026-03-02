# Ollama Model Gateway

A lightweight FastAPI service that sits in front of Ollama and provides a minimal two-endpoint API for remote model access.

---

## Purpose

This gateway allows you to:

- Run Ollama models on a remote AI box
- Access them from your laptop
- Automatically switch models per request
- Keep only one model active at a time (resource-safe)

---

## API Design

### `GET /list`

Returns:
- Installed models
- Currently active model

---

### `POST /ask`

Accepts:
```json
{
  "model": "llama3",
  "prompt": "Explain recursion simply"
}
```
Behavior:

Automatically switches models if needed
Returns the model response

## Architecture

Laptop
   ↓
Model Gateway (FastAPI)
   ↓
Ollama HTTP API (localhost:11434)
   ↓
Model auto-load + inference


Ollama handles:

- Model loading
- Memory management
- Inference

The gateway handles:

- Model switching logic
- Clean external API
- Thread safety

## Requirements

- Python 3.9+
- Ollama installed
- One or more Ollama models pulled

## Setup Instructions

Create Python Environment:
`python -m venv venv`
`source venv/bin/activate`

Install dependencies:
`pip install fastapi uvicorn pydantic requests`

Start the Gateway
`uvicorn model_gateway:app --host 0.0.0.0 --port 8000`

Your gateway is now available at:
http://AI_BOX_IP:8000

## Calling from Your Laptop

List models
```json
import requests

print(requests.get(f"{AI_BOX}/list").json())
```

Ask a model
```json
import requests

response = requests.post(
    f"{AI_BOX}/ask",
    json={
        "model": "llama3",
        "prompt": "Explain recursion in simple terms."
    }
)

print(response.json()["response"])
```

If a different model is requested, it automatically switches.


