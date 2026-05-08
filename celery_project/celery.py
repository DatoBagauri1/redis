"""Celery configuration for the Django project.

Celery reads the Django settings and uses Redis as the message broker.
"""

import os

from celery import Celery


# Tell Celery where the Django settings module is located.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "celery_project.settings")

# The name must match the Django project name used in the worker command.
app = Celery("celery_project")

# Load settings that start with CELERY_ from Django settings.py.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Automatically find tasks.py files inside installed Django apps.
app.autodiscover_tasks()
