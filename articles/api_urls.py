from django.urls import path
from . import views

urlpatterns = [
    path("articles/", views.api_articles, name="api_articles"),
    path("articles/<int:id>/", views.api_article_detail, name="api_article_detail"),
]
