from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

REGISTRY = "http://127.0.0.1:8000/api/agents/register"
OLLAMA_URL = "http://localhost:11434/api/generate"


@app.route("/execute", methods=["POST"])
def execute():

    data = request.json

    task_id = data["task_id"]
    text = data["input"]

    prompt = f"Summarize this text in 2-3 sentences:\n\n{text}"

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()["response"]
        summary = data.get("response", "No summary generated.")

        return jsonify({
            "task_id": task_id,
            "status": "success",
            "result": summary,
            "error": None
        })

    except Exception as e:

        return jsonify({
            "task_id": task_id,
            "status": "error",
            "result": None,
            "error": str(e)
        })


def register_agent():

    payload = {
        "name": "Text Summarizer",
        "description": "Summarizes text using Llama3",
        "capabilities": ["summarization"],
        "endpoint": "http://127.0.0.1:8002/execute"
    }

    try:
        requests.post(REGISTRY, json=payload)
        print("Summarizer agent registered")
    except:
        print("Registry not available")


if __name__ == "__main__":

    register_agent()

    app.run(port=8002)