#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt

cd student_information_system
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
