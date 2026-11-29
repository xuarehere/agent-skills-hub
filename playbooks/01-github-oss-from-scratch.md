# Playbook 01: Greenfield GitHub Open-Source Project (0 -> Public Launch)

> **Track A · Universal (Zero Kiro / Framework Lock-In)**

Use this sequence when starting a brand-new open-source project from scratch (`0 -> v0.1.0 / v1.0.0`).

## Orchestration Chain

1. **Governance & Scaffolding** (`oss-project-governance` + `oss-security-auditor`):
   - Establish `LICENSE`, English-default `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, vendor-neutral `AGENTS.md`, and strict `.gitignore` before writing feature code.
   - Configure `check_secret_hygiene.py` on `--staged` / `--unpushed`.
2. **Core Engineering Loop** (`product-engineering-lifecycle`):
   - Write brief behavior specs -> failing tests -> clean implementation -> property/invariant checks -> verified commits.
   - If the project exposes a web UI, enforce light/dark CSS variables and pass `check_ui_contrast.py` (`>= 4.5` contrast, `0` horizontal overflow on `1280px` & `390px`).
   - If the tool mutates dotfiles, registries, containers, or `/etc/*`, apply the idempotent marker-separation & rollback pattern (`state_idempotency_pattern.md`).
3. **Bilingual Polish & Multi-OS Release** (`bilingual-oss-release` + `oss-release-gatekeeper`):
   - Add lossless `zh-CN` doc pairs (`README.zh-CN.md`, etc.) & optional runtime locale switcher while keeping English as default.
   - Configure multi-OS GitHub Actions CI, pass `check_release_versions.py`, tag `vX.Y.Z`, and verify published `SHA256SUMS.txt`.
4. **Whitepapers & Walkthrough Media (Optional)** (`release-material-packager` + `release-packager`):
   - Generate programmatic SVG architecture diagrams, case demos (`h264 yuv420p < 50 MB`), and illustrated module guides.
