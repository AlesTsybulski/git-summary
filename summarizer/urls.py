from django.urls import path
from django.views.generic import TemplateView
from .views import RepoSummaryView

urlpatterns = [
  path("summary/", RepoSummaryView.as_view()),
  path("", TemplateView.as_view(template_name="summarizer/index.html")),
]