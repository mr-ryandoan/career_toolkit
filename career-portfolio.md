# Practical AI-Assisted Engineering

This personal career portfolio showcases my career toolkit and covers day-to-day examples of how I achieve productive results. The examples demonstrate my applied knowledge, thought patterns, and domain expertise.

Now that AI is deeply integrated into daily life, my priority in using it is being able to articulate my intentions clearly using domain language developed through strong fundamentals and proprietary knowledge related to my work environment.

By following rules I developed through regular AI usage, this is how I apply my skills:

## CODING RULES

Most of my coding nowadays relies on AI-generated output. Instead of micromanaging a single generative AI session, all my prompts follow a framework using the aid of context files (e.g. `copilot-instructions.md` and `skills.md`, see [sample-copilot-instructions.md](./sample-copilot-instructions.md)) that cover the following:

### 1. Domain Knowledge & Language

I give the LLM the domain language and domain knowledge it needs to understand the environment I am working in. This includes terminology, operating practices, constraints, and knowledge that are specific to the enterprise environment I'm working in.

**Example**

**Bad prompt**

> Get all issues from my Jira board and generate me a summary report.

**Good prompt**

> Use the following JQL query to retrieve issues from my Jira board:
>
> `project = <ProjectKey> ORDER BY created DESC, priority DESC, updated DESC`
>
> Generate a monthly summary report. Follow MCP server tool-call limits and break the request down as needed.

#### Capturing Enterprise DevOps Knowledge

For enterprise deployment knowledge I make reusable skills using the useful output from archived chat sessions. These skills capture troubleshooting steps, deployment patterns, environment-specific terminology, and resolutions. I often reuse that knowledge where applicable, instead of starting from scratch each time.

At a high level, the process is:

1. Remove unneeded conversation details and keep the knowledge I can reuse.
2. Organize results using consistent domain language.
3. Use deployment-related trigger keywords and context to prompt the LLM to look through the relevant skill files when solving similar deployment problems.
4. Continue refining the skill as new successful patterns emerge.

#### Practical Example (Workplace Agnostic)

1. Break CI/CD into repeatable stages for dependency setup, testing, container builds, security scans, deployment, and smoke tests.
2. Use shared Kubernetes configuration with environment-specific overlays, health checks, and autoscaling.
3. Run the same API tests across environments by supplying each host at runtime.
4. Sanitize reusable troubleshooting guidance by replacing internal hosts, namespaces, project IDs, URLs, and secret paths with placeholders.
5. Document internal documentation links as references for frequently occurring issues, so the fix is one lookup away instead of rediscovered each time.

### 2. Code that balances readability & optimization

To minimize having to micromanage single-agent code generation I use strict code guidelines that balance code readability, optimization, and semantics. The motivations for these rules include:

- Quick debugging when agentic coding produces output that requires occasional human review.
- Appropriate performance and resource usage based on the scale of project requirements.
- Reduced language-specific semantics so that developers with various experience backgrounds can easily contribute.
- Clear error handling, consistency with codebase, and maintainable structure.

These guidelines are maintained in `.github/copilot-instructions.md`, so the agent applies them on every edit. See the "Code guidelines" section of [sample-copilot-instructions.md](./sample-copilot-instructions.md).

#### 1. Explicit loops over complex comprehensions

Use explicit loops and `if` statements so developers who do not know Python idioms can follow the code. A comprehension is fine when it is simple enough to understand at a glance (one loop, no nesting).

```python
# Before: nested comprehension is hard to scan
names = [u["name"] for g in groups for u in g["users"] if u["active"]]

# After: explicit loops
names = []
for group in groups:
    for user in group["users"]:
        if user["active"]:
            names.append(user["name"])

# Still fine: one loop, simple filter
evens = [i for i in range(10) if i % 2 == 0]
```

#### 2. Inline and literal

Keep logic where it is used and spell out full key names as literals, instead of adding helpers, maps, or indirection that force readers to jump around the file. I enforce this while the code is small enough that it does not need code jumps or a separate file to maintain config settings.

```python
# Before: key name built from a pattern
for field in ("USER", "PASS"):
    config[field] = os.getenv("SERVICE_" + field)

# After: literal names, readable at a glance
service_user = os.getenv("SERVICE_USER")
service_pass = os.getenv("SERVICE_PASS")
```

