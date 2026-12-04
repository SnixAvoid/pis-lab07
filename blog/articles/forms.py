from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ("title", "text")
        widgets = {"text": forms.Textarea(attrs={"rows": 6})}
        error_messages = {"title": {"unique": "Статья с таким заголовком уже есть."}}


class SignupForm(UserCreationForm):
    def clean_username(self):
        username = self.cleaned_data["username"]
        if self._meta.model.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Это имя пользователя уже занято.")
        return username
