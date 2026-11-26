#!/bin/sh
until python manage.py migrate --check
do
  sleep 2
done
while true
do
  python manage.py open_due_tenders
  sleep 20
done
