from django import template
from django.db.models import Count, Q

from blog.models import Post

register = template.Library()


@register.inclusion_tag("blog/tags/latest_posts_cta.html", takes_context=True)
def latest_posts_cta(context, count=4, featured_only=False):
    queryset = (
        Post.objects.published()
        .select_related("author", "category")
        .annotate(
            approved_comments_count=Count(
                "comments",
                filter=Q(comments__is_approved=True),
                distinct=True,
            )
        )
    )

    if featured_only:
        queryset = queryset.filter(is_featured=True)

    posts = list(queryset.order_by("-published_at", "-created_at")[:count])

    return {
        "request": context.get("request"),
        "posts": posts,
    }
