import base64

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import PostForm
from .models import Post
from .permissions import can_delete_post, can_edit_post
from .selectors import filter_by_search_query, filter_by_work_type, posts_visible_to


def post_image(request, pk):
    try:
        post = posts_visible_to(request.user).get(pk=pk)
    except Post.DoesNotExist as exc:
        raise Http404("Image not found") from exc

    if not post.image_data or not post.image_content_type:
        raise Http404("Image not stored in database")

    try:
        image_bytes = base64.b64decode(post.image_data)
    except ValueError as exc:
        raise Http404("Invalid image data") from exc

    return HttpResponse(image_bytes, content_type=post.image_content_type)


class PostListView(ListView):
    model = Post
    template_name = "portfolio/post_list.html"
    context_object_name = "posts"
    paginate_by = 12

    def get_queryset(self):
        queryset = posts_visible_to(self.request.user)
        queryset = filter_by_work_type(queryset, self.request.GET.get("work_type"))
        return filter_by_search_query(queryset, self.request.GET.get("q", "").strip())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["work_type"] = self.request.GET.get("work_type", "")
        context["query"] = self.request.GET.get("q", "").strip()
        context["work_type_choices"] = Post.WorkType.choices
        context["work_type_image"] = Post.WorkType.IMAGE
        context["work_type_app"] = Post.WorkType.APP
        return context


class PostDetailView(DetailView):
    model = Post
    template_name = "portfolio/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return posts_visible_to(self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["can_edit"] = self.object.can_edit(self.request.user)
        context["can_delete"] = can_delete_post(self.request.user, self.object)
        context["work_type_choices"] = Post.WorkType.choices
        context["work_type_image"] = Post.WorkType.IMAGE
        context["work_type_app"] = Post.WorkType.APP
        return context


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "portfolio/post_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form_mode"] = "create"
        context["work_type_choices"] = Post.WorkType.choices
        context["work_type_image"] = Post.WorkType.IMAGE
        context["work_type_app"] = Post.WorkType.APP
        return context

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostOwnerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    model = Post

    def test_func(self):
        post = self.get_object()
        return can_edit_post(self.request.user, post)


class PostUpdateView(PostOwnerRequiredMixin, UpdateView):
    form_class = PostForm
    template_name = "portfolio/post_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form_mode"] = "edit"
        context["work_type_choices"] = Post.WorkType.choices
        context["work_type_image"] = Post.WorkType.IMAGE
        context["work_type_app"] = Post.WorkType.APP
        return context


class PostDeleteView(PostOwnerRequiredMixin, DeleteView):
    template_name = "portfolio/post_confirm_delete.html"
    success_url = reverse_lazy("portfolio:post_list")

    def test_func(self):
        post = self.get_object()
        return can_delete_post(self.request.user, post)
