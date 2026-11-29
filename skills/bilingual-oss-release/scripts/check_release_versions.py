#!/usr/bin/env python3
"""Universal release-version consistency and i18n key-parity checker.

Automatically detects common manifests inside --root:
  - pyproject.toml (`version = "X.Y.Z"`)
  - package.json (`"version": "X.Y.Z"`)
  - Cargo.toml (`version = "X.Y.Z"`)
  - VERSION (`X.Y.Z`)
  - CHANGELOG.md (newest `## [X.Y.Z]` or `## X.Y.Z`)
  - README*.md release download/tag links (`releases/(tag|download)/vX.Y.Z`)
Plus optional `--config release-targets.json` for project-specific files, and
optional `--i18n-pair <en.json> <zh.json>` to verify key + placeholder parity.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SEMVER_RELEASE_LINK = re.compile(r"releases/(?:download|tag)/v([0-9]+\.[0-9]+\.[0-9]+(?:[-+][0-9A-Za-z.-]+)?)")
CHANGELOG_HEADING = re.compile(r"^##\s+\[?([0-9]+\.[0-9]+\.[0-9]+(?:[-+][0-9A-Za-z.-]+)?)\]?", re.MULTILINE)
TOML_VERSION = re.compile(r'^version\s*=\s*"([^"]+)"', re.MULTILINE)
PLACEHOLDER_RE = re.compile(r"\{([A-Za-z0-9_]+)\}")


def detect_versions(root: Path, custom_config: Path | None = None) -> dict[str, str | list[str]]:
    found: dict[str, str | list[str]] = {}
    if (root / "pyproject.toml").is_file():
        m = TOML_VERSION.search((root / "pyproject.toml").read_text(encoding="utf-8", errors="ignore"))
        if m:
            found["pyproject.toml"] = m.group(1)
    if (root / "Cargo.toml").is_file():
        m = TOML_VERSION.search((root / "Cargo.toml").read_text(encoding="utf-8", errors="ignore"))
        if m:
            found["Cargo.toml"] = m.group(1)
    if (root / "package.json").is_file():
        try:
            data = json.loads((root / "package.json").read_text(encoding="utf-8"))
            if "version" in data:
                found["package.json"] = str(data["version"])
        except Exception:
            pass
    if (root / "VERSION").is_file():
        val = (root / "VERSION").read_text(encoding="utf-8").strip()
        if val:
            found["VERSION"] = val.lstrip("v")
    if (root / "CHANGELOG.md").is_file():
        m = CHANGELOG_HEADING.search((root / "CHANGELOG.md").read_text(encoding="utf-8", errors="ignore"))
        if m:
            found["CHANGELOG.md"] = m.group(1)
    for readme in sorted(root.glob("README*.md")):
        links = sorted(set(SEMVER_RELEASE_LINK.findall(readme.read_text(encoding="utf-8", errors="ignore"))))
        if links:
            found[readme.name] = links if len(links) > 1 else links[0]
    if custom_config and custom_config.is_file():
        targets = json.loads(custom_config.read_text(encoding="utf-8"))
        for entry in targets.get("targets", []):
            p = root / entry["file"]
            if p.is_file():
                matches = re.findall(entry["pattern"], p.read_text(encoding="utf-8", errors="ignore"), re.MULTILINE)
                if matches:
                    vals = sorted(set(matches))
                    found[entry["file"]] = vals if len(vals) > 1 else vals[0]
    return found


def check_i18n_pair(path_a: Path, path_b: Path) -> list[str]:
    a = json.loads(path_a.read_text(encoding="utf-8"))
    b = json.loads(path_b.read_text(encoding="utf-8"))
    errors: list[str] = []
    for k in sorted(set(a) - set(b)):
        errors.append(f"i18n key missing in {path_b.name}: {k}")
    for k in sorted(set(b) - set(a)):
        errors.append(f"i18n key missing in {path_a.name}: {k}")
    for k in sorted(set(a) & set(b)):
        pa = sorted(PLACEHOLDER_RE.findall(str(a[k])))
        pb = sorted(PLACEHOLDER_RE.findall(str(b[k])))
        if pa != pb:
            errors.append(f"i18n placeholder mismatch for {k!r}: {pa} vs {pb}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check version consistency and optional i18n JSON parity.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--config", default="", help="Optional JSON file listing extra regex targets")
    parser.add_argument("--expected", default="", help="Optional expected version string (e.g. 1.5.1)")
    parser.add_argument("--i18n-pair", nargs=2, metavar=("A_JSON", "B_JSON"), help="Check identical keys and {placeholders}")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    cfg = Path(args.config) if args.config else None
    found = detect_versions(root, cfg)
    if not found:
        print("check_release_versions: no versioned manifests detected.", file=sys.stderr)
        return 1

    flat: set[str] = set()
    for name, value in found.items():
        if isinstance(value, list):
            flat.update(value)
            print(f"{name:<24} {', '.join(value)}")
        else:
            flat.add(value)
            print(f"{name:<24} {value}")

    errors = []
    if args.expected:
        expected = args.expected.lstrip("v")
        for name, value in found.items():
            vals = value if isinstance(value, list) else [value]
            if any(v != expected for v in vals):
                errors.append(f"{name}: found {value!r}, expected {expected!r}")
    elif len(flat) != 1:
        errors.append(f"version mismatch across files: {sorted(flat)}")

    if args.i18n_pair:
        errors.extend(check_i18n_pair(Path(args.i18n_pair[0]), Path(args.i18n_pair[1])))

    if errors:
        for err in errors:
            print("ERROR:", err, file=sys.stderr)
        return 1
    print("check_release_versions: all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
