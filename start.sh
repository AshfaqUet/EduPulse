#!/bin/bash

echo "🔁 Running Alembic migrations..."
alembic upgrade head || echo "❌ Alembic migration failed"

if [ "$ENV" = "dev" ]; then
  echo "✅ Database is up. Running DB seed script..."
  python db-seed.py || echo "⚠️ DB seed failed or already applied."
fi

echo "🚀 Starting service: $@"
exec "$@"
