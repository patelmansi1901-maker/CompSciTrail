"""URL routing for the CompSciTrail website and APIs."""

from django.contrib import admin
from django.urls import include, path

from backend.apps.curriculum.views import overview as curriculum_overview
from backend.apps.public_site.views import home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("curriculum/", curriculum_overview, name="curriculum_overview"),
    path("resources/", include("backend.apps.resource_library.urls")),
    path("api/public/", include("backend.apps.public_site.urls")),
    path("api/curriculum/", include("backend.apps.curriculum.urls")),
]
