Agent Registration

{
"name": "Math Helper",
"description": "Solves math problems",
"capabilities": ["math"],
"endpoint": "http://localhost:8001/execute"
}


Task Request

{
"task_id": "123",
"capability": "math",
"input": "10+5",
"context": {}
}


Task Response

{
"task_id": "123",
"status": "success",
"result": "15",
"error": null
}