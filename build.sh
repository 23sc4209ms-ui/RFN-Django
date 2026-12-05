#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
export DJANGO_SETTINGS_MODULE=student_information_system.student_information_system.settings
export PYTHONPATH=student_information_system:$PYTHONPATH
python manage.py collectstatic --no-input
python manage.py migrate
