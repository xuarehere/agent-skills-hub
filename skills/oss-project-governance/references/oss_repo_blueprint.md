# Universal Open-Source Repository Blueprint & Dual-Remote Playbook

## 1. Zero-to-One Open-Source Repository Checklist

Before making the first public push of any project:

| Artifact | Purpose & Standard |
| :--- | :--- |
| `LICENSE` | Explicit OSI license (`MIT`, `Apache-2.0`, etc.) matching package manifest metadata |
| `README.md` | English default: 1-paragraph problem statement, quick-start snippet, verification badge/steps, architecture overview |
| `CONTRIBUTING.md` | Local setup, test commands, secret hygiene rules (`pragma: allowlist secret`), PR checklist |
| `SECURITY.md` | Vulnerability reporting contact, supported versions, response scope (never list internal hosts) |
| `CHANGELOG.md` | Keep a Changelog format (`## [X.Y.Z] - YYYY-MM-DD`) so release automation can extract release notes cleanly |
| `AGENTS.md` | Vendor-neutral coding-agent operating rules: architectural invariants, allowed test commands, actions requiring human approval |
| `.gitignore` | Ignore runtime state, `.env*`, credentials, logs, `scratch/`, OS caches (`__pycache__/`, `.DS_Store`) |

## 2. Sanitization Without Breaking Active Workflows

When open-sourcing an existing codebase:

1. **Desensitize rather than delete active credentials**:
   - Do not revoke or delete an operator's working API token/SSH credential inside their local secret store when cleaning documentation or code; replace published literals with placeholders (`<token>`, `192.0.2.x` RFC 5737 test IP, `fixture.invalid` RFC 2606 domain).
2. **Runtime & API secret scrubbing**:
   - Ensure configuration read endpoints and diagnostic responses strip secret keys recursively (`password`, `token`, `api_key`, `private_key`, `ssh_pass`).
   - Provide a read-only redacted config helper (`redacted_config.py`) so coding agents never need to read raw `.env` or runtime `config.json`.
3. **Never leak git remote URLs**:
   - Legacy remotes frequently embed PATs in `remote.<name>.url`.
   - Use `git remote` (names only) and `git branch -vv`, **never** `git remote -v` or `git config -l` in agent logs or automated transcripts.
4. **Synthetic test fixtures**:
   - Assemble fake secrets dynamically at test runtime or annotate intentional dummy URI credentials (`http://fixture:fixture@old.invalid:3128`) with `# pragma: allowlist secret`.

## 3. Dual-Remote Public / Private Sync Without History Clobbering

When a project starts internally on a `private` remote (pre-sanitization history) and launches a clean sanitized history on a `public` remote:

1. Push clean verified commits to `public main`:
   ```bash
   python check_secret_hygiene.py --root . --unpushed
   git push public main
   ```
2. Push to `private`:
   - If `git push private main` succeeds as fast-forward, done.
   - If `private/main` rejects with `(non-fast-forward)` because it holds early pre-sanitization commits:
     **NEVER** run `git push --force private main` without explicit maintainer authorization.
     Sync safely to a tracking branch instead:
     ```bash
     git push private main:public-main
     ```
3. Moving an **unpublished** tag before final release assets go live:
   - Avoid `git push --force`: delete cleanly and recreate instead:
     ```bash
     git tag -d vX.Y.Z
     git push public :refs/tags/vX.Y.Z
     git tag -a vX.Y.Z -m "Release vX.Y.Z"
     git push public vX.Y.Z
     ```

## 4. Privilege & Approval Boundaries

Coding agents must pause for explicit maintainer confirmation before:
- Pushing to a public remote, creating/merging a PR, deleting or moving remote tags, publishing a release, or modifying production/remote infrastructure hosts.
- Coding agents reading configuration via MCP or CLI must remain strictly **read-only** unless explicitly invoked to perform a verified local mutation.
