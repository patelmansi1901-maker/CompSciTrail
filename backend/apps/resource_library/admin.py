from django.contrib import admin

from .models import Resource


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "resource_type", "level", "is_published", "is_demo", "updated_at")
    list_filter = ("resource_type", "subject", "is_published", "is_demo")
    search_fields = ("title", "summary", "subject", "content")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("is_published",)
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Resource", {"fields": ("title", "slug", "summary", "content", "resource_type", "subject", "level", "reading_time_minutes", "external_url")}),
        ("Publishing", {"fields": ("is_published", "is_demo", "created_at", "updated_at")}),
    )
