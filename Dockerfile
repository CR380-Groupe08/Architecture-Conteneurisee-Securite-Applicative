FROM python:3.11-slim

RUN groupadd -r appgroup && useradd -r -g appgroup appuser
WORKDIR /app
RUN apt-get update && apt-get install -y netcat-openbsd && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
RUN chown -R appuser:appgroup /app
USER appuser

EXPOSE 5000
# Remplacer :
# CMD ["python", "app.py"]

# Par :
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "app:app"]