# Token optimizing

Large generated code is expensive to search. This example shows how I keep the token cost of an API client low, using a deliberately simple mock email API.

## Files in this example

- [api-spec.json](./api-spec.json): a tiny mock OpenAPI specification for a mail service (list, send, get, and delete messages, plus list labels).
- [generated_code/](./generated_code): the Python client generated from the specification, with one module per tag.
- [endpoints.md](./endpoints.md): the interface file that lists every endpoint in one place.
- [requirements.txt](./requirements.txt): the dependencies needed by the generated Python client.

## The workflow

1. **Convert the API specification into generated code.** A Python package turns `api-spec.json` into Python modules (`messages.py` and `labels.py`). The generation script is omitted for simplicity; this precursor step was completed before the generated code was added.
2. **Create an interface file.** A small script reads the specification and writes `endpoints.md` with the HTTP method, path, operation ID, module, and summary for every endpoint. The script is omitted for simplicity. Whenever the client is regenerated, regenerate the interface file too so the outputs do not drift.
3. **Point the prompt at the interface file first.** The prompt reads `endpoints.md` to find the right endpoint and opens a single generated module only when it needs the details.

## Why

The purpose is to limit the number of tokens used when a prompt has to search the generated code.

Without the interface file, the prompt has to grep across all of the generated code to find one endpoint. A real specification produces hundreds of modules and thousands of lines, so every search pulls a large amount of irrelevant code into the context.

With the interface file, the lookup is one small table:

```text
Before: grep generated_code/ -> many files and lines of boilerplate
After:  read endpoints.md    -> one row, then open one module for details
```

The same idea scales: the larger the generated client, the more tokens the interface file saves on every lookup.

## Keeping it in sync

The interface file is generated, not hand-written. These rules are located in [Token Optimizing](../../sample-copilot-instructions.md#token-optimizing) in `sample-copilot-instructions.md`, which tells the agent to read it first:

```markdown
- For endpoint lookups, read `endpoints.md` first and do not grep the generated code; open a module only for details.
- Generated code and `endpoints.md` are never hand-edited. Generate `endpoints.md` from `api-spec.json`; when generation automation exists, regenerate the client and the interface file together so they never drift.
```
