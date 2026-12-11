from django.apps import AppConfig


class ResourceLibraryConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.apps.resource_library"
    label = "compscitrail_resource_library"
    verbose_name = "Resource library"
