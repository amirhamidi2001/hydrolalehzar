from django.contrib import messages
from django.db.models import Count, Prefetch, Q
from django.shortcuts import redirect
from django.views.generic import DetailView, ListView
from django.views.generic.edit import FormMixin

from .forms import CommentForm
from .models import Category, Comment, Post, Tag


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 9

    def dispatch(self, request, *args, **kwargs):
        self.active_category = None
        self.active_tag = None

        category_slug = request.GET.get("category")
        tag_slug = request.GET.get("tag")

        if category_slug:
            self.active_category = Category.objects.filter(slug=category_slug).first()
        if tag_slug:
            self.active_tag = Tag.objects.filter(slug=tag_slug).first()

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        queryset = (
            Post.objects.published()
            .select_related("author", "category")
            .prefetch_related("tags")
            .annotate(
                approved_comments_count=Count(
                    "comments",
                    filter=Q(comments__is_approved=True),
                    distinct=True,
                )
            )
        )

        if self.active_category:
            queryset = queryset.filter(category=self.active_category)
        if self.active_tag:
            queryset = queryset.filter(tags=self.active_tag)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        hero_qs = (
            Post.objects.published()
            .select_related("author", "category")
            .annotate(
                approved_comments_count=Count(
                    "comments",
                    filter=Q(comments__is_approved=True),
                    distinct=True,
                )
            )
            .order_by("-is_featured", "-published_at", "-created_at")
        )

        hero_posts = list(hero_qs[:5])
        main_post = hero_posts[0] if hero_posts else None
        side_posts = hero_posts[1:5]

        # Preserve active query params (?category=... / ?tag=...) across pagination links
        query_params = self.request.GET.copy()
        query_params.pop("page", None)

        context.update(
            {
                "main_post": main_post,
                "left_side_posts": side_posts[:2],
                "right_side_posts": side_posts[2:4],
                "active_category": self.active_category,
                "active_tag": self.active_tag,
                "query_string": query_params.urlencode(),
            }
        )
        return context


class PostDetailView(FormMixin, DetailView):
    model = Post
    template_name = "blog/blog-details.html"
    context_object_name = "post"
    form_class = CommentForm
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return (
            Post.objects.published()
            .select_related("author", "category")
            .prefetch_related("tags")
            .annotate(
                approved_comments_count=Count(
                    "comments",
                    filter=Q(comments__is_approved=True),
                    distinct=True,
                )
            )
        )

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        if not hasattr(self, "object") or self.object is None:
            self.object = self.get_object()
        kwargs["instance"] = Comment(post=self.object)
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        approved_replies = (
            Comment.objects.filter(is_approved=True)
            .select_related("parent")
            .order_by("created_at")
        )
        top_level_comments = (
            self.object.comments.filter(is_approved=True, parent__isnull=True)
            .prefetch_related(Prefetch("replies", queryset=approved_replies))
            .order_by("created_at")
        )

        context["comments"] = top_level_comments
        context.setdefault("form", self.get_form())
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        return self.form_invalid(form)

    def form_valid(self, form):
        new_comment = form.save(commit=False)
        new_comment.post = self.object
        new_comment.parent = form.cleaned_data.get("parent_id")
        new_comment.is_approved = False
        new_comment.save()

        messages.success(
            self.request,
            "دیدگاه شما با موفقیت ثبت شد و پس از تأیید مدیر منتشر خواهد شد.",
        )
        return redirect(f"{self.object.get_absolute_url()}#blog-comment-form")

    def form_invalid(self, form):
        messages.error(
            self.request,
            "لطفاً خطاهای فرم دیدگاه را بررسی و دوباره ارسال کنید.",
        )
        context = self.get_context_data(form=form)
        return self.render_to_response(context)