#### 3. Clean environment variable handling

Read environment variables with `os.getenv`, and use `os.environ` only when writing.

```python
# Read
api_url = os.getenv("API_URL")

# Write
os.environ.setdefault("API_URL", "https://api.example.com")
```

#### 4. Test data separate from test steps

Assign the input to a named variable first, then pass the variable, so the test data stays separate from the navigation steps.

```python
# Before: data buried inside the Playwright call
chat.get_by_role("textbox").fill("hello world")

# After: data named first
test_prompt = "hello world"
chat.get_by_role("textbox").fill(test_prompt)
```

#### 5. Assertions that tolerate non-deterministic output

Match the stable keyword with a case-insensitive regex, never an exact sentence, because wording changes between runs.

```python
# Before: breaks when the wording or casing changes
expect(reply).to_contain_text("Hello")

# After: tolerates alternative wordings
expect(reply).to_contain_text(re.compile(r"hello|hi|hey", re.IGNORECASE))
```

### 3. Linting, to catch mechanical failures

I use linting to catch mechanical failures early, such as formatting issues, invalid patterns, and common code-quality problems.

Example (from the "Linting and validation" section of [sample-copilot-instructions.md](./sample-copilot-instructions.md)):

#### Linting and validation

- Treat configured lint, formatting, and type-check rules as required.
- Before finishing code changes, run the applicable checks. For this repository, use the local virtual environment and run the focused pytest command that covers the change.

If a lint, formatting, type-check, or test command fails, fix the underlying issue instead of suppressing or bypassing the check.

#### 1. Unused imports

**Before:**

```python
import os
import re
import json

from playwright.sync_api import expect
```

**After:**

```python
import re

from playwright.sync_api import expect
```

The linter reports unused imports, and the unused imports should be removed.

#### 2. Broad exception handling

**Before:**

```python
try:
    response = client.get_agent(agent_id)
except Exception:
    return None
```

**After:**

```python
try:
    response = client.get_agent(agent_id)
except TimeoutError as error:
    logger.error("Timed out loading agent %s: %s", agent_id, error)
    raise
```

The code handles the known failure explicitly instead of hiding every possible error.

#### 3. Formatting

**Before:**

```python
def create_agent(name,description):
    return client.create_agent(name=name,description=description)
```

**After:**

```python
def create_agent(name, description):
    return client.create_agent(name=name, description=description)
```

Input arguments have consistent spacing where needed. 

### 4. Verification, to double check output

I do not assume generated output is correct just because it runs on my enterprise laptop. I use testing, reviews, and evidence from the running system to double-check the result. This means running code in an environment that most closely resembles cloud environment settings and resource limits. See the "Verification" section of [sample-copilot-instructions.md](./sample-copilot-instructions.md).

#### 1. Focused tests

Run the smallest focused test or validation check that covers the change, then investigate and fix failures instead of bypassing them.

```powershell
# Run only the test that covers the change
.\.venv\Scripts\python.exe -m pytest tests/test_orders.py::test_total_includes_tax
```

If it fails, fix the cause instead of skipping or loosening the test:

```python
# Before: failure hidden by a skip
@pytest.mark.skip(reason="flaky")
def test_total_includes_tax():
    assert calculate_total(100) == 108

# After: root cause fixed (tax rate was applied twice)
def calculate_total(subtotal):
    return subtotal * (1 + TAX_RATE)
```

#### 2. Verifying assumptions

Verify assumptions against existing code and configuration before changing behavior, especially when wiring environment-specific values.

```python
# Before: guessed the variable's format
api_url = "https://" + os.getenv("API_HOST") + "/v1"

# After: searched for existing usage first, which showed API_HOST already holds a full URL
api_url = os.getenv("API_HOST")
```

#### 3. Observable outcomes (UI testing related)

Verify observable outcomes, such as a UI state or returned result, instead of relying on fixed delays or assuming that execution means success.

```python
# Before: fixed delay, passes or fails depending on speed
page.click("#save")
page.wait_for_timeout(3000)

# After: waits for the visible result
page.click("#save")
expect(page.get_by_text("Saved")).to_be_visible()
```

