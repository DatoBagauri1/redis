"""Celery background tasks.

Each function decorated with @shared_task can be started in the background
with .delay() from a Django view.
"""

import time

from celery import shared_task


@shared_task
def delay_print_task(text):
    """Wait 10 seconds, then print the received text in the worker console."""
    time.sleep(10)
    print(f"Delay task finished. Text: {text}")
    return f"Printed after delay: {text}"


@shared_task
def email_simulation_task(email):
    """Simulate sending an email by printing a success message."""
    print(f"Email successfully sent to {email}")
    return f"Email successfully sent to {email}"


@shared_task
def login_notification_task(username):
    """Simulate a login notification in the background."""
    print(f"User {username} logged in successfully")
    return f"Login notification completed for {username}"
