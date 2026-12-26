# Reusable code via Artifactory

When code is reused across many projects and I want it to be reusable across my team, I often package it as a reusable resource. Whether it is through Maven or pip, the goal is a single central resource for reusable code, so that all edits happen in one place and are shared across every project.

This example uses a mock Python module that connects to a mock enterprise S3 bucket, a `pyproject.toml` to make it a package, and a mock enterprise Artifactory.

## Files in this example

- [`mock_enterprise_s3_client/`](./mock_enterprise_s3_client/): the mock reusable package.
- [`pyproject.toml`](./mock_enterprise_s3_client/pyproject.toml): package name, version, and dependencies.
- [`src/mock_enterprise_s3/client.py`](./mock_enterprise_s3_client/src/mock_enterprise_s3/client.py): create, read, update, delete, and list operations.
- [`requirements.txt`](./requirements.txt): a consuming project pins the package version.
- [`Dockerfile`](./Dockerfile): a consuming project installs the package from Artifactory in the image build. Use this example directory as the Docker build context so `COPY requirements.txt` resolves correctly.

## The workflow

### 1. Package the code

The `pyproject.toml` turns the module into an installable package with a name, a version, and its dependencies.

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "mock-enterprise-s3-client"
version = "1.0.0"
dependencies = ["boto3>=1.34"]
```

### 2. Build and upload to Artifactory

Build the package, then upload it to the mock enterprise Artifactory repository. Credentials come from environment variables, never from source. On a pipeline, run these commands from the example directory.

```powershell
cd mock_enterprise_s3_client
python -m build
python -m twine upload --repository-url https://artifactory.example.com/api/pypi/pypi-local dist/*
```

Example upload output:

```text
Uploading mock_enterprise_s3_client-1.0.0-py3-none-any.whl
Uploading mock_enterprise_s3_client-1.0.0.tar.gz
View at: https://artifactory.example.com/ui/repos/tree/General/pypi-local/mock-enterprise-s3-client/1.0.0
```

`TWINE_USERNAME` and `TWINE_PASSWORD` are read from the environment by twine.

### 3. Install it from the deployment file

A consuming project pins the package version in `requirements.txt` and points pip at the Artifactory mirror in the Dockerfile.

```dockerfile
ENV PIP_INDEX_URL=https://artifactory.example.com/api/pypi/pypi-virtual/simple
RUN pip install --no-cache-dir -r requirements.txt
```

### 4. Use it in any project

```python
from mock_enterprise_s3 import MockEnterpriseS3Client

client = MockEnterpriseS3Client("reports-bucket")
client.create_object("2026/summary.txt", b"hello")
print(client.list_objects("2026/"))
```

## Why

- **One place to edit.** A fix in the S3 code is made once, released as a new version, and picked up by every project that bumps the pin.
- **Consistent behaviour.** Every project uses the same tested code instead of its own copy.
- **Controlled rollout.** Pinned versions let each project upgrade when it is ready.
