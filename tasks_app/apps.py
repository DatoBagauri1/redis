"""Application configuration for tasks_app."""

from django.apps import AppConfig


class TasksAppConfig(AppConfig):
    """Basic Django app configuration."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "tasks_app"
