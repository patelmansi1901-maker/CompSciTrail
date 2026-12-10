from django.shortcuts import render


# Starter examples only; replace with client-approved curricula and courses.
REGIONS = [
    {"slug": "england", "name": "England", "note": "England curriculum pathways"},
    {"slug": "scotland", "name": "Scotland", "note": "Scottish curriculum pathways"},
    {"slug": "wales", "name": "Wales", "note": "Welsh curriculum pathways"},
    {"slug": "northern-ireland", "name": "Northern Ireland", "note": "Northern Ireland curriculum pathways"},
]

COURSES = [
    {"region": "england", "region_name": "England", "qualification": "GCSE", "title": "Computer Science", "level": "Secondary", "description": "Explore programming, computer systems, data and networks."},
    {"region": "england", "region_name": "England", "qualification": "A level", "title": "Computer Science", "level": "Advanced", "description": "Develop deeper understanding of algorithms, programming and computing systems."},
    {"region": "scotland", "region_name": "Scotland", "qualification": "National 5", "title": "Computing Science", "level": "Secondary", "description": "Build foundations in software design, data and computer systems."},
    {"region": "scotland", "region_name": "Scotland", "qualification": "Higher", "title": "Computing Science", "level": "Advanced", "description": "Extend skills in programming, information systems and computational thinking."},
    {"region": "scotland", "region_name": "Scotland", "qualification": "Advanced Higher", "title": "Computing Science", "level": "Advanced", "description": "Explore advanced computing concepts and independent problem solving."},
    {"region": "wales", "region_name": "Wales", "qualification": "GCSE", "title": "Computer Science", "level": "Secondary", "description": "Learn core ideas in programming, data and how computer systems work."},
    {"region": "wales", "region_name": "Wales", "qualification": "A level", "title": "Computer Science", "level": "Advanced", "description": "Take computing concepts further through algorithms, programming and systems."},
    {"region": "northern-ireland", "region_name": "Northern Ireland", "qualification": "GCSE", "title": "Digital Technology", "level": "Secondary", "description": "Explore digital systems, software development and practical computing."},
    {"region": "northern-ireland", "region_name": "Northern Ireland", "qualification": "A level", "title": "Digital Technology", "level": "Advanced", "description": "Build advanced understanding of digital technologies and software solutions."},
]


def overview(request):
    selected_slug = request.GET.get("region", "").strip().lower()
    selected_region = next((item for item in REGIONS if item["slug"] == selected_slug), None)
    courses = [item for item in COURSES if not selected_region or item["region"] == selected_slug]
    return render(request, "curriculum/overview.html", {
        "regions": REGIONS,
        "selected_region": selected_region,
        "courses": courses,
    })
