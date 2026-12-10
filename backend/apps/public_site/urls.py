from django.urls import path

app_name = "public_site"

from . import views

urlpatterns = [path("", views.home, name="home")]
