from django.shortcuts import render
from .models import CompanyTool


def tools_list(request):
    tools = CompanyTool.objects.all().order_by("tool_name")
    return render(request, "tools.html", {"tools": tools})
