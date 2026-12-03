from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from articles import views

urlpatterns = [
    path("", views.archive, name="archive"),
    path("article/new/", views.create_post, name="create_post"),
    path("article/<int:article_id>/", views.get_article, name="get_article"),
    path("register/", views.signup, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="articles/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("students/", views.students, name="students"),
    path("admin/", admin.site.urls),
]
