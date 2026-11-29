#!/usr/bin/env python3
"""Universal secret, PII, and remote-credential scanner for git repositories.

Supports scanning:
  --staged    Only staged additions in `git diff --cached`
  --unpushed  Commits not yet pushed to upstream/remotes
  --root DIR  All tracked/text files under DIR (default: current directory)
  --denylist  Optional path to newline-separated private literals (default: .secret-denylist)

Lines containing `pragma: allowlist secret` are skipped for synthetic test fixtures.
Runtime uses the Python 3.8+ standard library only.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "dist", "build"}
TEXT_EXTS = {
    ".md", ".py", ".json", ".yaml", ".yml", ".toml", ".txt", ".sh", ".ps1",
    ".cmd", ".bat", ".js", ".ts", ".tsx", ".jsx", ".css", ".html", ".go",
    ".rs", ".env", ".ini", ".cfg", ".conf", "",
}
ALLOW_MARKER = re.compile(r"pragma:\s*allowlist\s+secret", re.IGNORECASE)
KEY_HEADER = re.compile("-----BEGIN (?:RSA |OPENSSH |EC |DSA )?" + "PRIVATE KEY-----")

RULES = (
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9_]{20,255}\b")),
    ("github-pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,255}\b")),
    ("api-key", re.compile(r"\b(?:sk-[A-Za-z0-9]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|(?:AKIA|ASIA)[0-9A-Z]{16})\b")),
    ("private-key", KEY_HEADER),
    ("url-credentials", re.compile(r"[A-Za-z][A-Za-z0-9+.-]*://[^\s/:@'\"<>]+:[^\s/@'\"<>]+@[^\s/'\"<>]+")),
    ("private-lan-ipv4", re.compile(r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b")),
    ("local-win-path", re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+(?!<)[A-Za-z0-9._-]+[\\/]", re.IGNORECASE)),
    ("local-posix-path", re.compile(r"(?:/Users/|/home/)(?!<)[A-Za-z0-9._-]+/")),
    ("json-password", re.compile(r'"(?:ssh_pass|password|secret|token|api_key)"\s*:\s*"(?!<)[^"\\]{3,}"')),
)


def mask_preview(value: str) -> str:
    if len(value) <= 10:
        return value[:2] + "***"
    return f"{value[:4]}...{value[-4:]} ({len(value)} chars)"


def load_denylist(path: Path | None) -> tuple[str, ...]:
    if not path or not path.is_file():
        return ()
    entries = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        item = line.strip()
        if item and not item.startswith("#"):
            entries.append(item.lower())
    return tuple(entries)


def scan_lines(source: str, text: str, denylist: tuple[str, ...]) -> list[str]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if ALLOW_MARKER.search(line):
            continue
        for rule_name, pattern in RULES:
            m = pattern.search(line)
            if m:
                findings.append(f"[{rule_name}] {source}:{lineno} -> {mask_preview(m.group(0))}")
        lowered = line.lower()
        for blocked in denylist:
            if blocked in lowered:
                findings.append(f"[denylist] {source}:{lineno} -> matched private literal")
    return findings


def scan_diff(git_args: list[str], root: Path, denylist: tuple[str, ...]) -> list[str]:
    diff = subprocess.check_output(["git", "-C", str(root), "diff", "--unified=0", *git_args],
                                   text=True, encoding="utf-8", errors="ignore")
    findings = []
    current_file = "<diff>"
    lineno = 0
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
        elif line.startswith("@@ "):
            m = re.search(r"\+(\d+)", line)
            lineno = int(m.group(1)) if m else 0
        elif line.startswith("+") and not line.startswith("+++"):
            content = line[1:]
            if not ALLOW_MARKER.search(content):
                for rule_name, pattern in RULES:
                    match = pattern.search(content)
                    if match:
                        findings.append(f"[{rule_name}] {current_file}:{lineno} -> {mask_preview(match.group(0))}")
                lowered = content.lower()
                if any(b in lowered for b in denylist):
                    findings.append(f"[denylist] {current_file}:{lineno} -> matched private literal")
            lineno += 1
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan repository or git diffs for secrets and PII.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--staged", action="store_true", help="Scan staged diff lines only")
    parser.add_argument("--unpushed", action="store_true", help="Scan unpushed commits vs upstream/main")
    parser.add_argument("--denylist", default=".secret-denylist", help="Optional private literals file")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    deny_path = Path(args.denylist)
    if not deny_path.is_absolute():
        deny_path = root / deny_path
    denylist = load_denylist(deny_path)

    findings: list[str] = []
    if args.staged:
        findings.extend(scan_diff(["--cached"], root, denylist))
    elif args.unpushed:
        ref = "HEAD"
        remotes = subprocess.check_output(["git", "-C", str(root), "remote"], text=True).splitlines()
        for candidate in ("@{u}", *(f"{r}/main" for r in remotes), *(f"{r}/master" for r in remotes)):
            probe = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", candidate],
                                   capture_output=True, text=True)
            if probe.returncode == 0:
                findings.extend(scan_diff([f"{candidate}..{ref}"], root, denylist))
                break
        else:
            findings.extend(scan_diff(["--cached"], root, denylist))
    else:
        for p in sorted(root.rglob("*")):
            if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
                continue
            if p.resolve() == Path(__file__).resolve() or p.suffix.lower() not in TEXT_EXTS:
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            findings.extend(scan_lines(str(p.relative_to(root)), text, denylist))

    if findings:
        print(f"check_secret_hygiene: {len(findings)} finding(s):", file=sys.stderr)
        for item in findings:
            print(f"  {item}", file=sys.stderr)
        return 1
    print("check_secret_hygiene: clean (0 findings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
