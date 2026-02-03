from django.urls import path
from .views import tools_list

urlpatterns = [
    path("tools/", tools_list, name="tools_list"),
]
