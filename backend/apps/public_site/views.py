from django.shortcuts import render
from backend.apps.curriculum.views import REGIONS


TOPICS = [
    {"title": "Computer systems", "description": "Understand the hardware and software behind everyday technology.", "symbol": "▦"},
    {"title": "Programming", "description": "Develop confidence with code, logic and problem solving.", "symbol": "{ }"},
    {"title": "Data & representation", "description": "Explore how computers store, represent and use information.", "symbol": "◫"},
    {"title": "Networks & the web", "description": "See how connected devices share information.", "symbol": "⌘"},
]


def home(request):
    return render(request, "home.html", {"regions": REGIONS, "topics": TOPICS})
