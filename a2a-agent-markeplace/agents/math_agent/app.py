from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

REGISTRY = "http://127.0.0.1:8000/api/agents/register"


@app.route("/execute", methods=["POST"])
def execute():

    data = request.json

    task_id = data.get("task_id")
    question = data.get("input")

    if not task_id or not question:
        return jsonify({
            "task_id": task_id,
            "status": "error",
            "result": None,
            "error": "Invalid request format"
        })

    try:

        question = question.replace("^", "**")
        result = eval(question, {"__builtins__": {}})

        return jsonify({
            "task_id": task_id,
            "status": "success",
            "result": str(result),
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
        "name": "Math Helper",
        "description": "Solves math problems",
        "capabilities": ["math"],
        "endpoint": "http://127.0.0.1:8001/execute"
    }

    try:
        requests.post(REGISTRY, json=payload)
        print("Registered Math Agent")

    except Exception:
        print("Registry not available")


if __name__ == "__main__":

    register_agent()

    app.run(port=8001)