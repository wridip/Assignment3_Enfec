from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Agent
import requests
import uuid


@api_view(["POST"])
def register_agent(request):

    data = request.data

    agent, created = Agent.objects.get_or_create(
        endpoint_url=data["endpoint"],
        defaults={
            "name": data["name"],
            "description": data["description"],
            "capabilities": data["capabilities"],
        }
    )
    return Response({"message": "Agent registered", "id": agent.id})


@api_view(["GET"])
def list_agents(request):

    agents = Agent.objects.all().values()

    return Response(list(agents))


@api_view(["GET"])
def search_agents(request):

    capability = request.GET.get("capability")

    if not capability:
        return Response(
            {"error": "Please provide a 'capability' query parameter."},
            status=status.HTTP_400_BAD_REQUEST
        )

    agents = Agent.objects.filter(capabilities__contains=[capability]).values()

    return Response(list(agents))


@api_view(["POST"])
def run_task(request):

    capability = request.data.get("capability")
    task_input = request.data.get("input")

    if not capability or not task_input:
        return Response(
            {"error": "capability and input are required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    agent = Agent.objects.filter(capabilities__contains=[capability]).first()

    if not agent:
        return Response({"error": "No agent found for capability"})

    payload = {
        "task_id": str(uuid.uuid4()),
        "capability": capability,
        "input": task_input,
        "context": {}
    }

    try:
        response = requests.post(agent.endpoint_url, json=payload)

        if response.status_code != 200:
            return Response({
                "error": "Agent execution failed",
                "details": response.text
            })

        return Response(response.json())

    except Exception as e:
        return Response({"error": str(e)})