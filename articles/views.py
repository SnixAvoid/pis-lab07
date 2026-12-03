from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ArticleForm, SignupForm
from .models import Article

def archive(request):
    posts = Article.objects.select_related("author")
    return render(request, "articles/archive.html", {"posts": posts})


def get_article(request, article_id):
    post = get_object_or_404(Article.objects.select_related("author"), pk=article_id)
    return render(request, "articles/article.html", {"post": post})


def create_post(request):
    if not request.user.is_authenticated:
        raise Http404
    form = ArticleForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        return redirect("get_article", article_id=post.pk)
    return render(request, "articles/create_post.html", {"form": form})


def signup(request):
    if request.user.is_authenticated:
        return redirect("archive")
    form = SignupForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "articles/signup.html", {"form": form})


def students(request):
    return render(request, "articles/students.html")
