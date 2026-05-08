from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView


urlpatterns = [
    path("", RedirectView.as_view(pattern_name="portfolio:post_list", permanent=False), name="home"),
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("portfolio/", include("apps.portfolio.urls")),
    path("dashboard/", include("apps.dashboard.urls")),
]

if settings.AI_ASSIST_ENABLED:
    urlpatterns.append(path("ai/", include("apps.ai_assist.urls")))

if settings.DEBUG or getattr(settings, "SERVE_MEDIA_FILES", False):
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
        insecure=not settings.DEBUG,
    )
