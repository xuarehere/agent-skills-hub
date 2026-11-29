# Cross-Platform R&D, SVG Visual Quality & CI Matrix Playbook

## 1. Windows PowerShell vs POSIX `sh`/`bash` Discipline

When developing Python/Node/Go apps on Windows that target Linux/macOS/Docker in production:

1. **PowerShell 5.1 Statement Chaining**:
   - Never rely on `&&` between native commands in PowerShell 5.1. Chain explicitly:
     `cmd1; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; cmd2`
2. **Multi-Line Scripts on Windows CLI**:
   - Passing complex single-quoted Python/bash strings directly to `python -c '...'` from PowerShell frequently strips inner quotes across `CreateProcess`. Write a temporary helper file in a scratch dir and invoke `python -X utf8 scratch/check.py` instead.
3. **UTF-8 Everywhere**:
   - Pass `-X utf8` / `PYTHONUTF8=1` on Windows when reading/writing UTF-8 templates, diffs, or Unicode status symbols to avoid `cp936`/`cp1252` `UnicodeEncodeError`.
4. **Never Leave OS-Skipped Tests Unchecked**:
   - Tests guarded with `@unittest.skipUnless(os.name != 'nt', ...)` are skipped on Windows dev machines! Validate POSIX shell scripts via Git Bash (`sh.exe`), Docker, or Linux CI **before** declaring a release complete, and align test assertions immediately whenever intentional legacy behavior changes.

## 2. Programmatic Diagrams & Visual Verification

For system architecture, dataflow, or pipeline illustrations in technical docs:
1. Prefer **programmatic SVG generators** (e.g., Python layout script generating explicit `x, y, width, height`, edge padding, and arrow anchor math + parameterized EN/`zh-CN` labels) over hand-tuned raw coordinates or cramped ASCII boxes.
2. Render the generated SVGs in Chromium (`<img>` or SVG viewer), capture PNGs, and visually inspect the rendered images to confirm zero overlapping labels, zero clipped boxes, and clean contrast.

## 3. Automated Testing & Invariant Verification

1. **Test Order**: Write failing reproduction tests first (unit + boundary/property-based tests), confirm they fail for the right reason, implement the minimal clean fix, then verify the whole suite.
2. **Test Isolation**:
   - Always use temporary config files (`tempfile`), ephemeral loopback ports (`port 0`), RFC 5737 test IPs (`192.0.2.x`), and synthetic RFC 2606 hosts (`*.invalid`) — never real user configs or live production hosts.
3. **Property-Based Regression Pinning**:
   - When a randomized/property test discovers an edge case, pin that exact minimal failing input with `@example(...)` so it stays permanently guarded in CI.
