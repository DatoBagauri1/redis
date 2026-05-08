"""Main URL configuration for celery_project."""

from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    # All task-related API endpoints are grouped under /api/.
    path("api/", include("tasks_app.urls")),
]
