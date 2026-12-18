FROM python:3.12-slim

ENV PYTHONPATH=/repo \
    PYTHONDONTWRITEBYTECODE=1
WORKDIR /repo

COPY requirements-export.txt /tmp/requirements-export.txt
RUN python -m pip install --no-cache-dir -r /tmp/requirements-export.txt \
    && python -m pip check
