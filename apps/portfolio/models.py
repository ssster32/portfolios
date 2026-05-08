from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse


class Post(models.Model):
    class WorkType(models.TextChoices):
        IMAGE = "image", "画像作品"
        APP = "app", "アプリ作品"

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="portfolio_posts",
    )
    work_type = models.CharField(
        max_length=20,
        choices=WorkType.choices,
        default=WorkType.IMAGE,
    )
    title = models.CharField(max_length=120)
    description = models.TextField()
    image = models.FileField(upload_to="portfolio/images/", blank=True)
    image_data = models.TextField(blank=True)
    image_content_type = models.CharField(max_length=100, blank=True)
    file = models.FileField(upload_to="portfolio/files/", blank=True)
    external_url = models.URLField(blank=True)
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("portfolio:post_detail", kwargs={"pk": self.pk})

    @property
    def image_data_uri(self):
        if self.image_data and self.image_content_type:
            return f"data:{self.image_content_type};base64,{self.image_data}"
        return ""

    def clean(self):
        errors = {}

        if self.work_type == self.WorkType.IMAGE and not self.image:
            errors["image"] = "画像作品では代表画像を登録してください。"

        if self.work_type == self.WorkType.APP and not (self.external_url or self.file):
            message = "アプリ作品では公開URL・デモURL、または提出ファイルのどちらかを登録してください。"
            errors["external_url"] = message
            errors["file"] = message

        if errors:
            raise ValidationError(errors)

    def can_edit(self, user):
        from .permissions import can_edit_post

        return can_edit_post(user, self)
