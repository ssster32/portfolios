import json

from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.http import JsonResponse
from django.views import View

from apps.portfolio.selectors import posts_visible_to

from .contracts import error_response, success_response
from .forms import GeneratePostTextForm, ReviewPostTextForm
from .models import AiAssistLog
from .services import generate_post_text, review_post_text


def request_data(request):
    if request.content_type.startswith("application/json"):
        try:
            return json.loads(request.body.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return {}
    return request.POST


def find_accessible_post(user, post_id):
    if not post_id:
        return None
    return posts_visible_to(user).filter(pk=post_id).first()


class GeneratePostTextView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if not settings.AI_ASSIST_ENABLED:
            raise Http404
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        form = GeneratePostTextForm(request_data(request))
        if not form.is_valid():
            return JsonResponse(
                error_response(AiAssistLog.Mode.GENERATE, form.errors),
                status=400,
            )
        data = form.cleaned_data
        post = find_accessible_post(request.user, data.get("post_id"))
        if data.get("post_id") and post is None:
            return JsonResponse(
                error_response(
                    AiAssistLog.Mode.GENERATE,
                    {"post_id": ["閲覧できる投稿が見つかりません。"]},
                ),
                status=404,
            )
        work_type = data.get("work_type") or (post.work_type if post else "")
        result = generate_post_text(
            title=data["title"],
            work_type=work_type,
            description_seed=data.get("description_seed", ""),
            target_reader=data.get("target_reader", ""),
            tone=data.get("tone", ""),
        )
        log = AiAssistLog.objects.create(
            user=request.user,
            post=post,
            mode=AiAssistLog.Mode.GENERATE,
            input_text=json.dumps(data, ensure_ascii=False, default=str),
            output_text=result.text,
        )
        return JsonResponse(
            success_response(
                AiAssistLog.Mode.GENERATE,
                {
                    "generated_text": result.text,
                    "warnings": [],
                },
                log=log,
            )
        )


class ReviewPostTextView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if not settings.AI_ASSIST_ENABLED:
            raise Http404
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        form = ReviewPostTextForm(request_data(request))
        if not form.is_valid():
            return JsonResponse(
                error_response(AiAssistLog.Mode.REVIEW, form.errors),
                status=400,
            )
        data = form.cleaned_data
        post = find_accessible_post(request.user, data.get("post_id"))
        if data.get("post_id") and post is None:
            return JsonResponse(
                error_response(
                    AiAssistLog.Mode.REVIEW,
                    {"post_id": ["閲覧できる投稿が見つかりません。"]},
                ),
                status=404,
            )
        result = review_post_text(
            text=data["text"],
            goal=data.get("goal", ""),
        )
        log = AiAssistLog.objects.create(
            user=request.user,
            post=post,
            mode=AiAssistLog.Mode.REVIEW,
            input_text=json.dumps(data, ensure_ascii=False, default=str),
            output_text=result.text,
        )
        return JsonResponse(
            success_response(
                AiAssistLog.Mode.REVIEW,
                {
                    "revised_text": result.text,
                    "feedback": result.feedback,
                },
                log=log,
            )
        )
