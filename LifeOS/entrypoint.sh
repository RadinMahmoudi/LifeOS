#!/bin/sh
set -e

# Apply DB migrations
python manage.py migrate --noinput

# Collect static files
python manage.py collectstatic --noinput

# Start Gunicorn
exec gunicorn lifedashboard.wsgi --bind 0.0.0.0:${PORT:-8000} --workers 3 --log-level=info
