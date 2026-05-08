from django.db.models import Q

from .models import Post
from .permissions import can_use_dashboard


def is_valid_work_type(work_type):
    return work_type in Post.WorkType.values


def filter_by_work_type(queryset, work_type):
    if is_valid_work_type(work_type):
        return queryset.filter(work_type=work_type)
    return queryset


def public_posts_for_company_viewer():
    return Post.objects.select_related("author", "author__profile").filter(is_public=True)


def filter_by_search_query(queryset, search_query):
    if not search_query:
        return queryset
    return queryset.filter(
        Q(title__icontains=search_query)
        | Q(description__icontains=search_query)
        | Q(author__username__icontains=search_query)
        | Q(author__profile__bio__icontains=search_query)
    ).distinct()


def posts_visible_to(user):
    queryset = Post.objects.select_related("author", "author__profile")
    if can_use_dashboard(user):
        return queryset
    if user.is_authenticated:
        return queryset.filter(Q(is_public=True) | Q(author=user))
    return public_posts_for_company_viewer()


def posts_for_dashboard(user):
    if not can_use_dashboard(user):
        return Post.objects.none()
    return Post.objects.select_related("author")
