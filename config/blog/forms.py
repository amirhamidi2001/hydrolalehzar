from django import forms

from .models import Comment


class CommentForm(forms.ModelForm):
    parent_id = forms.IntegerField(
        required=False,
        widget=forms.HiddenInput(attrs={"id": "parent_id"}),
    )

    class Meta:
        model = Comment
        fields = ["name", "email", "website", "comment"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "id": "name",
                    "placeholder": "نام و نام خانوادگی خود را وارد کنید",
                    "required": True,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "id": "email",
                    "placeholder": "نشانی ایمیل خود را وارد کنید",
                    "required": True,
                }
            ),
            "website": forms.URLInput(
                attrs={
                    "id": "website",
                    "placeholder": "وب‌سایت شما (اختیاری)",
                }
            ),
            "comment": forms.Textarea(
                attrs={
                    "id": "comment",
                    "rows": 5,
                    "placeholder": "دیدگاه خود را بنویسید...",
                    "required": True,
                }
            ),
        }

    def clean_name(self) -> str:
        name = (self.cleaned_data.get("name") or "").strip()
        if len(name) < 2:
            raise forms.ValidationError("لطفاً نام معتبری وارد کنید.")
        return name

    def clean_comment(self) -> str:
        body = (self.cleaned_data.get("comment") or "").strip()
        if len(body) < 3:
            raise forms.ValidationError("متن دیدگاه بسیار کوتاه است.")
        return body

    def clean_parent_id(self):
        parent_id = self.cleaned_data.get("parent_id")
        if not parent_id:
            return None

        post = getattr(self.instance, "post", None)
        parent = Comment.objects.filter(pk=parent_id, is_approved=True).first()
        if not parent or (post and parent.post_id != post.pk):
            raise forms.ValidationError("دیدگاه مرجع معتبر نیست.")
        return parent
