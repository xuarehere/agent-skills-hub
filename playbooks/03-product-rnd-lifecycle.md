# Playbook 03: General Product R&D & Release Lifecycle

> **Track A · Universal (Zero Kiro / Framework Lock-In)**

Everyday engineering workflow for feature delivery, bug fixing, UI accessibility, cross-platform compatibility, and release verification across any language or tech stack.

## Orchestration Chain

1. **Plan & Contract** (`product-engineering-lifecycle`):
   - Capture clear feature specs, failure boundaries, and state invariants before editing runtime files.
2. **TDD + Property Invariants**:
   - Reproduce bugs with a failing unit/integration/browser test first; keep historical assertions aligned when behavior evolves cleanly; verify full test suites with temp configs and ephemeral ports (`port 0`).
3. **Cross-Platform, UI & State Gates**:
   - Run `check_ui_contrast.py` across `light` + `dark` schemes and desktop + mobile viewports (`>= 4.5` WCAG AA contrast, `0` horizontal overflow).
   - Visually inspect generated architecture SVGs and UI PNGs directly in Chromium.
   - Exercise POSIX shell scripts in Linux/macOS/Docker/Git Bash (`sh`), and handle Windows PowerShell 5.1 quoting/chaining (`$LASTEXITCODE`, `-X utf8`, script files) cleanly.
4. **Release Verification Gate** (`oss-release-gatekeeper` + `bilingual-oss-release`):
   - Check version parity (`check_release_versions.py`), i18n JSON parity, `--staged` / `--unpushed` secret scan, CI matrix green across OS/container jobs, and `SHA256SUMS.txt` on the published release.
