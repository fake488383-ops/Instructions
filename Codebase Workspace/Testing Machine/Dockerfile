FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends git ca-certificates bash \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --shell /bin/bash tester

WORKDIR /workspace

RUN mkdir -p /workspace /test-projects /test-data /test-results /config \
    && chown -R tester:tester /workspace /test-projects /test-data /test-results /config

USER tester
CMD ["sleep", "infinity"]
