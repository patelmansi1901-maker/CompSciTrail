from django.db import migrations, models
from django.utils.text import slugify


def add_example_resources(apps, schema_editor):
    Resource = apps.get_model("compscitrail_resource_library", "Resource")
    examples = [
        {
            "title": "Binary numbers, step by step",
            "summary": "A short introduction to how place value works in binary.",
            "content": "Binary is a number system that uses just two digits: 0 and 1. Each position represents a power of two.\n\nFor example, the binary number 101 represents 1 × 4 + 0 × 2 + 1 × 1, which equals 5 in decimal.\n\nTry converting 110 to decimal by adding the values of the positions containing a 1.",
            "resource_type": "guide",
            "subject": "Data & representation",
            "level": "Beginner",
            "reading_time_minutes": 3,
        },
        {
            "title": "Plan your first Python program",
            "summary": "Use a small problem to practise inputs, instructions and outputs.",
            "content": "A program is a set of instructions a computer follows. Before writing code, describe the problem in everyday language.\n\nA simple greeting program needs an input (a name), a step (combine the name with a greeting), and an output (show the finished message).\n\nNext, write the steps in order, then translate each step into Python. Test it with more than one name.",
            "resource_type": "article",
            "subject": "Programming",
            "level": "Beginner",
            "reading_time_minutes": 4,
        },
        {
            "title": "What happens when you open a website?",
            "summary": "Follow a request from your browser to a web server and back.",
            "content": "When you visit a website, your browser sends a request across a network to a server. The server finds the requested page and sends a response.\n\nYour browser reads the response and displays the page. The request and response travel using agreed rules called protocols.\n\nThink about what might happen if the server is unavailable or the network connection is slow.",
            "resource_type": "article",
            "subject": "Networks & the web",
            "level": "All levels",
            "reading_time_minutes": 3,
        },
    ]
    for example in examples:
        Resource.objects.get_or_create(
            slug=slugify(example["title"]),
            defaults={**example, "is_published": True, "is_demo": True},
        )


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Resource",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=160)),
                ("slug", models.SlugField(blank=True, max_length=180, unique=True)),
                ("summary", models.CharField(max_length=280)),
                ("content", models.TextField(help_text="Resource text shown on the detail page.")),
                ("resource_type", models.CharField(choices=[("article", "Article"), ("guide", "Guide"), ("worksheet", "Worksheet"), ("video", "Video"), ("interactive", "Interactive")], default="article", max_length=20)),
                ("subject", models.CharField(help_text="For example, Programming or Computer Systems.", max_length=80)),
                ("level", models.CharField(blank=True, help_text="Optional learner level, such as Beginner.", max_length=60)),
                ("reading_time_minutes", models.PositiveSmallIntegerField(blank=True, null=True)),
                ("external_url", models.URLField(blank=True, help_text="Optional link to a video or external resource.")),
                ("is_published", models.BooleanField(default=False)),
                ("is_demo", models.BooleanField(default=False, help_text="Marks starter example content that needs review.")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["subject", "title"], "verbose_name": "resource", "verbose_name_plural": "resources"},
        ),
        migrations.RunPython(add_example_resources, migrations.RunPython.noop),
    ]
