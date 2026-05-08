from django.conf import settings
from django.db import models


class AiAssistLog(models.Model):
    class Mode(models.TextChoices):
        GENERATE = "generate", "Generate"
        REVIEW = "review", "Review"

    class Status(models.TextChoices):
        SUCCESS = "success", "Success"
        FAILED = "failed", "Failed"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ai_assist_logs",
    )
    post = models.ForeignKey(
        "portfolio.Post",
        on_delete=models.SET_NULL,
        related_name="ai_assist_logs",
        blank=True,
        null=True,
    )
    mode = models.CharField(max_length=20, choices=Mode.choices)
    input_text = models.TextField()
    output_text = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SUCCESS,
    )
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.mode}: {self.user}"
