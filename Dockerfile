# The orchestrator (aoc.py). Solutions run in the containers from languages/*/Dockerfile.
# The project itself is not copied in: compose mounts it at run time.
FROM python:3.13-slim

# Docker CLI only (no daemon), to build and start the language containers next to this one.
COPY --from=docker:28-cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker:28-cli /usr/local/libexec/docker/cli-plugins/docker-buildx /usr/local/libexec/docker/cli-plugins/docker-buildx

COPY requirements.txt requirements-dev.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements-dev.txt

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
ENTRYPOINT ["python", "aoc.py"]