#### 4. Environment checks

Check that the build environment matches the cloud before trusting a result. In an enterprise environment I would use a maintained, CVE-clean enterprise Docker image, validate the `pip.ini` index, the proxy and certs, and ensure the Artifactory mirrors are wired in the Dockerfile.

```dockerfile
# Enterprise base images are prebuilt with certs, and the mirror is set in the Dockerfile
FROM registry.example.com/base/python:3.12.4-slim
ENV PIP_CERT=/etc/ssl/certs/ca-bundle.crt \
    PIP_INDEX_URL=https://artifactory.example.com/api/pypi/pypi-remote/simple
```

```powershell
# Confirm which pip settings are in effect
.\.venv\Scripts\python.exe -m pip config list
```

#### 5. Git status check before pushing

I run `git status` every time before pushing to Git SCM. This confirms I am only pushing finalized changes and catches anything that should belong in `.gitignore`.

```powershell
git status --short
```

Example output:

```text
 M conftest.py
?? test_results/
?? .env
```

Here `conftest.py` is an intended change. `test_results/` and `.env` are generated output and local secrets, so they get added to `.gitignore` instead of being committed.

### 5. Documentation, to keep humans and agents aligned

Documentation is part of the code, so I keep it current and treat it as a rule, not an afterthought. This guidance also lives in `.github/copilot-instructions.md`. See [sample-copilot-instructions.md](./sample-copilot-instructions.md) for the "Project map" and "Keep these in sync" sections.

#### 1. Project map

Every project starts with a project map section that lists each key file and folder with a one-line purpose. It gives a new contributor or an agent the layout without searching the whole repo, and a net-new file, fixture, marker, or CLI flag must add its own entry in the same change.

```markdown
# Project map

- `conftest.py`: CLI flags, shared fixtures, and report hooks.
- `pytest.ini`: test discovery, logging, timeouts, and registered markers.
- `generated/`: generated code, never hand-edited.
```

#### 2. Sync rule

A sync rule keeps related documentation files updated together, so one change does not leave the others stale.

```markdown
# Keep these in sync

- A new or renamed CLI flag, marker, or fixture updates `conftest.py`, `pytest.ini`, and `README.md`. (for pytest settings)
- A test case that is added, renamed, or removed also updates its list in `features.MD`. (in UI testing I have my test suites sorted by feature)
- A new dependency goes in `requirements.txt`.
- After a rename, search the whole repo for the old name, including comments and docs.
```

## Real World Examples (High-Level & Workplace Agnostic)

> **Disclaimer:** These examples are strictly illustrative. They are mock examples that attempt to show concepts and have no impact on real work environments.

- **Token optimizing** ([example](./high_level_examples/token-optimizing/token-optimizing.md), rules in the "Token optimizing" section of [sample-copilot-instructions.md](./sample-copilot-instructions.md))

  Large generated code is expensive for an AI prompt to search. I convert an API spec into generated code, then create an interface file that lists every endpoint in one place. The prompt reads that small file first and opens a single generated module only for details, which limits the number of tokens used when it would otherwise grep the generated code.

- **Making code reusable through Artifactory** ([example](./high_level_examples/reusable-code-via-artifactory/reusable-code-via-artifactory.md))

  When code is reused across many projects and I want it to be reusable across my team, I often package it as a reusable resource. Whether it is through Maven or pip, the goal is a single central resource for reusable code, so that all edits happen in one place and are shared across every project.

- **Service desk agent** ([example](./high_level_examples/service-desk-agent/service-desk-agent.md))

  The Jira Service Desk portal gets about 20+ tickets a day (not counting live chat channels like Slack and Webex), and they can belong to the product team, site reliability engineering (SRE) team, MCP developers, or contractors. I built an agent that applies my ownership rules, which I used to apply by hand, to pick out the tickets that are mine, saving about an hour of daily triage. An Elastic Watcher schedule runs a cron job that calls the agent with its built-in `skill.md` file and an attached Jira MCP, then posts the response to a Slack channel through a Slack bot.

  ```text
  Elastic Watcher (schedule) cron job -> agent (skill.md + Jira MCP) -> Slack bot -> Slack channel
  ```
