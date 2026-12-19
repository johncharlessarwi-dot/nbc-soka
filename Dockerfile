# Lightweight, non-root image for the NBC Ligi Kuu read-only API.
# Build: docker build -t nbc-ligikuu-data .
# Run:   docker run --rm -p 8000:8000 -v "$PWD/data:/app/data:ro" nbc-ligikuu-data

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_DIR=/app/data \
    PORT=8000

WORKDIR /app

# Install only the runtime dependencies needed by the API.
COPY requirements-api.txt ./
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements-api.txt \
    && groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --no-create-home app

# The API only reads bundled data; run without root privileges.
COPY --chown=app:app pyproject.toml README.md ABOUT.md ./
COPY --chown=app:app scraper ./scraper
COPY --chown=app:app api ./api
COPY --chown=app:app data ./data

RUN python -m pip install --no-cache-dir --no-deps -e . \
    && chown -R app:app /app

USER 10001:10001

EXPOSE 8000

CMD ["sh", "-c", "uvicorn api.app:app --host 0.0.0.0 --port ${PORT}"]
