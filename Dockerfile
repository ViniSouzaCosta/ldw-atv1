FROM python:3.14-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY pyproject.toml uv.lock .
RUN pip install --no-cache-dir .

COPY apps/backend ./apps/backend
WORKDIR /app/apps/backend

EXPOSE 5000
CMD ["uv", "run", "python", "src/app.py"]
