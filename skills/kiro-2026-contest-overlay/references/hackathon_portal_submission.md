# Hackathon Portal, Demo Video & Devpost Submission SOP

## 1. Pre-Submission Eligibility & Judge Experience Audit

1. **Eligibility & Category Alignment**:
   - Confirm whether the competition requires first-time projects, open-source licenses (`MIT` / `Apache-2.0`), or specific categories (e.g., Resurrection / Kostume / Frankenstein / Skeleton Crew), and write the submission story directly around that category rubric.
2. **English-First International Showcase**:
   - Even if the codebase supports multiple languages, default the Devpost description, headings, demo video narration/captions, screenshots, and quick-try README to clear English.
3. **Zero-Friction Judge Verification ("No Login Wall")**:
   - Never force judges to supply proprietary SaaS keys, remote servers, or live SSH credentials just to test the tool.
   - Provide an instant local demo path (portable archive, CLI `--demo`, built-in loopback fixture, or test sandbox) documented at the top of the Devpost test instructions and root `README.md`.

## 2. Media & Visual Packaging

- **Architecture Diagram**: Include clean zero-overlap programmatic SVG/PNG diagrams illustrating data/control flow clearly.
- **Gallery Screenshots (`16:9` / crisp legible contrast)**: Show key workflows in both English UI and bilingual contrast-verified states without sensitive data.
- **Demo Video (YouTube / Vimeo, 2–4 min)**:
  - Cover: problem statement -> live working demo -> architecture / Kiro workflow highlight -> test verification.
  - Set visibility cleanly (`Unlisted` or `Public` per contest rules), verify caption clarity, and embed the share link directly in the Devpost `Video demo link` field.

## 3. Browser Automation & Human-in-the-Loop (HIL) Boundaries

When delegating upload/form filling on authenticated portals (YouTube Studio, Devpost):
1. **Stage upload files cleanly** into the browser subagent's upload sandbox; capture confirmation screenshots after each upload/save step.
2. **Stop cleanly for human action** on:
   - Account sign-in / 2FA / SSO verification
   - Any CAPTCHA, "verify you are human", Cloudflare Turnstile, or anti-bot gate (NEVER click/solve/bypass)
   - Final irreversible `Submit to hackathon` confirmation
3. Verify draft completeness (`Title`, `Tagline`, `Description`, `Category`, `License`, `GitHub Repo URL`, `Video Link`, `Thumbnail`, `Gallery Screenshots`, `Testing Instructions`) before asking the user for final submit sign-off.
