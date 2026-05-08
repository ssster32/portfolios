from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django import forms

from .models import Profile


class SignupForm(UserCreationForm):
    bio = forms.CharField(
        label="ユーザー紹介文",
        required=False,
        widget=forms.Textarea(attrs={"rows": 4}),
        help_text="得意分野、制作テーマ、見てほしいポイントなどを入力できます。",
    )

    class Meta:
        model = get_user_model()
        fields = ("username", "email", "password1", "password2")
        labels = {
            "username": "ユーザー名",
            "email": "メールアドレス",
            "password1": "パスワード",
            "password2": "パスワード（確認）",
        }

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            profile, _ = Profile.objects.get_or_create(user=user)
            profile.bio = self.cleaned_data.get("bio", "")
            profile.save(update_fields=["bio"])
        return user
