"""URL routing for the CompSciTrail backend."""

from django.urls import include, path
from backend.apps.public_site.views import home
from backend.apps.curriculum.views import overview

urlpatterns = [
    path("", home, name="home"),
    path("curriculum/", overview, name="curriculum_overview"),
    path("api/public/", include("backend.apps.public_site.urls")),
    path("api/curriculum/", include("backend.apps.curriculum.urls")),
]
