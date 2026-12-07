from django.contrib.sitemaps import Sitemap
from django.db.models import Count, Q
from django.urls import reverse

from .models import Category, Post


class PostSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return (
            Post.objects.filter(is_published=True)
            .select_related("author", "category")
            .order_by("-published_at", "-created_at")
        )

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None) or obj.published_at or obj.created_at

    def location(self, obj):
        return obj.get_absolute_url()


class BlogStaticViewSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9

    def items(self):
        return ["blog:blog"]

    def location(self, item):
        return reverse(item)


class CategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return (
            Category.objects.annotate(
                published_posts_count=Count(
                    "posts",
                    filter=Q(posts__is_published=True),
                    distinct=True,
                )
            )
            .filter(published_posts_count__gt=0)
            .order_by("name")
        )

    def location(self, obj):
        return f"{reverse('blog:blog')}?category={obj.slug}"


# from blog.sitemaps import BlogStaticViewSitemap, CategorySitemap, PostSitemap

# sitemaps = {
#     "blog-static": BlogStaticViewSitemap,
#     "posts": PostSitemap,
#     "categories": CategorySitemap,
# }
