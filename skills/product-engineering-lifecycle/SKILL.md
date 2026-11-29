---
name: product-engineering-lifecycle
description: >-
  Use this skill when building features from 0 to 1, fixing hard system/UI bugs,
  auditing web light/dark theme contrast, generating programmatic architecture
  diagrams, writing atomic state-mutating CLI/Docker/SSH tools, or executing
  cross-platform Windows/Linux/macOS verification before commit.
---

# Product Engineering Lifecycle & Quality Gates

Framework-neutral, domain-agnostic R&D engineering discipline for building reliable software across backend, CLI, web console, container, and cross-platform environments.

## Core Execution Workflow

### 1. Behavior Contract -> Red Test -> Implementation
1. Write a short behavioral spec listing normal flows, failure boundaries, and state invariants before editing production code.
2. Write or update tests **first** and verify they fail cleanly against the bug or missing feature. Keep historical assertions updated whenever intentional behavior evolves.
3. Implement clean, minimal, non-duplicative code with uniform variant handling and explicit timeouts/error paths.

### 2. Web UI Theme & Visual Contrast Gate
Hardcoded dark backgrounds paired with `@media (prefers-color-scheme: light)` text variables make banners/toolbars unreadable in light mode.
1. Define surface colors via CSS custom properties in `:root` AND override every surface/badge/input-focus variable inside `@media (prefers-color-scheme: light)`.
2. Run the bundled Playwright verifier across both `light` and `dark` color schemes and both desktop/mobile widths (`1280px`, `390px`):
   ```bash
   python ./scripts/check_ui_contrast.py --url "http://127.0.0.1:<port>" --selectors "h1" ".banner-title" --min-ratio 4.5 --screenshot-prefix "./tmp/ui"
   ```
3. Visually inspect rendered screenshots and programmatic architecture SVGs (zero overlap, clean margins, clear typography).

### 3. Zero-Pollution State Mutation (CLI / Dotfiles / Docker / Services)
When building any feature that modifies user dotfiles, `/etc/*`, registries, or containers:
- Apply [references/state_idempotency_pattern.md](./references/state_idempotency_pattern.md): atomic lock + pre-write backup (`original`/`absent`) + rollback journal + **format-valid tool markers stripped before baseline snapshotting** so disabling never resurrects legacy tool lines, and fresh-context verification confirms real state after mutation.

### 4. Cross-Platform Verification & CI Hygiene
Follow [references/cross_platform_ci_playbook.md](./references/cross_platform_ci_playbook.md):
- Always run full suites with isolated temp configs and free ports (`port 0`).
- Exercise POSIX shell components on Linux/macOS/Docker/Git Bash (`sh`) as well as Windows PowerShell (`-X utf8`, explicit `$LASTEXITCODE` checks).
- Pin every property-based bug discovery with a deterministic regression test.

## Definition of Done
- [ ] Regression tests failed pre-fix and pass post-fix (plus full suite passes with 0 failures).
- [ ] UI features pass light/dark WCAG contrast (`>= 4.5`) and desktop/mobile zero-overflow checks.
- [ ] State-changing tools restore byte/mode/absence parity on disable and leave sibling/host environments untouched.
