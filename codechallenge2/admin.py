from django.contrib import admin
from .models import CompanyTool


@admin.register(CompanyTool)
class CompanyToolAdmin(admin.ModelAdmin):
    list_display = ("tool_name", "department", "is_cloud_based")
    list_filter = ("department", "is_cloud_based")
    search_fields = ("tool_name", "department")
