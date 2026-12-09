"""Exercise the two design studies offline. Optionally render reading-size examples."""

import argparse
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


HERE = Path(__file__).resolve().parent
WIDTHS = (1000, 320, 390, 690, 691, 768, 1440)


def check(page, passage, capacity):
    free = capacity - 500 - passage
    assert page.locator(".passage").is_visible() == bool(passage)
    assert page.locator("#capacity").inner_text() == f"{capacity:,} tokens of space"
    assert page.locator(".from").inner_text() == f"Passage · {passage}"
    assert page.locator(".free").inner_text() == f"Free · {free:,}"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    widths = page.locator(".bar span").evaluate_all(
        "items => items.map(item => item.getBoundingClientRect().width)"
    )
    assert len(widths) == 3
    for width, tokens in zip(widths, (500, passage, free)):
        assert abs(width / sum(widths) - tokens / capacity) < .001


def proof(browser, scripts, out):
    page = browser.new_page(java_script_enabled=scripts, offline=True,
                            viewport={"width": WIDTHS[0], "height": 1100})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("requestfailed", lambda request: errors.append(request.url))
    page.goto((HERE / "preview.html").as_uri())
    page.evaluate("document.fonts.ready")
    assert page.evaluate("Array.from(document.images).every(i => i.complete && i.naturalWidth)")
    assert page.locator(".controls").is_visible() == scripts
    for width in WIDTHS:
        page.set_viewport_size({"width": width, "height": 1100})
        if not scripts:
            check(page, 200, 1000)
            continue
        for passage, capacity in [(200, 1000), (0, 1000), (0, 2000), (200, 2000)]:
            page.locator("#include").set_checked(bool(passage))
            page.locator("#double").set_checked(capacity == 2000)
            check(page, passage, capacity)
            if out and width == 1000:
                if (passage, capacity) == (200, 1000):
                    page.locator("#worker").screenshot(path=out / "study/preview.png")
                    page.locator("#work").screenshot(path=out / "shore/preview.png")
                elif (passage, capacity) == (0, 2000):
                    page.locator("#worker").screenshot(path=out / "study/larger.png")
    page.close()
    assert not errors, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Write three PNG proofs to this directory")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("STORYBOOK_CHROMIUM"))
        proof(browser, True, args.out)
        proof(browser, False, None)
        browser.close()
    print(f"Checked all four desk states and the static fallback at {len(WIDTHS)} widths.")
