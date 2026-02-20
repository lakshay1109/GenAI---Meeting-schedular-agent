import os
import requests
import json

SCALEDOWN_BASE_URL = os.getenv("SCALEDOWN_BASE_URL")
SCALEDOWN_API_KEY = os.getenv("SCALEDOWN_API_KEY")

def generate_reasoning(schedule_results):

    url = f"{SCALEDOWN_BASE_URL}/compress/raw/"

    headers = {
        "x-api-key": SCALEDOWN_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "context": "You are an intelligent meeting scheduling assistant.",
        "prompt": f"Explain why these meeting slots were selected: {schedule_results}",
        "model": "gpt-4o",
        "scaledown": {
            "rate": "auto"
        }
    }

    response = requests.post(url, headers=headers, data=json.dumps(payload))

    if response.status_code != 200:
        return f"LLM Error: {response.text}"

    result = response.json()

    return result.get("output", "No reasoning generated.")