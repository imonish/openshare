#!/bin/sh
set -e

echo "Waiting for PostgreSQL..."

until pg_isready -h db -p 5432 -U postgres
do
  sleep 1
done

echo "PostgreSQL is ready."

echo "Running migrations..."

# Retry loop for migrations
until python manage.py migrate
do
  echo "Database not ready yet. Waiting..."
  sleep 2
done

echo "Starting Django server..."
exec python manage.py runserver 0.0.0.0:8000
