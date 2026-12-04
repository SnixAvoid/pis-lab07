from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ArticleForm, SignupForm
from .models import Article

def archive(request):
    posts = Article.objects.all()
    return render(request, "articles/archive.html", {"posts": posts})


def get_article(request, article_id):
    post = get_object_or_404(Article, pk=article_id)
    return render(request, "articles/article.html", {"post": post})


def create_post(request):
    if not request.user.is_authenticated:
        raise Http404
    if request.method == "POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("get_article", article_id=post.pk)
    else:
        form = ArticleForm()
    return render(request, "articles/create_post.html", {"form": form})


def signup(request):
    if request.user.is_authenticated:
        return redirect("archive")
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignupForm()
    return render(request, "articles/signup.html", {"form": form})


def students(request):
    return render(request, "articles/students.html")
