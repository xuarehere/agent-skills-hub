# Playbook 02: Open-Sourcing an Existing Repository

> **Track A · Universal (Zero Kiro / Framework Lock-In)**

Use this sequence when taking an internal or mature project and preparing it cleanly for a public GitHub launch.

## Orchestration Chain

1. **Read-Only Audit & Sanitization** (`oss-security-auditor` + `oss-project-governance`):
   - Run `check_secret_hygiene.py --root .` (with optional `.secret-denylist`) to find API keys, PATs, private LAN IPs, URL credentials, and hardcoded user home paths.
   - Replace exposed literals with RFC 5737 test IPs (`192.0.2.x`), RFC 2606 domains (`*.invalid`), or placeholders (`<token>`) **without** revoking active local credentials unnecessarily.
   - Ensure config responses scrub sensitive fields recursively (`password`, `token`, `api_key`, `private_key`, `ssh_pass`) and never expose `git remote -v`.
2. **Dual-Remote Isolation**:
   - Push sanitized OSS history cleanly to `public main`.
   - Sync to `private` via tracking branch (`git push private main:public-main` + tags) whenever `private/main` keeps legacy pre-sanitization history—never force-push blindly.
3. **English-Default Documentation & Packaging** (`bilingual-oss-release` + `release-material-packager`):
   - Switch default landing `README.md` / CLI / UI to English (retaining `zh-CN` toggle/pairs), add `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, programmatic SVGs, and verified `SHA256SUMS.txt` releases.
