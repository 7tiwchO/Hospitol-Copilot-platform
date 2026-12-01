FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000 \
    DATABASE_URL=sqlite:////data/clinic.db

WORKDIR /app

RUN useradd --create-home --shell /bin/bash hackcure \
    && mkdir -p /data /app/dashboard/certs \
    && chown -R hackcure:hackcure /data /app

COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/requirements.txt

COPY --chown=hackcure:hackcure contracts /app/contracts
COPY --chown=hackcure:hackcure simulator /app/simulator
COPY --chown=hackcure:hackcure dashboard /app/dashboard

USER hackcure

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD ["python", "/app/dashboard/healthcheck.py"]

WORKDIR /app/dashboard
CMD ["python", "serve.py", "--host", "0.0.0.0", "--port", "8000"]
