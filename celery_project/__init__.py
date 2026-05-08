"""Load the Celery app when Django starts.

This makes sure Celery can discover tasks from installed Django apps.
"""

from .celery import app as celery_app

__all__ = ("celery_app",)
