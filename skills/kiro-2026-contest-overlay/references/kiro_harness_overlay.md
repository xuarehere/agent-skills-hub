# Non-Intrusive Kiro Harness Overlay (For Completed Projects)

When a project is already built and verified, mount this Kiro overlay cleanly without breaking existing runtime behavior, dependencies, or tests:

## 1. `.kiro/` Directory Structure

| Folder / File | Purpose |
| :--- | :--- |
| `.kiro/specs/<feature>/requirements.md` | EARS-style behavioral requirements (`WHEN <trigger> THE <System> SHALL <response>`) |
| `.kiro/specs/<feature>/design.md` | Interfaces, architecture invariants, error boundaries, and numbered correctness properties |
| `.kiro/specs/<feature>/tasks.md` | Checklist mapping completed deliverables & regression checks |
| `.kiro/steering/*.md` | Always-on (`inclusion: always`) or file-matched (`fileMatchPattern`) engineering & safety rules |
| `.kiro/hooks/*.json` | Lightweight automation: pre-shell secret/remote guards, runtime dependency guards, doc-pair reminders, task verifiers |
| `.kiro/agents/<diag-agent>.md` | Purpose-built custom read-only agent answering a core diagnostic question for users/judges |
| `kiro-power/power.json` | Curated read-only command power for one-click checks/demos |
| `docs/kiro_en.md` / `docs/kiro.md` | Judge-facing guide explaining `.kiro/` specs, hooks, MCP tools, agents, and traceability from requirements -> PBT tests |

## 2. Read-Only MCP & Safety Guarantees

- If registering an MCP server for Kiro/agent workflows (`docs/kiro/mcp.json`), expose diagnostic & bounded sandbox execution tools **only** (`read-only` config views, never unapproved configuration mutations or production switches).
- Never commit local machine secrets or `.kiro/permissions.yaml` into the public repository.
- Link every requirement in `requirements.md` explicitly to numbered properties in `design.md` and docstrings in property-based tests so reviewers can trace requirements directly to automated proofs.
