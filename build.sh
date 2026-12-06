#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
cd student_information_system
python manage.py collectstatic --no-input
python manage.py migrate
DJANGO_SUPERUSER_PASSWORD=adminpassword123 python manage.py createsuperuser --noinput --username admin --email admin@example.com || true
