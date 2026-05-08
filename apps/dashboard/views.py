from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import DeleteView, DetailView, ListView, TemplateView

from apps.portfolio.permissions import can_use_dashboard
from apps.portfolio.permissions import can_delete_post
from apps.portfolio.selectors import filter_by_work_type, posts_for_dashboard
from apps.portfolio.models import Post


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Use backend's dashboard policy for every custom admin screen."""

    def test_func(self):
        return can_use_dashboard(self.request.user)

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        raise PermissionDenied


class DashboardIndexView(StaffRequiredMixin, TemplateView):
    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        User = get_user_model()
        posts = posts_for_dashboard(self.request.user)
        context.update(
            {
                "user_count": User.objects.count(),
                "post_count": posts.count(),
                "public_post_count": posts.filter(is_public=True).count(),
                "private_post_count": posts.filter(is_public=False).count(),
                "image_post_count": posts.filter(work_type=Post.WorkType.IMAGE).count(),
                "app_post_count": posts.filter(work_type=Post.WorkType.APP).count(),
                "recent_posts": posts[:5],
                "work_type_choices": Post.WorkType.choices,
                "work_type_image": Post.WorkType.IMAGE,
                "work_type_app": Post.WorkType.APP,
            }
        )
        return context


class DashboardUserListView(StaffRequiredMixin, ListView):
    template_name = "dashboard/user_list.html"
    context_object_name = "users"
    paginate_by = 20

    def get_queryset(self):
        User = get_user_model()
        return User.objects.annotate(post_count=Count("portfolio_posts")).order_by("-date_joined")


class DashboardUserDetailView(StaffRequiredMixin, DetailView):
    template_name = "dashboard/user_detail.html"
    context_object_name = "target_user"

    def get_queryset(self):
        User = get_user_model()
        return User.objects.annotate(
            post_count=Count("portfolio_posts"),
            public_post_count=Count("portfolio_posts", filter=Q(portfolio_posts__is_public=True)),
            private_post_count=Count("portfolio_posts", filter=Q(portfolio_posts__is_public=False)),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["posts"] = posts_for_dashboard(self.request.user).filter(author=self.object)
        return context


class DashboardPostListView(StaffRequiredMixin, ListView):
    model = Post
    template_name = "dashboard/post_list.html"
    context_object_name = "posts"
    paginate_by = 20

    def get_queryset(self):
        queryset = posts_for_dashboard(self.request.user)
        visibility = self.request.GET.get("visibility")
        work_type = self.request.GET.get("work_type")
        query = self.request.GET.get("q")

        if visibility == "public":
            queryset = queryset.filter(is_public=True)
        elif visibility == "private":
            queryset = queryset.filter(is_public=False)

        queryset = filter_by_work_type(queryset, work_type)

        if query:
            queryset = queryset.filter(
                Q(title__icontains=query)
                | Q(description__icontains=query)
                | Q(author__username__icontains=query)
                | Q(author__email__icontains=query)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["visibility"] = self.request.GET.get("visibility", "")
        context["work_type"] = self.request.GET.get("work_type", "")
        context["work_type_choices"] = Post.WorkType.choices
        context["work_type_image"] = Post.WorkType.IMAGE
        context["work_type_app"] = Post.WorkType.APP
        context["query"] = self.request.GET.get("q", "")
        return context


class DashboardPostDetailView(StaffRequiredMixin, DetailView):
    model = Post
    template_name = "dashboard/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return posts_for_dashboard(self.request.user)


class DashboardPostDeleteView(StaffRequiredMixin, DeleteView):
    model = Post
    template_name = "dashboard/post_confirm_delete.html"
    context_object_name = "post"
    success_url = reverse_lazy("dashboard:post_list")

    def get_queryset(self):
        return posts_for_dashboard(self.request.user)

    def get_object(self, queryset=None):
        post = super().get_object(queryset)
        if not can_delete_post(self.request.user, post):
            raise PermissionDenied
        return post

    def form_valid(self, form):
        messages.success(self.request, "投稿を削除しました。")
        return super().form_valid(form)
