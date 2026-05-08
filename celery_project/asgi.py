"""ASGI config for celery_project.

ASGI is used by async-capable web servers. It is included by Django by default.
"""

import os

from django.core.asgi import get_asgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "celery_project.settings")

application = get_asgi_application()
