from django.urls import path

from .views import (
    DashboardIndexView,
    DashboardPostDeleteView,
    DashboardPostDetailView,
    DashboardPostListView,
    DashboardUserDetailView,
    DashboardUserListView,
)


app_name = "dashboard"

urlpatterns = [
    path("", DashboardIndexView.as_view(), name="index"),
    path("users/", DashboardUserListView.as_view(), name="user_list"),
    path("users/<int:pk>/", DashboardUserDetailView.as_view(), name="user_detail"),
    path("posts/", DashboardPostListView.as_view(), name="post_list"),
    path("posts/<int:pk>/", DashboardPostDetailView.as_view(), name="post_detail"),
    path("posts/<int:pk>/delete/", DashboardPostDeleteView.as_view(), name="post_delete"),
]
