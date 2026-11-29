# Product Engineering Lifecycle (`product-engineering-lifecycle`)

Vendor-neutral engineering workflow covering behavioral spec-first development, Playwright light/dark WCAG contrast verification, programmatic architecture diagrams, atomic zero-pollution state rollback, and Windows/POSIX cross-platform CI practices.

## Included Assets
- `SKILL.md` — End-to-end R&D & verification workflow
- `scripts/check_ui_contrast.py` — Reusable Playwright WCAG contrast (`>= 4.5`) and mobile overflow check across `light` and `dark` themes
- `references/state_idempotency_pattern.md` — Atomic lock/rollback + tool-marker vs user-config separation pattern
- `references/cross_platform_ci_playbook.md` — PowerShell 5.1 vs POSIX `sh`, UTF-8, SVG rendering, and CI testing rules

## Quick Test Example

```bash
python skills/product-engineering-lifecycle/scripts/check_ui_contrast.py \
  --url http://127.0.0.1:8080/ \
  --selectors ".hero-title" ".nav-link" \
  --widths 1280 390 \
  --min-ratio 4.5
```
