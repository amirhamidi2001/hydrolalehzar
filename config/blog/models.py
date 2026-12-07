import math
import re

from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, allow_unicode=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Tag(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True, allow_unicode=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Author(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="blog_author",
    )
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=150, blank=True)
    avatar = models.ImageField(upload_to="blog/authors/", blank=True, null=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True)


class Post(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=275, unique=True, allow_unicode=True)
    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        related_name="posts",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="posts",
    )
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="posts",
    )

    hero_img = models.ImageField(upload_to="blog/heroes/", blank=True, null=True)
    lead = models.TextField(blank=True)
    content = models.TextField()
    reading_time = models.PositiveIntegerField(
        default=1,
        help_text="Estimated reading time in minutes.",
    )

    is_featured = models.BooleanField(
        default=False,
        db_index=True,
        help_text="Feature this post in the blog hero section.",
    )
    is_published = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(blank=True, null=True)

    objects = PostQuerySet.as_manager()

    class Meta:
        ordering = ["-published_at", "-created_at"]
        indexes = [
            models.Index(fields=["is_published", "-published_at"]),
            models.Index(fields=["is_published", "is_featured", "-published_at"]),
            models.Index(fields=["slug"]),
        ]

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)

        if self.is_published and self.published_at is None:
            self.published_at = timezone.now()

        if not self.reading_time or self.reading_time < 1:
            plain_text = re.sub(r"<[^>]+>", " ", f"{self.lead} {self.content}")
            words = len(plain_text.split())
            self.reading_time = max(1, math.ceil(words / 200))

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:blog-details", kwargs={"slug": self.slug})


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="replies",
    )

    name = models.CharField(max_length=120)
    email = models.EmailField()
    website = models.URLField(max_length=255, blank=True)
    comment = models.TextField()

    likes_count = models.PositiveIntegerField(default=0)
    is_approved = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
        indexes = [
            models.Index(fields=["post", "is_approved", "created_at"]),
        ]

    def __str__(self) -> str:
        target = (
            f"reply to {self.parent.name}"
            if self.parent_id
            else f"on {self.post.title}"
        )
        return f"Comment by {self.name} ({target})"
