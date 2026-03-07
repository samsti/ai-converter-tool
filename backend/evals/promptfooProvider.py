import sys
import os
from dotenv import load_dotenv

_backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(_backend_dir, ".env"))

sys.path.insert(0, _backend_dir)


def call_api(prompt: str, options: dict, context: dict) -> dict:
    try:
        from agents.conversion_agent import run_agent
        result = run_agent(prompt)
        return {"output": result}
    except Exception as e:
        return {"error": str(e)}
