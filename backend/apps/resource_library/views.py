from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Resource


def browse_resources(request):
    resources = Resource.objects.filter(is_published=True)
    query = request.GET.get("q", "").strip()
    selected_type = request.GET.get("type", "").strip()

    if query:
        resources = resources.filter(
            Q(title__icontains=query)
            | Q(summary__icontains=query)
            | Q(subject__icontains=query)
        )
    valid_types = {value for value, _label in Resource.RESOURCE_TYPES}
    if selected_type in valid_types:
        resources = resources.filter(resource_type=selected_type)
    else:
        selected_type = ""

    return render(request, "resources/browse.html", {
        "resources": resources,
        "query": query,
        "selected_type": selected_type,
        "resource_types": Resource.RESOURCE_TYPES,
    })


def resource_detail(request, slug):
    resource = get_object_or_404(Resource, slug=slug, is_published=True)
    related_resources = Resource.objects.filter(
        is_published=True, subject=resource.subject
    ).exclude(pk=resource.pk)[:3]
    return render(request, "resources/detail.html", {
        "resource": resource,
        "related_resources": related_resources,
    })
