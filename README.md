# AI Unit Converter

A full-stack unit conversion tool powered by a local LLM (llama3.2 via Ollama).
Type natural-language queries like "Convert 100 kg to lbs" and the AI agent will
pick the right tool and return an accurate result.

## Prerequisites

- [Ollama](https://ollama.com) installed and running
- Python 3.10+
- Node.js 18+

---

## 1. Pull the Ollama model

```bash
ollama pull llama3.2
```

Make sure the Ollama server is running (it starts automatically on macOS after install):

```bash
ollama serve
```

---

## 2. Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

The API will be available at **http://localhost:8000**.

### Run tests

```bash
cd backend
pytest test/
```

### Run promptfoo evaluations

All eval configs are in `backend/evals/`. Run from that directory:

```bash
cd backend/evals
```

**Local eval** (agent + local Ollama):
```bash
npx promptfoo eval -c promptfooconfig.yaml
```

**Cloud eval** (agent + local Ollama + Ollama Cloud):
```bash
OLLAMA_API_KEY=<your-key> npx promptfoo eval -c promptfooconfig.cloud.yaml
```

**Frontend/API integration eval** (requires backend running on port 8000):
```bash
npx promptfoo eval -c promptfooconfig.frontend.yaml
```

**View results in the browser:**
```bash
npx promptfoo view
```

> **Prerequisites for evals:**
> - Ollama running locally with `llama3.2` pulled (`ollama pull llama3.2`)
> - For the frontend eval: backend server must be running
> - For the cloud eval: `OLLAMA_API_KEY` environment variable set

---

## 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

The UI will be available at **http://localhost:5173**.

---

## Project structure

```
root/
├── frontend/          # Vite + React + TypeScript UI
└── backend/
    ├── agents/
    │   ├── conversion_agent.py   # LangChain agent wiring
    │   └── tools/
    │       └── fallback.py       # Fallback for unsupported conversions
    ├── models/
    │   └── llm.py                # Ollama LLM client (single source of truth)
    ├── test/
    │   └── test_tools.py         # pytest unit tests
    ├── tools/
    │   ├── currency.py           # USD ↔ EUR
    │   ├── distance.py           # meters ↔ feet
    │   ├── speed.py              # mph ↔ km/h
    │   ├── temperature.py        # Celsius ↔ Fahrenheit
    │   ├── volume.py             # gallons ↔ liters
    │   └── weight.py             # kg ↔ lbs
    ├── main.py                   # FastAPI entry point
    └── requirements.txt
```

## Supported conversions

| Type        | Units              |
|-------------|--------------------|
| Weight      | kg ↔ lbs           |
| Temperature | Celsius ↔ Fahrenheit |
| Distance    | meters ↔ feet      |
| Speed       | mph ↔ km/h         |
| Volume      | gallons ↔ liters   |
| Currency    | USD ↔ EUR (fixed rate) |
