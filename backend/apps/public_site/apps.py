from django.apps import AppConfig


class PublicSiteConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.apps.public_site"
    label = "compscitrail_public_site"
