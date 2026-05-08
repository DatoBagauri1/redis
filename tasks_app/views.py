"""Django REST Framework views for starting Celery tasks."""

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .tasks import (
    delay_print_task,
    email_simulation_task,
    login_notification_task,
)


@api_view(["POST"])
def delay_task_view(request):
    """Start delay_print_task in the background."""
    text = request.data.get("text")

    if not text:
        return Response(
            {"error": "Text is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    # .delay() sends the job to Redis so the Celery worker can process it later.
    delay_print_task.delay(text)

    return Response(
        {
            "message": "Task started successfully",
            "task": "delay_print_task",
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
def email_task_view(request):
    """Start email_simulation_task in the background."""
    email = request.data.get("email")

    if not email:
        return Response(
            {"error": "Email is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    email_simulation_task.delay(email)

    return Response(
        {
            "message": "Task started successfully",
            "task": "email_simulation_task",
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
def login_demo_view(request):
    """Simulate login and start two background tasks."""
    username = request.data.get("username")
    email = request.data.get("email")

    if not username or not email:
        return Response(
            {"error": "Username and email are required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    login_notification_task.delay(username)
    email_simulation_task.delay(email)

    return Response(
        {"message": "Login successful. Background tasks started successfully"},
        status=status.HTTP_200_OK,
    )
