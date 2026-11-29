# OSS Project Governance (`oss-project-governance`)

Universal, framework-agnostic governance kit for launching new greenfield GitHub OSS repositories or open-sourcing existing internal codebases safely.

## Included Assets
- `SKILL.md` — End-to-end OSS hygiene, dual-remote sync, and secret boundary SOP
- `scripts/check_secret_hygiene.py` — Zero-dependency Python 3.8+ scanner (`--root`, `--staged`, `--unpushed`, `--denylist`) for API keys, PATs, private keys, LAN IPs, URL credentials, and local paths
- `references/oss_repo_blueprint.md` — Standard repo blueprint + `public`/`private` sync without history clobbering

## Usage

```bash
# Scan working repository before open-sourcing
python skills/oss-project-governance/scripts/check_secret_hygiene.py --root /path/to/repo

# Scan only staged diff before git commit
python skills/oss-project-governance/scripts/check_secret_hygiene.py --root /path/to/repo --staged

# Scan unpushed commits before git push
python skills/oss-project-governance/scripts/check_secret_hygiene.py --root /path/to/repo --unpushed
```
