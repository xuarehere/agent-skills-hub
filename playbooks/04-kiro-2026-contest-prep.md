# Playbook 04: Kiro 2026 / Hackathon Contest Submission Overlay

> **Track B · Optional Low-Frequency Overlay** (Use *only* when entering Kiro 2026 or Devpost hackathons on top of a working product)

## Prerequisites
- Core software product is already functional, tested, and clean per Track A (`oss-project-governance`, `bilingual-oss-release`).

## Orchestration Chain

1. **Verify Track A OSS & Bilingual Baseline First**:
   - English-default `README.md`, `LICENSE`, `0` secret-scan findings, working zero-login quick-try path (`--demo` or portable build), and high-contrast visuals.
2. **Mount Non-Intrusive Kiro Harness** (`kiro-2026-contest-overlay` + `kiro-contest-producer`):
   - Add `.kiro/specs/<feature>/{requirements,design,tasks}.md`, `.kiro/steering/*.md`, `.kiro/hooks/*.json`, read-only custom agent under `.kiro/agents/`, optional `kiro-power/`, and judge navigation docs (`docs/kiro_en.md` / `docs/kiro.md`).
   - Keep `.kiro/permissions.yaml` out of Git and verify existing tests still pass untouched.
3. **Produce Competition Media & Submit With Human Gates** (`release-material-packager` + `kiro-2026-contest-overlay`):
   - Record clear H.264 walkthrough video + generate programmatic architecture SVGs & `16:9` gallery screenshots.
   - Upload to YouTube/Vimeo and Devpost via browser automation, pausing strictly for operator input at account login, 2FA, any CAPTCHA/anti-bot check, and final submission click.
