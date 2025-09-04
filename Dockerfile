
# Multi-stage build is overkill here, but we keep it simple & testable
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     PIP_NO_CACHE_DIR=1     FLASK_ENV=production

WORKDIR /app

# System deps (if needed later, keep minimal for now)
RUN apt-get update && apt-get install -y --no-install-recommends     curl   && rm -rf /var/lib/apt/lists/*

# Copy and install Python deps first (better caching)
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy the source
COPY . .

# Default command runs the web app via gunicorn
CMD ["gunicorn", "-c", "gunicorn.conf.py", "app:create_app()"]
