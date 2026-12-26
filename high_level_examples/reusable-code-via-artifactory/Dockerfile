# Pinned enterprise base image with certs prebuilt
FROM registry.example.com/base/python:3.12.4-slim

# The shared package resolves from the enterprise Artifactory, not public PyPI
ENV PIP_CERT=/etc/ssl/certs/ca-bundle.crt \
    PIP_INDEX_URL=https://artifactory.example.com/api/pypi/pypi-virtual/simple

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
CMD ["python", "-m", "app.main"]
