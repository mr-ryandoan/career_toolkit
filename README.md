# Practical AI-Assisted Engineering

This personal career portfolio showcases my career toolkit and covers day-to-day examples of how I achieve productive results. The examples demonstrate my applied knowledge, thought patterns, and domain expertise.

Now that AI is deeply integrated into daily life, my priority in using it is being able to articulate my intentions clearly using domain language developed through strong fundamentals and proprietary knowledge related to my work environment.

Using the rules I developed through regular AI use, I apply my skills in the following ways:

## Table of Contents

- [Coding Rules](#coding-rules)
    - [1. Domain Knowledge and Language](#1-domain-knowledge-and-language)
        - [1.1 Prompting](#11-prompting)
        - [1.2 Capturing Enterprise DevOps Knowledge](#12-capturing-enterprise-devops-knowledge)
    - [2. Code Readability and Optimization](#2-code-readability-and-optimization)
        - [2.1 Explicit loops over complex comprehensions](#21-explicit-loops-over-complex-comprehensions)
        - [2.2 Inline and literal](#22-inline-and-literal)
        - [2.3 Consistent environment variable handling](#23-consistent-environment-variable-handling)
        - [2.4 Separating test data from test steps](#24-separating-test-data-from-test-steps)
        - [2.5 Non-deterministic output assertions](#25-non-deterministic-output-assertions)
    - [3. Linting - Catching mechanical failures](#3-linting---catching-mechanical-failures)
        - [3.1 Linting and validation](#31-linting-and-validation)
        - [3.2 Unused imports](#32-unused-imports)
        - [3.3 Broad exception handling](#33-broad-exception-handling)
        - [3.4 Formatting](#34-formatting)
    - [4. Verification - Double-checking output](#4-verification---double-checking-output)
        - [4.1 Use focused tests to verify fixes](#41-use-focused-tests-to-verify-fixes)
        - [4.2 Verifying assumptions](#42-verifying-assumptions)
        - [4.3 Observable outcomes (UI testing related)](#43-observable-outcomes-ui-testing-related)
        - [4.4 Environment checks](#44-environment-checks)
        - [4.5 Git SCM sanity checks](#45-git-scm-sanity-checks)
    - [5. Documentation - Keeping humans and agents aligned](#5-documentation---keeping-humans-and-agents-aligned)
        - [5.1 Project map](#51-project-map)
        - [5.2 Keep these in sync](#52-keep-these-in-sync)

## CODING RULES

Most of my coding nowadays relies on AI-generated output. Instead of micromanaging a single generative AI session, I use a prompt framework supported by context files such as [sample-copilot-instructions.md](./sample-copilot-instructions.md) and [skill.md](./high_level_examples/service-desk-agent/skill.md).

## <kbd>1</kbd> Domain Knowledge and Language
I provide the LLM with the domain language and knowledge it needs to understand the environment I am working in. This includes terminology, operating practices, and enterprise-specific constraints.

#### **1.1** Prompting

**Example: Domain-Specific Prompt**

> **Before - vague prompt**
>
> Get all issues from my Jira board and generate me a summary report.

> **After - specific prompt**
>
> Use this JQL query to retrieve issues from my Jira board:  
> `project = <ProjectKey> ORDER BY created DESC, priority DESC, updated DESC`  
> Generate a monthly summary report. Follow MCP server tool-call limits and break the request down as needed.

#### **1.2** Capturing Enterprise DevOps Knowledge

For enterprise deployment knowledge, I create reusable skills from useful information in archived chat sessions. These skills capture troubleshooting steps, deployment patterns, environment-specific terminology, and resolutions. I reuse this knowledge when applicable instead of starting from scratch each time.

At a high level, the process is:

1. Remove unneeded conversation details and keep the knowledge I can reuse.
2. Organize results using consistent domain language.
3. Use deployment-related trigger keywords and context to prompt the LLM to look through the relevant skill files when solving similar deployment problems.
4. Continue refining the skill as new successful patterns emerge.

**Example: CI/CD Skill Snippet**

```markdown
---
name: cicd-deployment-practices
description: Use when planning CI/CD pipelines, Kubernetes deployments, or API testing across environments.
---

# CI/CD and Deployment Practices

## Recommended practices

1. Break CI/CD into repeatable stages for dependency setup, testing, container builds, security scans, deployment, and smoke tests.
2. Use shared Kubernetes configuration with environment-specific overlays, health checks, and autoscaling.
3. Run the same API tests across environments by supplying each host at runtime.
4. Sanitize reusable troubleshooting guidance by replacing internal hosts, namespaces, project IDs, URLs, and secret paths with placeholders.
5. Document internal documentation links for frequently occurring issues so the fix is easy to find and reuse.
```

---

## <kbd>2</kbd> Code Readability and Optimization

To minimize micromanaging single-agent code generation, I enforce strict coding guidelines that balance readability, optimization, and semantics. These rules allow for:

- Quick debugging when agentic coding produces output that requires occasional human review.
- Appropriate performance and resource usage based on the scale of project requirements.
- Reduced language-specific semantics so that developers with various experience backgrounds can contribute easily.
- Clear error handling, consistency with codebase, and maintainable structure.

These guidelines are maintained in the [Code guidelines](./sample-copilot-instructions.md#code-guidelines) section of `sample-copilot-instructions.md`, ensuring the agent applies them across every edit.

#### **2.1** Explicit loops over complex comprehensions

Use explicit loops and `if` statements so the code stays readable for developers unfamiliar with Python idioms. Only use comprehensions when they can be understood at a glance—one loop, no nesting.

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

#### **2.2** Inline and literal

Keep existing logic and spell out full key names as string literals, instead of adding helpers, maps, or indirection that force readers to jump around the file. I enforce this when the codebase is simple so that it does not need code jumps or a separate file to maintain config settings.

```python
# Before: key name built from a pattern
for field in ("USER", "PASS"):
    config[field] = os.getenv("SERVICE_" + field)

# After: literal names, readable at a glance
service_user = os.getenv("SERVICE_USER")
service_pass = os.getenv("SERVICE_PASS")
```

#### **2.3** Consistent environment variable handling

Read environment variables with `os.getenv`, and use `os.environ` only when writing.

```python
# Read
api_url = os.getenv("API_URL")

# Write
os.environ.setdefault("API_URL", "https://api.example.com")
```

#### **2.4** Separating test data from test steps

Assign the input to a named variable first, then pass the variable, so the test data stays separate from the navigation steps.

```python
# Before: data buried inside the Playwright call
chat.get_by_role("textbox").fill("hello world")

# After: data named first
test_prompt = "hello world"
chat.get_by_role("textbox").fill(test_prompt)
```

#### **2.5** Non-deterministic output assertions

Match the stable keyword with a case-insensitive regex, never an exact sentence, as wording can change between LLM runs.

```python
# Before: breaks when the wording or casing changes
expect(reply).to_contain_text("Hello")

# After: tolerates alternative wordings
expect(reply).to_contain_text(re.compile(r"hello|hi|hey", re.IGNORECASE))
```

---

## <kbd>3</kbd> Linting - Catching mechanical failures

I use linting to catch mechanical failures early, such as formatting issues, invalid patterns, and common code-quality problems.

Example (from the [Linting and validation](./sample-copilot-instructions.md#linting-and-validation) section of `sample-copilot-instructions.md`):

#### **3.1** Linting and validation

- Treat configured lint, formatting, and type-check rules as required.
- Before finishing code changes, run the applicable checks. For this repository, use the local virtual environment and run the focused pytest command that covers the change.

If a lint, formatting, type-check, or test command fails, fix the underlying issue and never suppress or bypass the check.

#### **3.2** Unused imports

```python
# Before: unused imports remain
import os
import re
import json

from playwright.sync_api import expect

# After: remove unused imports
import re

from playwright.sync_api import expect
```

#### **3.3** Broad exception handling

```python
# Before: catches every exception and hides the failure
try:
    response = client.get_agent(agent_id)
except Exception:
    return None

# After: handles the known timeout explicitly
try:
    response = client.get_agent(agent_id)
except TimeoutError as error:
    logger.error("Timed out loading agent %s: %s", agent_id, error)
    raise
```

#### **3.4** Formatting

```python
# Before: missing argument spacing
def create_agent(name,description):
    return client.create_agent(name=name,description=description)

# After: consistent argument spacing
def create_agent(name, description):
    return client.create_agent(name=name, description=description)
```

---

## <kbd>4</kbd> Verification - Double-checking output

I never assume generated code is correct simply because it runs locally on my enterprise laptop. Instead, I validate results through testing, code reviews, and runtime evidence from an environment that closely mirrors cloud settings and resource limits. See the [Verification](./sample-copilot-instructions.md#verification) section of `sample-copilot-instructions.md`.

#### **4.1** Use focused tests to verify fixes

```python
# Before: crashes on empty list (IndexError)
def get_first_item(items):
    return items[0]

# After: safely returns None
def get_first_item(items):
    return items[0] if items else None

def test_get_first_item_empty():
    assert get_first_item([]) is None
```

```powershell
# Run focused test
.\.venv\Scripts\python.exe -m pytest -k test_get_first_item_empty
```

#### **4.2** Verifying assumptions

`.sample-env`

```dotenv
API_HOST=https://api.example.com/v1
```

```python
# Before: guessed the variable's format
api_url = "https://" + os.getenv("API_HOST") + "/v1"

# After: searched for existing usage first, which showed API_HOST already holds a full URL
api_url = os.getenv("API_HOST")
```

#### **4.3** Observable outcomes (UI testing related)

```python
# Before: fixed delay, passes or fails depending on speed
page.click("#save")
page.wait_for_timeout(3000)

# After: waits for the visible result
page.click("#save")
expect(page.get_by_text("Saved")).to_be_visible()
```

#### **4.4** Environment checks

```dockerfile
# Before: build environment may not match the cloud
FROM python:3.12.4-slim
```

```dockerfile
# After: maintained enterprise base image and package mirror
FROM https://example.com
ENV PIP_CERT=/etc/ssl/certs/ca-bundle.crt \
    PIP_INDEX_URL=https://example.com
```

```bash
# After: build and confirm the pip settings inside the container
docker build -t my-python-app .
docker run --rm my-python-app python -m pip config list -v
```

#### **4.5** Git SCM sanity checks

Before integrating work on a shared branch, fetch the latest remote commits and review them. Fetching updates remote-tracking branches; it does not change your working files or integrate the commits. Summarize the fetched commits and relevant file diffs for the developer, then wait for their approval before merging or rebasing. Before pushing, review `git status` and give the developer an overview of the pending changes; wait for their approval before continuing with the push.

```bash
# check which branch you are on and whether your working tree has local changes
git status --short --branch

# update remote-tracking branches without changing your working files
git fetch

# review commits fetched from the branch you track
git log --oneline 'HEAD..@{u}'
git diff 'HEAD..@{u}' -- path/to/shared_util.py

# after developer review and approval, merge if there are commits to integrate; otherwise skip
git merge '@{u}'

# review working-tree changes and generated output; summarize this status for the developer before pushing
git status --short

# Example output: these pending local changes may be unrelated to the merge
 M conftest.py
?? test_results/
?? .env

# After adding test_results/ and .env to .gitignore, only the intended conftest.py change remains
 M conftest.py
```

---

## <kbd>5</kbd> Documentation - Keeping humans and agents aligned

Documentation is part of the code, so keeping it current is a rule, not an afterthought.

#### **5.1** Project map

Every project starts with a [Project Map](./sample-copilot-instructions.md#project-map) that lists each key file and folder alongside a one-line purpose. This gives new contributors and AI agents an immediate overview of the layout without having to search the entire repository. Update the Project Map when key files or folders are added, removed, or renamed.
```markdown
# Project map

- `README.md`: the portfolio write-up of my AI-assisted engineering practices.
- `sample-copilot-instructions.md`: this sample instructions file.
- `high_level_examples/token-optimizing/`: the token optimizing example.
  - `token-optimizing.md`: the workflow and purpose.
  - `api-spec.json`: the mock API spec.
  - ...
```

#### **5.2** Keep these in sync

A [sync rule](./sample-copilot-instructions.md#keep-these-in-sync) updates related documentation files together, so one change does not leave the others stale.

```markdown
# Keep these in sync

- A new or renamed CLI flag, marker, or fixture updates `conftest.py`, `pytest.ini`, and `README.md`. (for pytest settings)
- A test case that is added, renamed, or removed also updates its list in `features.MD`. (in UI testing I have my test suites sorted by feature)
- A new dependency updates the project dependency manifest: `requirements.txt` for pip-only examples, `pyproject.toml` for packaged Python projects, or the equivalent manifest for another ecosystem.
- After a rename, search the whole repo for the old name, including comments and docs.
```

## Real World Examples (High-Level & Workplace Agnostic)

> **Disclaimer:** These examples are strictly illustrative. They are mock examples that attempt to show concepts and have no impact on real work environments.

- **Token optimizing** ([example](./high_level_examples/token-optimizing/token-optimizing.md), rules in the [Token optimizing](./sample-copilot-instructions.md#token-optimizing) section of `sample-copilot-instructions.md`)

  | **Aspect** | **Description** |
  |---|---|
  | **Problem** | Searching large generated code uses many prompt tokens. |
  | **Solution** | Generate an interface file that lists every API endpoint. Have the prompt read it first and open a generated module only when it needs details. |
  | **Why** | The prompt can find the right code with less searching and fewer tokens. |

- **Reusable code via Artifactory** ([example](./high_level_examples/reusable-code-via-artifactory/reusable-code-via-artifactory.md))

  | **Aspect** | **Description** |
  |---|---|
  | **Problem** | Shared code is duplicated or maintained separately across projects. |
  | **Solution** | Package it as a reusable resource, such as a Maven or pip package, and publish it to a central repository. |
  | **Why** | Teams can reuse the same code, and code is maintained in one place. |

- **Service desk agent** ([example](./high_level_examples/service-desk-agent/service-desk-agent.md))

  | **Aspect** | **Description** |
  |---|---|
  | **Problem** | A shared Jira Service Desk portal gets 20+ tickets a day across several teams. Manually finding my tickets takes about an hour. |
  | **Solution** | A scheduled agent applies my ownership rules to Jira tickets through Jira MCP, then sends my ticket report to me via Slack. |
  | **Why** | It saves about an hour of daily triage and applies the same rules consistently. |

