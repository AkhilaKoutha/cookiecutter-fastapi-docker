# syntax=docker/dockerfile:1.7
FROM python:{{ cookiecutter.python_version }}-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (add as needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl && rm -rf /var/lib/apt/lists/*

# Create venv for dependencies (cache-friendly)
RUN python -m venv /venv
ENV PATH="/venv/bin:$PATH"

COPY requirements.txt ./
RUN pip install -U pip && pip install -r requirements.txt

# --- Runtime image
FROM python:{{ cookiecutter.python_version }}-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/venv/bin:$PATH"
WORKDIR /app

COPY --from=base /venv /venv
COPY src ./src
COPY pyproject.toml ./

EXPOSE 8000
CMD ["uvicorn", "{{ cookiecutter.package_name }}.main:app", "--host", "0.0.0.0", "--port", "8000"]