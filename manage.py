#!/usr/bin/env python
"""Django command-line utility for this project.

Students use this file to run commands such as:
python manage.py runserver
python manage.py migrate
python manage.py check
"""

import os
import sys


def main():
    """Run Django management commands."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "celery_project.settings")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django is not installed. Activate your virtual environment and run "
            "`pip install -r requirements.txt`."
        ) from exc

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
