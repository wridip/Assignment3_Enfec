from django.urls import path
from . import views

urlpatterns = [
    path("register", views.register_agent),
    path("list", views.list_agents),
    path("search", views.search_agents),
    path("run", views.run_task),
]