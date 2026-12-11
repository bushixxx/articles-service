from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="article_list", permanent=False)),
    path("admin/", admin.site.urls),
    path("articles/", include("articles.urls")),
    path("api/", include("articles.api_urls")),
]
