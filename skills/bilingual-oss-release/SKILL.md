---
name: bilingual-oss-release
description: >-
  Use this skill when internationalizing a project with English defaults and a
  Simplified Chinese toggle, keeping paired EN/zh-CN docs synchronized, checking
  version consistency across manifests/READMEs/CHANGELOG, or shipping and
  verifying a multi-platform GitHub Release with SHA256 checksums.
---

# Bilingual OSS Release & Delivery

Vendor-neutral workflow for shipping international English-default software with lossless Simplified Chinese localization, synchronized documentation pairs, and verified multi-platform GitHub Releases.

## When to Use

- Converting a Chinese-first project to an English-default international project while keeping `zh-CN` switching intact.
- Bumping versions (`vX.Y.Z`), regenerating i18n message bundles, and checking zero version/placeholder drift.
- Publishing a GitHub Release across Windows/Linux/macOS/Docker CI and verifying live assets + `SHA256SUMS.txt`.

## Execution Workflow

1. **Enforce English-Default + Bilingual Parity**:
   - Ensure initial HTML, API fallbacks, CLI demos, example configs, and root `README.md` default to clear English while preserving `zh-CN` toggle/flags.
   - Pair every translated doc cleanly (`README.md` <-> `README.zh-CN.md`, etc.) using identical commands, links, and version tags.
2. **Run Version & i18n Consistency Check**:
   ```bash
   python ./scripts/check_release_versions.py --root "<workspace>"
   # With i18n JSON catalogs:
   python ./scripts/check_release_versions.py --root "<workspace>" --i18n-pair path/en.json path/zh-CN.json
   ```
3. **Pre-Publish Tests & Secret Scan**:
   - Confirm full test suites (and browser/packaging checks) pass after the version bump.
   - Confirm `CHANGELOG.md` contains non-empty notes under `## [X.Y.Z]`.
   - Ask for maintainer confirmation before pushing `main` or creating/pushing release tags.
4. **Push, Tag & Verify Live CI / Release**:
   - Follow [references/bilingual_release_sop.md](./references/bilingual_release_sop.md): push `main` before tagging `vX.Y.Z`, monitor all OS/container CI jobs to green, and verify `SHA256SUMS.txt` plus every archive on the published GitHub Release.
