#!/usr/bin/env python3
"""Universal Playwright light/dark WCAG contrast and viewport overflow checker.

Works on any running web page or console without hardcoding project selectors.
Requires Playwright (`pip install playwright && playwright install chromium`).
"""
from __future__ import annotations

import argparse
import sys
from playwright.sync_api import sync_playwright

JS_AUDIT = """(args) => {
    function parseRgb(str) {
        const m = str && str.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)/);
        return m ? [Number(m[1]), Number(m[2]), Number(m[3])] : null;
    }
    function effectiveBg(el) {
        let cur = el;
        while (cur) {
            const st = getComputedStyle(cur);
            const img = st.backgroundImage || "";
            const grad = img.match(/rgba?\\(\\d+,\\s*\\d+,\\s*\\d+[^)]*\\)|#[0-9a-fA-F]{3,8}/g);
            if (grad && grad.length) {
                const probe = document.createElement("span");
                probe.style.color = grad[0];
                document.body.appendChild(probe);
                const resolved = parseRgb(getComputedStyle(probe).color);
                probe.remove();
                if (resolved) return resolved;
            }
            const bg = st.backgroundColor;
            if (bg && bg !== "rgba(0, 0, 0, 0)" && bg !== "transparent") {
                const parsed = parseRgb(bg);
                if (parsed) return parsed;
            }
            cur = cur.parentElement;
        }
        return [255, 255, 255];
    }
    function relLuminance([r, g, b]) {
        return [r, g, b].map(v => {
            v /= 255;
            return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
        }).reduce((acc, c, i) => acc + c * [0.2126, 0.7152, 0.0722][i], 0);
    }
    const items = [];
    for (const sel of args.selectors) {
        const nodes = document.querySelectorAll(sel);
        if (!nodes.length) {
            items.push({ selector: sel, missing: true });
            continue;
        }
        const el = nodes[0];
        const fg = parseRgb(getComputedStyle(el).color);
        const bg = effectiveBg(el);
        const l1 = relLuminance(fg), l2 = relLuminance(bg);
        const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
        items.push({ selector: sel, fg, bg, ratio: Number(ratio.toFixed(2)), missing: false });
    }
    return {
        scrollWidth: document.documentElement.scrollWidth,
        innerWidth: window.innerWidth,
        results: items,
    };
}"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify WCAG contrast and responsive layout across light and dark modes.")
    parser.add_argument("--url", required=True, help="Target HTTP(S) URL to audit")
    parser.add_argument("--selectors", nargs="+", default=["body", "h1"], help="CSS selectors whose text contrast to measure")
    parser.add_argument("--open-clicks", nargs="*", default=[], help="Optional CSS selectors to click before measuring (e.g. accordion/modal triggers)")
    parser.add_argument("--min-ratio", type=float, default=4.5, help="Minimum WCAG AA contrast ratio (default: 4.5)")
    parser.add_argument("--widths", nargs="+", type=int, default=[1280, 390], help="Viewport widths to verify zero horizontal overflow")
    parser.add_argument("--screenshot-prefix", default="", help="Optional path prefix to write <prefix>_<theme>_<width>.png")
    args = parser.parse_args()

    failures: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            for theme in ("light", "dark"):
                for width in args.widths:
                    page = browser.new_page(color_scheme=theme, viewport={"width": width, "height": 900})
                    try:
                        page.goto(args.url, wait_until="networkidle")
                        for click_sel in args.open_clicks:
                            loc = page.locator(click_sel).first
                            if loc.count():
                                loc.click()
                        report = page.evaluate(JS_AUDIT, {"selectors": args.selectors})
                        if report["scrollWidth"] > report["innerWidth"]:
                            failures.append(
                                f"[{theme} {width}px] horizontal overflow: scrollWidth={report['scrollWidth']} > {report['innerWidth']}"
                            )
                        for entry in report["results"]:
                            if entry.get("missing"):
                                failures.append(f"[{theme} {width}px] selector not found: {entry['selector']}")
                            elif entry["ratio"] < args.min_ratio:
                                failures.append(
                                    f"[{theme} {width}px] low contrast on {entry['selector']}: "
                                    f"ratio={entry['ratio']} < {args.min_ratio} (fg={entry['fg']}, bg={entry['bg']})"
                                )
                        if args.screenshot_prefix:
                            page.screenshot(path=f"{args.screenshot_prefix}_{theme}_{width}.png")
                    finally:
                        page.close()
        finally:
            browser.close()

    if failures:
        for f in failures:
            print("FAIL:", f, file=sys.stderr)
        return 1
    print(f"check_ui_contrast: passed ({len(args.selectors)} selectors x light/dark x widths {args.widths})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
