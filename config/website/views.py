from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView

from .forms import ContactForm


class IndexView(TemplateView):
    template_name = "website/index.html"


class AboutView(TemplateView):
    template_name = "website/about.html"


class ContactView(FormView):
    """
    Handles display and processing of the contact form.
    """

    template_name = "website/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("website:contact")

    def form_valid(self, form):
        form.save()
        messages.success(
            self.request, "پیام شما با موفقیت ارسال شد. از شما سپاسگزاریم!"
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request, "در ارسال پیام شما خطایی رخ داده است. لطفاً دوباره تلاش کنید."
        )
        return super().form_invalid(form)


class FaqView(TemplateView):
    template_name = "website/faq.html"


class PrivacyView(TemplateView):
    template_name = "website/privacy.html"


class SupportView(TemplateView):
    template_name = "website/support.html"


class TosView(TemplateView):
    template_name = "website/tos.html"


class PageNotFoundView(TemplateView):
    template_name = "website/404.html"
