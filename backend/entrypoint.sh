#!/bin/sh
set -e
python manage.py migrate --noinput
python manage.py seed_demo
exec gunicorn config.wsgi:application --bind 0.0.0.0:8741 --workers 2 --threads 4 --timeout 60
