# Bilingual Delivery & Multi-Platform GitHub Release Playbook

## 1. English-First International Default + Lossless Bilingual Support

1. **Default Public Surface in English**:
   - Root `README.md`, web UI initial HTML/i18n default, API fallback messages, CLI help/demo output, and example config descriptions default to concise, natural English for immediate international comprehension.
2. **First-Class Runtime Language Switching**:
   - Provide an explicit top-bar language toggle (e.g., `EN` / `中文`) and CLI flag (e.g., `--lang zh-CN`) backed by one single-source message catalogue (`en` + `zh-CN`).
   - Run automated i18n parity checks on every release: zero missing keys in either locale and identical `{placeholder}` parameter sets across locales.
3. **Paired Documentation Invariant**:
   - Pair every translated file (`README.md` <-> `README.zh-CN.md`, `QUICKSTART_EN.md` <-> `QUICKSTART.md`, `docs/operations_en.md` <-> `docs/operations.md`).
   - Whenever code, flags, download links, or versions change in one file, apply the same factual change to its peer in the same commit.

## 2. Release & Multi-Platform CI Execution Gate

1. **Pre-Release Verification**:
   - Verify version parity (`pyproject.toml` / `package.json` / `Cargo.toml` / `VERSION`, `CHANGELOG.md`, `README*.md` release links).
   - Run full unit, property-based, and browser regression checks using isolated temporary configs cleanly.
   - Verify packaged wheels / portable bundles on clean host environments outside the source tree.
2. **Annotated Tag & Ancestor Invariant**:
   - Push verified `main` commits first and verify the tagged commit is an ancestor of `origin/main` (`git merge-base --is-ancestor HEAD origin/main`).
   - Never push tags to publish until tests pass locally; ensure `CHANGELOG.md` contains a non-empty `## [X.Y.Z]` section so CI release-note extraction succeeds cleanly.
3. **CI Matrix & Download Checksum Verification**:
   - Monitor the CI workflow until native OS builds (Windows, Linux x64/ARM64, macOS Intel/Apple Silicon), language runtime matrix checks, and container integration jobs are all green.
   - If the GitHub REST API is rate-limited (`HTTP 403`), inspect `releases/expanded_assets/<tag>` or render CI job pages with headless Playwright instead of guessing job status.
   - After CI publishes the release, download `SHA256SUMS.txt` and verify every expected platform asset name & checksum exists on the live public release page.
