from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

REGISTRY = "http://127.0.0.1:8000/api/agents/register"


@app.route("/execute", methods=["POST"])
def execute():

    data = request.json

    task_id = data.get("task_id")
    query = data.get("input")

    result = f"Mock search results for: {query}"

    return jsonify({
        "task_id": task_id,
        "status": "success",
        "result": result,
        "error": None
    })


def register_gateway():

    payload = {
        "name": "Web Search Agent",
        "description": "Searches the web using MCP tools",
        "capabilities": ["search"],
        "endpoint": "http://127.0.0.1:8003/execute"
    }

    try:
        requests.post(REGISTRY, json=payload)
        print("Gateway registered")
    except:
        print("Registry not available")


if __name__ == "__main__":

    register_gateway()

    app.run(port=8003)
    