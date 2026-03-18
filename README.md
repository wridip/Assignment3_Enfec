# A2A-Enabled Agent Marketplace with MCP Gateway

A simple "agent directory" where different AI agents can register themselves and describe their capabilities. This project implements an Agent-to-Agent (A2A) protocol for communication between a central registry, specialized agents, and a gateway for MCP-based tools.

## Architecture

- **Registry (Django)**: A central service for agent registration, listing, and task orchestration.
- **Math Helper (Flask)**: An agent capable of performing basic mathematical calculations.
- **Text Summarizer (Flask)**: An agent that summarizes text using Llama3 (via Ollama).
- **MCP Gateway (Flask)**: A mock gateway that translates between A2A and MCP tool formats.
- **UI (Streamlit)**: A user-friendly dashboard to browse agents and test tasks.

```
<!--[if IE]><meta http-equiv="X-UA-Compatible" content="IE=5,IE=9" ><![endif]-->
<!DOCTYPE html>
<html>
<head>
<title>Architecture.html</title>
<meta charset="utf-8"/>
</head>
<body>
<div class="mxgraph" style="max-width:100%;border:1px solid transparent;" data-mxgraph="{&quot;highlight&quot;:&quot;#0000ff&quot;,&quot;nav&quot;:true,&quot;resize&quot;:true,&quot;xml&quot;:&quot;&lt;mxfile host=\&quot;app.diagrams.net\&quot; agent=\&quot;Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36\&quot; version=\&quot;29.6.3\&quot;&gt;&lt;diagram name=\&quot;Page-1\&quot; id=\&quot;jn_-GTit0231fzW66w-9\&quot;&gt;&lt;mxGraphModel dx=\&quot;732\&quot; dy=\&quot;794\&quot; grid=\&quot;1\&quot; gridSize=\&quot;10\&quot; guides=\&quot;1\&quot; tooltips=\&quot;1\&quot; connect=\&quot;1\&quot; arrows=\&quot;1\&quot; fold=\&quot;1\&quot; page=\&quot;1\&quot; pageScale=\&quot;1\&quot; pageWidth=\&quot;850\&quot; pageHeight=\&quot;1100\&quot; math=\&quot;0\&quot; shadow=\&quot;0\&quot;&gt;&lt;root&gt;&lt;mxCell id=\&quot;0\&quot;/&gt;&lt;mxCell id=\&quot;1\&quot; parent=\&quot;0\&quot;/&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-7\&quot; parent=\&quot;1\&quot; style=\&quot;ellipse;whiteSpace=wrap;html=1;\&quot; value=\&quot;Streamlit UI&amp;amp;nbsp;\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;60\&quot; width=\&quot;60\&quot; x=\&quot;320\&quot; y=\&quot;40\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-9\&quot; edge=\&quot;1\&quot; parent=\&quot;1\&quot; style=\&quot;endArrow=classic;startArrow=classic;html=1;rounded=0;fontSize=12;startSize=8;endSize=8;curved=1;entryX=0.5;entryY=1;entryDx=0;entryDy=0;exitX=0.5;exitY=0;exitDx=0;exitDy=0;\&quot; target=\&quot;o6b-uqii-e0DyALp75Sk-7\&quot; value=\&quot;\&quot;&gt;&lt;mxGeometry height=\&quot;50\&quot; relative=\&quot;1\&quot; width=\&quot;50\&quot; as=\&quot;geometry\&quot;&gt;&lt;mxPoint x=\&quot;350\&quot; y=\&quot;140\&quot; as=\&quot;sourcePoint\&quot;/&gt;&lt;mxPoint x=\&quot;350\&quot; y=\&quot;110\&quot; as=\&quot;targetPoint\&quot;/&gt;&lt;/mxGeometry&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-14\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=1;whiteSpace=wrap;html=1;\&quot; value=\&quot;Math Agent\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;40\&quot; width=\&quot;90\&quot; x=\&quot;150\&quot; y=\&quot;360\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-16\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=1;whiteSpace=wrap;html=1;\&quot; value=\&quot;Summarizer\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;40\&quot; width=\&quot;90\&quot; x=\&quot;305\&quot; y=\&quot;360\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-18\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=1;whiteSpace=wrap;html=1;\&quot; value=\&quot;MCP Gateway\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;40\&quot; width=\&quot;90\&quot; x=\&quot;460\&quot; y=\&quot;360\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-20\&quot; parent=\&quot;1\&quot; style=\&quot;rhombus;whiteSpace=wrap;html=1;\&quot; value=\&quot;Registry + Orchestrator\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;160\&quot; width=\&quot;165\&quot; x=\&quot;267.5\&quot; y=\&quot;140\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-22\&quot; edge=\&quot;1\&quot; parent=\&quot;1\&quot; source=\&quot;o6b-uqii-e0DyALp75Sk-14\&quot; style=\&quot;endArrow=classic;startArrow=classic;html=1;rounded=0;fontSize=12;startSize=8;endSize=8;curved=1;exitX=0.5;exitY=0;exitDx=0;exitDy=0;\&quot; target=\&quot;o6b-uqii-e0DyALp75Sk-20\&quot; value=\&quot;\&quot;&gt;&lt;mxGeometry height=\&quot;50\&quot; relative=\&quot;1\&quot; width=\&quot;50\&quot; as=\&quot;geometry\&quot;&gt;&lt;mxPoint x=\&quot;190\&quot; y=\&quot;330\&quot; as=\&quot;sourcePoint\&quot;/&gt;&lt;mxPoint x=\&quot;240\&quot; y=\&quot;280\&quot; as=\&quot;targetPoint\&quot;/&gt;&lt;/mxGeometry&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-23\&quot; edge=\&quot;1\&quot; parent=\&quot;1\&quot; source=\&quot;o6b-uqii-e0DyALp75Sk-18\&quot; style=\&quot;endArrow=classic;startArrow=classic;html=1;rounded=0;fontSize=12;startSize=8;endSize=8;curved=1;entryX=0.821;entryY=0.706;entryDx=0;entryDy=0;entryPerimeter=0;exitX=0.5;exitY=0;exitDx=0;exitDy=0;\&quot; target=\&quot;o6b-uqii-e0DyALp75Sk-20\&quot; value=\&quot;\&quot;&gt;&lt;mxGeometry height=\&quot;50\&quot; relative=\&quot;1\&quot; width=\&quot;50\&quot; as=\&quot;geometry\&quot;&gt;&lt;mxPoint x=\&quot;500\&quot; y=\&quot;330\&quot; as=\&quot;sourcePoint\&quot;/&gt;&lt;mxPoint x=\&quot;550\&quot; y=\&quot;280\&quot; as=\&quot;targetPoint\&quot;/&gt;&lt;/mxGeometry&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-24\&quot; edge=\&quot;1\&quot; parent=\&quot;1\&quot; source=\&quot;o6b-uqii-e0DyALp75Sk-16\&quot; style=\&quot;endArrow=classic;startArrow=classic;html=1;rounded=0;fontSize=12;startSize=8;endSize=8;curved=1;exitX=0.5;exitY=0;exitDx=0;exitDy=0;\&quot; value=\&quot;\&quot;&gt;&lt;mxGeometry height=\&quot;50\&quot; relative=\&quot;1\&quot; width=\&quot;50\&quot; as=\&quot;geometry\&quot;&gt;&lt;Array as=\&quot;points\&quot;&gt;&lt;mxPoint x=\&quot;350\&quot; y=\&quot;330\&quot;/&gt;&lt;/Array&gt;&lt;mxPoint x=\&quot;300\&quot; y=\&quot;350\&quot; as=\&quot;sourcePoint\&quot;/&gt;&lt;mxPoint x=\&quot;350\&quot; y=\&quot;300\&quot; as=\&quot;targetPoint\&quot;/&gt;&lt;/mxGeometry&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-25\&quot; edge=\&quot;1\&quot; parent=\&quot;1\&quot; source=\&quot;o6b-uqii-e0DyALp75Sk-16\&quot; style=\&quot;edgeStyle=none;curved=1;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=12;startSize=8;endSize=8;\&quot; target=\&quot;o6b-uqii-e0DyALp75Sk-16\&quot;&gt;&lt;mxGeometry relative=\&quot;1\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-26\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=0;whiteSpace=wrap;html=1;\&quot; value=\&quot;A2A\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;20\&quot; width=\&quot;30\&quot; x=\&quot;160\&quot; y=\&quot;330\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-27\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=0;whiteSpace=wrap;html=1;\&quot; value=\&quot;A2A\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;20\&quot; width=\&quot;30\&quot; x=\&quot;310\&quot; y=\&quot;330\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-28\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=0;whiteSpace=wrap;html=1;\&quot; value=\&quot;A2A\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;20\&quot; width=\&quot;30\&quot; x=\&quot;510\&quot; y=\&quot;330\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-34\&quot; edge=\&quot;1\&quot; parent=\&quot;1\&quot; style=\&quot;endArrow=classic;startArrow=classic;html=1;rounded=0;fontSize=12;startSize=8;endSize=8;curved=1;\&quot; value=\&quot;\&quot;&gt;&lt;mxGeometry height=\&quot;50\&quot; relative=\&quot;1\&quot; width=\&quot;50\&quot; as=\&quot;geometry\&quot;&gt;&lt;mxPoint x=\&quot;355\&quot; y=\&quot;450\&quot; as=\&quot;sourcePoint\&quot;/&gt;&lt;mxPoint x=\&quot;355\&quot; y=\&quot;400\&quot; as=\&quot;targetPoint\&quot;/&gt;&lt;/mxGeometry&gt;&lt;/mxCell&gt;&lt;mxCell id=\&quot;o6b-uqii-e0DyALp75Sk-35\&quot; parent=\&quot;1\&quot; style=\&quot;rounded=1;whiteSpace=wrap;html=1;\&quot; value=\&quot;Ollama (Llama3)\&quot; vertex=\&quot;1\&quot;&gt;&lt;mxGeometry height=\&quot;40\&quot; width=\&quot;100\&quot; x=\&quot;300\&quot; y=\&quot;450\&quot; as=\&quot;geometry\&quot;/&gt;&lt;/mxCell&gt;&lt;/root&gt;&lt;/mxGraphModel&gt;&lt;/diagram&gt;&lt;/mxfile&gt;&quot;,&quot;toolbar&quot;:&quot;pages zoom layers lightbox&quot;,&quot;page&quot;:0}"></div>
<script type="text/javascript" src="https://app.diagrams.net/js/viewer-static.min.js"></script>
</body>
</html>

```

## How to Start Each Component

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

## Agent Registration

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

## A2A Protocol (JSON Format)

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

## Documentation

Full protocol details can be found in `protocol/a2a_protocol.md`.


