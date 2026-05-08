"""WSGI config for celery_project.

WSGI is used by traditional Python web servers.
"""

import os

from django.core.wsgi import get_wsgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "celery_project.settings")

application = get_wsgi_application()
