from django.contrib import admin

from .models import College


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ("name", "students", "contact_person", "contact_number", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("name", "contact_person")
