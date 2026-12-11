from django.db import models
from django.utils.text import slugify


class Resource(models.Model):
    TYPE_ARTICLE = "article"
    TYPE_GUIDE = "guide"
    TYPE_WORKSHEET = "worksheet"
    TYPE_VIDEO = "video"
    TYPE_INTERACTIVE = "interactive"
    RESOURCE_TYPES = [
        (TYPE_ARTICLE, "Article"),
        (TYPE_GUIDE, "Guide"),
        (TYPE_WORKSHEET, "Worksheet"),
        (TYPE_VIDEO, "Video"),
        (TYPE_INTERACTIVE, "Interactive"),
    ]

    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    summary = models.CharField(max_length=280)
    content = models.TextField(help_text="Resource text shown on the detail page.")
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES, default=TYPE_ARTICLE)
    subject = models.CharField(max_length=80, help_text="For example, Programming or Computer Systems.")
    level = models.CharField(max_length=60, blank=True, help_text="Optional learner level, such as Beginner.")
    reading_time_minutes = models.PositiveSmallIntegerField(blank=True, null=True)
    external_url = models.URLField(blank=True, help_text="Optional link to a video or external resource.")
    is_published = models.BooleanField(default=False)
    is_demo = models.BooleanField(default=False, help_text="Marks starter example content that needs review.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["subject", "title"]
        verbose_name = "resource"
        verbose_name_plural = "resources"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
