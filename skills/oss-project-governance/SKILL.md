---
name: oss-project-governance
description: >-
  Use this skill when creating a new open-source GitHub repository from scratch,
  preparing an existing codebase for public release, hardening secret/PII scanning,
  defining vendor-neutral agent guardrails (AGENTS.md), or safely syncing diverged
  public and private Git remotes without leaking tokens or force-pushing history.
---

# OSS Project Governance & Secret Hygiene

Universal, language-agnostic open-source governance and security workflow suitable for Python, Node.js, Go, Rust, CLI, and full-stack repositories. Completely independent of any single vendor IDE or hackathon framework.

## When to Use

- Starting a brand-new open-source project (`0 -> public repo`).
- Sanitizing an internal/existing codebase before publishing to GitHub.
- Auditing staged diffs, unpushed commits, API responses, or remote configurations for credentials, private IPs, or local filesystem paths.
- Syncing commits and tags across `public` (sanitized OSS) and `private` (internal) remotes safely.

## Mandatory Procedure

### 1. Scaffold or Audit Open-Source Infrastructure
Read [references/oss_repo_blueprint.md](./references/oss_repo_blueprint.md) and ensure the repository includes cleanly desensitized:
- `LICENSE`, English-first `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `AGENTS.md`, and strict `.gitignore` (ignoring `.env*`, runtime `config.json`, `scratch/`, build caches).

### 2. Enforce Secret & PII Boundaries
1. **Remote & Config Hygiene**:
   - Inspect remotes with `git remote` (names only). **Never** execute `git remote -v` or `git config -l` (embedded tokens could spill into transcripts).
   - Provide a redacted reader for local runtime config instead of reading raw secrets.
   - Desensitize published configs cleanly without revoking an operator's working local credentials unless requested.
2. **Automated Pre-Commit / Pre-Push Scan**:
   Run the bundled scanner relative to this skill directory:
   ```bash
   python ./scripts/check_secret_hygiene.py --root "<workspace>" --staged
   python ./scripts/check_secret_hygiene.py --root "<workspace>" --unpushed
   ```
   - Mark deliberate synthetic URL/auth fixtures in tests with `pragma: allowlist secret` on the same line, or use RFC 5737 test IPs (`192.0.2.x`) and RFC 2606 domains (`*.invalid`).

### 3. Safe Dual-Remote Sync & Maintainer Gates
1. **Maintainer Approval Required Before Side Effects**:
   Ask before pushing to a remote, opening/merging PRs, creating/removing tags, publishing releases, or deleting project files.
2. **Diverged `public` vs `private` Histories**:
   - Never run blind `git push --force` over `private/main` when `private` retains pre-sanitization commits. Push to `private main:public-main` (and sync tags) to preserve both histories cleanly.
   - To re-point an unpublished tag cleanly without `--force`, delete the remote ref (`:refs/tags/vX.Y.Z`) and push the recreated annotated tag.

## Verification Checklist
- [ ] `python ./scripts/check_secret_hygiene.py --root "<workspace>"` exits `0` (`0 findings`).
- [ ] Every documented example uses `192.0.2.x`, `*.invalid`, or `<placeholder>` instead of real LAN IPs, usernames, or local user paths.
- [ ] Any runtime API returning configuration scrubs secret keys at every nesting depth.
- [ ] Remote names verified with `git remote`; no remote URL printed anywhere in logs.
