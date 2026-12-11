from django.urls import path

from . import views

app_name = "resources"

urlpatterns = [
    path("", views.browse_resources, name="browse"),
    path("<slug:slug>/", views.resource_detail, name="detail"),
]
