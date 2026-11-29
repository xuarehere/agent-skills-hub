# Bilingual OSS Release (`bilingual-oss-release`)

Universal internationalization and cross-platform GitHub release toolkit: English-first defaults + lossless `zh-CN` switching, synchronized doc pairs, auto-detected version consistency, and `SHA256SUMS.txt` release verification.

## Included Assets
- `SKILL.md` — End-to-end i18n + GitHub Release SOP
- `scripts/check_release_versions.py` — Zero-dependency auto-detecting version parity (`pyproject.toml`, `package.json`, `Cargo.toml`, `VERSION`, `CHANGELOG.md`, `README*.md`) + i18n JSON key/placeholder verifier
- `references/bilingual_release_sop.md` — Paired docs, CI matrix, rate-limit-resilient inspection, and checksum verification checklist

## Quick Test Example

```bash
python skills/bilingual-oss-release/scripts/check_release_versions.py --root /path/to/repo
```
