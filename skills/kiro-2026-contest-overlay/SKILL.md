---
name: kiro-2026-contest-overlay
description: >-
  Optional low-frequency hackathon overlay skill. Use ONLY when taking an already
  working software project and preparing it for Kiro 2026 (or Devpost) submission:
  non-intrusive .kiro/ harness injection, judge documentation, eligibility/category
  alignment, YouTube/Vimeo demo prep, and Human-in-the-Loop Devpost submission.
---

# Kiro 2026 Contest Overlay (Low-Frequency Hackathon Kit)

Mount this **optional overlay** only when packaging a completed or nearly complete product for **Kiro 2026** or similar **Devpost** hackathons. Everyday R&D and general OSS launches should use Track A (`oss-project-governance`, `product-engineering-lifecycle`, `bilingual-oss-release`) instead.

## When to Use

- Preparing an existing product repository for Kiro 2026 / Kiroween / Devpost submission.
- Adding `.kiro/` specs, steering, hooks, custom read-only agents, or a judge guide (`docs/kiro_en.md`) without altering core application semantics.
- Auditing contest eligibility, category fit, YouTube demo upload, and Devpost gallery/form completeness.

## 3-Phase Execution Procedure

### Phase 1: Non-Intrusive Kiro Harness Overlay
Read [references/kiro_harness_overlay.md](./references/kiro_harness_overlay.md):
1. Map existing features and property/unit tests into `.kiro/specs/<feature>/{requirements,design,tasks}.md` using EARS syntax and numbered correctness property traceability.
2. Add lightweight `.kiro/steering/`, `.kiro/hooks/`, `.kiro/agents/`, and optional `kiro-power/` + read-only MCP bridge, keeping `.kiro/permissions.yaml` out of Git.
3. Author bilingual judge navigation (`docs/kiro_en.md` / `docs/kiro.md`) explaining how reviewers can audit specs -> tests -> runtime boundaries.

### Phase 2: Contest Readiness & Zero-Login Judge Path
Read [references/hackathon_portal_submission.md](./references/hackathon_portal_submission.md):
1. Ensure English-first presentation across README, Devpost copy, video, and default UI (`zh-CN` toggle optional).
2. Confirm a frictionless zero-login evaluation path (portable build / CLI demo / loopback test mode).
3. Prepare high-contrast `16:9` gallery visuals, architecture SVGs, and recorded walkthrough video (`Unlisted` or `Public`).

### Phase 3: Portal Filling & Human-in-the-Loop Gates
1. Delegate YouTube Studio & Devpost form/gallery population to a browser subagent using staged uploads.
2. **Pause cleanly** for operator action at login, 2FA, any CAPTCHA/anti-bot prompt, and final submission click.
3. Verify every required Devpost field (`Title`, `Tagline`, `Repo`, `Video`, `Category`, `Thumbnail`, `Gallery`) before concluding.
