from django.contrib import admin

from .models import Author, Category, Comment, Post, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "user")
    list_filter = ("role",)
    search_fields = ("name", "role", "user__username", "user__email")
    autocomplete_fields = ("user",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "author",
        "is_published",
        "is_featured",
        "reading_time",
        "published_at",
    )
    list_filter = (
        "is_published",
        "is_featured",
        "category",
        "author",
        "tags",
        "published_at",
    )
    search_fields = ("title", "slug", "lead", "content", "author__name")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    autocomplete_fields = ("category", "author")
    date_hierarchy = "published_at"
    readonly_fields = ("created_at",)

    fieldsets = (
        (
            "Article Identity",
            {
                "fields": ("title", "slug", "author", "category", "tags"),
            },
        ),
        (
            "Media & Reading Time",
            {
                "fields": ("hero_img", "reading_time"),
            },
        ),
        (
            "Content",
            {
                "fields": ("lead", "content"),
            },
        ),
        (
            "Publication & Visibility",
            {
                "fields": ("is_published", "is_featured", "published_at", "created_at"),
            },
        ),
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "post",
        "parent",
        "is_approved",
        "likes_count",
        "created_at",
    )
    list_filter = ("is_approved", "created_at", "post__category")
    search_fields = ("name", "email", "website", "comment", "post__title")
    list_editable = ("is_approved",)
    autocomplete_fields = ("post", "parent")
    readonly_fields = ("created_at", "likes_count")
    actions = ("approve_comments", "unapprove_comments")

    @admin.action(description="Approve selected comments")
    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)

    @admin.action(description="Unapprove selected comments")
    def unapprove_comments(self, request, queryset):
        queryset.update(is_approved=False)
