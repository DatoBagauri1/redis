"""URL routes for task API endpoints."""

from django.urls import path

from .views import delay_task_view, email_task_view, login_demo_view


urlpatterns = [
    path("delay-task/", delay_task_view, name="delay-task"),
    path("email-task/", email_task_view, name="email-task"),
    path("login-demo/", login_demo_view, name="login-demo"),
]
