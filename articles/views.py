import json
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Article
from .forms import ArticleForm


def article_list(request):
    articles = Article.objects.order_by("-created_at")
    return render(request, "articles/article_list.html", {"articles": articles})


def article_create(request):
    if request.method == "POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("article_list")
    else:
        form = ArticleForm()
    return render(
        request,
        "articles/article_form.html",
        {"form": form, "title": "Создать статью"},
    )


def article_edit(request, id):
    article = get_object_or_404(Article, pk=id)
    if request.method == "POST":
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect("article_list")
    else:
        form = ArticleForm(instance=article)
    return render(
        request,
        "articles/article_form.html",
        {"form": form, "title": "Редактировать статью"},
    )


def _serialize_article(article):
    return {
        "id": article.id,
        "title": article.title,
        "content": article.content,
        "created_at": article.created_at.isoformat(),
    }


def _parse_json_body(request):
    try:
        data = json.loads(request.body.decode("utf-8") or "{}")
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, JsonResponse({"error": "Некорректный JSON"}, status=400)
    if not isinstance(data, dict):
        return None, JsonResponse({"error": "Ожидается JSON-объект"}, status=400)
    return data, None


@csrf_exempt
@require_http_methods(["GET", "POST"])
def api_articles(request):
    if request.method == "GET":
        articles = [_serialize_article(a) for a in Article.objects.order_by("-created_at")]
        return JsonResponse({"articles": articles})

    data, error_response = _parse_json_body(request)
    if error_response:
        return error_response

    form = ArticleForm(data)
    if form.is_valid():
        article = form.save()
        return JsonResponse(_serialize_article(article), status=201)
    return JsonResponse({"errors": form.errors}, status=400)


@csrf_exempt
@require_http_methods(["GET", "PUT", "PATCH"])
def api_article_detail(request, id):
    try:
        article = Article.objects.get(pk=id)
    except Article.DoesNotExist:
        return JsonResponse({"error": "Статья не найдена"}, status=404)

    if request.method == "GET":
        return JsonResponse(_serialize_article(article))

    data, error_response = _parse_json_body(request)
    if error_response:
        return error_response

    if request.method == "PATCH":
        payload = {
            "title": data.get("title", article.title),
            "content": data.get("content", article.content),
        }
    else:
        payload = {
            "title": data.get("title", ""),
            "content": data.get("content", ""),
        }

    form = ArticleForm(payload, instance=article)
    if form.is_valid():
        article = form.save()
        return JsonResponse(_serialize_article(article))
    return JsonResponse({"errors": form.errors}, status=400)
