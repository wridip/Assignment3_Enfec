# A2A-Enabled Agent Marketplace with MCP Gateway

A simple "agent directory" where different AI agents can register themselves and describe their capabilities. This project implements an Agent-to-Agent (A2A) protocol for communication between a central registry, specialized agents, and a gateway for MCP-based tools.

## 🏗️ Architecture

- **Registry (Django)**: A central service for agent registration, listing, and task orchestration.
- **Math Helper (Flask)**: An agent capable of performing basic mathematical calculations.
- **Text Summarizer (Flask)**: An agent that summarizes text using Llama3 (via Ollama).
- **MCP Gateway (Flask)**: A mock gateway that translates between A2A and MCP tool formats.
- **UI (Streamlit)**: A user-friendly dashboard to browse agents and test tasks.

## 🚀 How to Start Each Component

### 1. Agent Registry (Django)
Navigate to the `registry` folder:
```bash
cd registry
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

### 2. Math Agent (Flask)
Navigate to the `agents/math_agent` folder:
```bash
cd agents/math_agent
python app.py
```
*(Runs on port 8001)*

### 3. Text Summarizer Agent (Flask)
Navigate to the `agents/summarizer_agent` folder:
```bash
cd agents/summarizer_agent
python app.py
```
*(Runs on port 8002. Requires Ollama with llama3 model running locally)*

### 4. MCP Gateway (Mock)
Navigate to the `gateway` folder:
```bash
cd gateway
python mcp_gateway.py
```
*(Runs on port 8003)*

### 5. Streamlit UI
Navigate to the `ui` folder:
```bash
cd ui
streamlit run app.py
```

## 📝 Agent Registration

Agents automatically register themselves with the Registry on startup by sending a `POST` request to `http://127.0.0.1:8000/api/agents/register`.

**Example Registration Payload:**
```json
{
  "name": "Math Helper",
  "description": "Solves math problems",
  "capabilities": ["math"],
  "endpoint": "http://127.0.0.1:8001/execute"
}
```

## 📡 A2A Protocol (JSON Format)

The marketplace uses a simplified A2A protocol for task execution.

### Task Request
Sent by the Registry/Orchestrator to an agent's endpoint:
```json
{
  "task_id": "unique-uuid-string",
  "capability": "math",
  "input": "25 * 4",
  "context": {}
}
```

### Task Response
Returned by the agent after execution:
```json
{
  "task_id": "unique-uuid-string",
  "status": "success",
  "result": "100",
  "error": null
}
```

## 📂 Documentation

Full protocol details can be found in `protocol/a2a_protocol.md`.
