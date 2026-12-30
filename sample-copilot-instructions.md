# Project map

- `README.md`: the portfolio write-up of my AI-assisted engineering practices.
- `sample-copilot-instructions.md`: this sample instructions file.
- `high_level_examples/token-optimizing/`: the token optimizing example.
  - `token-optimizing.md`: the workflow and purpose.
  - `api-spec.json`: the mock API spec.
  - `generated_code/`: the code generated from the spec, never hand-edited.
  - `endpoints.md`: the interface file that indexes every endpoint.
  - `requirements.txt`: the dependencies for the generated Python client.
- `high_level_examples/reusable-code-via-artifactory/`: the reusable code example.
  - `reusable-code-via-artifactory.md`: the workflow and purpose.
  - `mock_enterprise_s3_client/`: the mock packaged S3 module with its `pyproject.toml`.
  - `requirements.txt` and `Dockerfile`: a consuming project installing the package from Artifactory.
- `high_level_examples/service-desk-agent/`: the service desk agent example.
  - `service-desk-agent.md`: the problem, flow diagram, and high-level skill rules.

When you add a net-new file, fixture, marker, or CLI flag, add a one-line entry for it to this map in the same change.

# Running commands

- Always run Python, pytest, and pip from the project's local venv, never a global interpreter.
- Example focused test command (replace the test name with the one covering the change): `.\.venv\Scripts\python.exe -m pytest -k test_get_first_item_empty`.
- Never print proxy or credential environment variables in output.

# Linting and validation

- Treat configured lint, formatting, and type-check rules as required.
- Before finishing code changes, run the applicable checks and the focused pytest command that covers the change.
- If a lint, formatting, type-check, or test command fails, fix the underlying issue instead of suppressing or bypassing the check.
- Follow the project conventions when a linter cannot enforce the rule.

# Keep these in sync

- A new or renamed CLI flag, marker, or fixture updates `conftest.py`, `pytest.ini`, and `README.md`. (for pytest settings)
- A test case that is added, renamed, or removed also updates its list in `features.MD`. (in UI testing I have my test suites sorted by feature)
- A new dependency updates the project dependency manifest: `requirements.txt` for pip-only examples, `pyproject.toml` for packaged Python projects, or the equivalent manifest for another ecosystem.
- After a rename, search the whole repo for the old name, including comments and docs.

# Code guidelines

- Use explicit loops and `if` statements instead of complex comprehensions.
- A comprehension is allowed when it is simple enough to understand at a glance (one loop, no nesting).
- Keep logic inline where it is used, and spell out full key names as literals instead of building them from patterns.
- Apply this only while the code is small enough that it does not need code jumps or a separate file to maintain config settings.
- Prefer `os.getenv` for reading environment variables.
- Use `os.environ` only when writing (e.g. `setdefault`).
- Before introducing a config value or env var into new code, check how existing code already consumes it and match that meaning.
- Never guess a value's format.
- Fix the root cause, never the symptom.
- Do not patch a mismatch at the call site with string stripping, extra conditionals, or try/except.
- Wait for UI state with Playwright `expect(...)`, never with fixed sleeps like `wait_for_timeout`.
- In Playwright tests for AI interfaces, assign the input to a `test_prompt` variable first, then pass that variable to `.fill(...)`.
- AI responses are non-deterministic, so write every text assert on an AI reply with a case-insensitive regex. Match the stable keyword, not a full sentence.

# Verification

- Run the smallest focused test or validation check that covers the change, then fix failures instead of bypassing them.
- Verify assumptions against existing code and configuration before changing behavior.
- Verify observable outcomes, such as a UI state or returned result, instead of relying on fixed delays.
- Check that the build environment matches the cloud: an actively maintained, CVE-clean base image, the pip index settings, the proxy and certs, and the mirrors configured in the Dockerfile.
- Before integrating work on a shared branch, run `git fetch` and review the upstream commits and relevant file diff. Fetching updates remote-tracking branches but does not change working files. Present an overview of the fetched commits and relevant diffs for my review, then wait for my decision before merging the upstream branch or rebasing unshared commits according to the team workflow; resolve conflicts before continuing.
- Run `git status` before every push and present an overview of pending changes for my review. Wait for my decision before pushing, and confirm only finalized changes will go up and anything that belongs in `.gitignore` is handled.

# Token optimizing

- For endpoint lookups, read `endpoints.md` first and do not grep the generated code; open a module only for details.
- Generated code and `endpoints.md` are never hand-edited. Generate `endpoints.md` from `api-spec.json`; when generation automation exists, regenerate the client and the interface file together so they never drift.
