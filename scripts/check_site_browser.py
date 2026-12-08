"""Check the built reader at phone/tablet/desktop widths with optional Playwright."""
import argparse
import functools
import tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright
from build_site import Site


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("_site"))
    parser.add_argument("--base-path", default="/the-way-we-build")
    parser.add_argument("--chromium", help="Optional path to an installed Chromium executable")
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    chapters = Site(args.site, args.base_path).chapters
    context = next(c for c in chapters if c.route == "book/the-worker/context-and-memory/")
    following = chapters[chapters.index(context) + 1]
    base = args.base_path.strip("/")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        if base:
            mount = root / base
            mount.parent.mkdir(parents=True, exist_ok=True)
            mount.symlink_to(args.site.resolve(), target_is_directory=True)
        else:
            root = args.site.resolve()
        server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=root))
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/" + (base + "/" if base else "")
            routes = [""] + [p.parent.relative_to(args.site).as_posix() + "/"
                             for p in sorted(args.site.rglob("index.html")) if p.parent != args.site]
            errors = []
            with sync_playwright() as p:
                browser = p.chromium.launch(executable_path=args.chromium)
                try:
                    for width in (320, 390, 768, 1440):
                        page = browser.new_page(viewport={"width": width, "height": 900})
                        page.on("pageerror", lambda error: errors.append(str(error)))
                        for route in routes:
                            response = page.goto(url + route, wait_until="networkidle")
                            assert response.status == 200, route
                            assert page.locator("h1").count() == 1, route
                            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), (width, route, "page overflow")
                            assert page.locator("main").inner_text().strip(), route
                            # Images in the viewport must load, and all image URLs must be present.
                            for image in page.locator(".guide-body img").all():
                                assert image.get_attribute("src"), route
                            if args.screenshots and width in (390, 1440) and route in ("", "book/the-worker/", "book/the-worker/context-and-memory/", "guides/01.14/", "how-we-build/"):
                                args.screenshots.mkdir(parents=True, exist_ok=True)
                                filename = (route.strip("/").replace("/", "-") or "home") + f"-{width}.png"
                                page.screenshot(path=str(args.screenshots / filename), full_page=True)
                        page.goto(url, wait_until="networkidle")
                        page.get_by_role("link", name="Begin Chapter 1", exact=True).click()
                        assert page.get_by_role("heading", name="Models and reasoning", exact=True).count() == 1
                        page.get_by_role("link", name="Begin this chapter", exact=True).click()
                        page.locator(".chapter-contents summary").click()
                        assert page.locator(".chapter-contents").evaluate("el => el.open")
                        page.locator(".chapter-contents").get_by_role("link", name="When should a worker ask instead of guess?", exact=True).click()
                        page.locator('a[rel="next"]').click()
                        assert "/book/the-worker/context-and-memory/" in page.url
                        page.get_by_role("link", name="What changes in a fresh session?", exact=True).click()
                        assert page.locator(".chapter-ending").count() == 1
                        if (args.site / following.route / "index.html").is_file():
                            assert page.locator('a[rel="next"]').get_attribute("href") == "/" + (base + "/" if base else "") + following.route
                            page.locator('a[rel="next"]').click()
                            assert page.get_by_role("heading", name=following.title, exact=True).count() == 1
                        else:
                            assert page.locator('a[rel="next"]').count() == 0
                            assert f"{following.title}, is being written" in page.locator(".chapter-ending").inner_text()
                        page.goto(url + "guides/01.14/", wait_until="networkidle")
                        opener = page.locator(".expand-image").first
                        opener.click()
                        assert page.locator("dialog").evaluate("el => el.open")
                        page.locator("dialog img").evaluate("el => el.decode()")
                        assert page.locator("dialog img").evaluate("el => el.naturalWidth > 1000")
                        if args.screenshots and width == 390:
                            page.screenshot(path=str(args.screenshots / "image-viewer-390.png"))
                        if width < 1000:
                            assert page.locator(".image-viewport").evaluate("el => el.scrollWidth > el.clientWidth")
                        page.keyboard.press("Escape")
                        assert not page.locator("dialog").evaluate("el => el.open")
                        assert opener.evaluate("el => document.activeElement === el")
                        opener.click()
                        page.get_by_role("button", name="Close", exact=True).click()
                        assert not page.locator("dialog").evaluate("el => el.open")
                        table = page.locator(".table-scroll")
                        if width == 320:
                            assert table.evaluate("el => el.scrollWidth > el.clientWidth")
                        assert page.get_by_role("link", name="Next guide", exact=False).count() == 1
                        page.locator('a[rel="next"]').click()
                        assert "/guides/01.15/" in page.url
                        page.locator('a[rel="prev"]').click()
                        assert "/guides/01.14/" in page.url
                        page.close()
                        print(f"PASS: {width}px — {len(routes)} pages; no page overflow; viewer, Escape/focus, table and reading navigation")
                    no_js = browser.new_page(java_script_enabled=False)
                    no_js.goto(url + "guides/01.14/", wait_until="networkidle")
                    original = no_js.locator(".expand-image").first.get_attribute("href")
                    no_js.locator(".expand-image").first.click()
                    assert no_js.url.endswith(original), "No-JavaScript original-image link"
                    assert no_js.locator("img").evaluate("el => el.complete && el.naturalWidth > 1000")
                    no_js.close()
                    assert not errors, errors
                    print("PASS: no-JavaScript image fallback; no JavaScript exceptions")
                finally:
                    browser.close()
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    main()
