from django.urls import path

from .views import GeneratePostTextView, ReviewPostTextView


app_name = "ai_assist"

urlpatterns = [
    path("generate/", GeneratePostTextView.as_view(), name="generate"),
    path("review/", ReviewPostTextView.as_view(), name="review"),
]
