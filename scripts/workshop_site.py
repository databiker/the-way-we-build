"""Check the workshop guides and optionally build their illustrated reading site."""
import argparse
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "guides"
REPO = "https://github.com/databiker/the-way-we-build"
STYLE = """
body{margin:auto;max-width:72rem;background:#fffaf0;color:#322215;padding:4vw;font:1.15rem/1.6 Georgia,serif}
a{color:#164677;text-underline-offset:.18em}h1,h2{line-height:1.15}h1{font-size:clamp(2rem,5vw,3.7rem)}
nav,footer{border-block:1px solid #cdac72;padding:1em 0;margin:1em auto;font:600 1rem system-ui}
main{max-width:48rem;margin:auto;overflow-wrap:anywhere}img{width:100%;height:auto}
.grid{display:grid;gap:2rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr))}
.grid a{text-decoration:none;font-size:1.35rem;line-height:1.25;font-weight:bold}
.grid img{aspect-ratio:4/3;object-fit:cover;object-position:top;border:1px solid #cdac72;margin-bottom:.5rem}
.grid a:hover{text-decoration:underline}pre{overflow:auto}table{display:block;overflow:auto}
"""

def page(title, body, home):
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · The Way We Build</title><style>{STYLE}</style>
<nav><a href="{home}">The Way We Build</a> &nbsp; / &nbsp; Illustrated guides</nav>
{body}
<footer><a href="{home}">All guides</a> · <a href="{REPO}">GitHub</a></footer></html>"""

def check(source):
    text = source.read_text(encoding="utf-8")
    title = text.splitlines()[0]
    if not title.startswith("# ") or not title[2:].strip():
        raise ValueError(f"Missing title in {source}")
    images = []
    for kind, raw in re.findall(r'(!?)\[[^\]]*\]\(([^)]+)\)', text):
        url = urlsplit(raw)
        if url.scheme or url.netloc or not url.path:
            continue
        target = (source.parent / unquote(url.path)).resolve()
        if target.is_dir():
            target /= "README.md"
        if not target.is_relative_to(ROOT) or not target.is_file():
            raise ValueError(f"Broken link in {source}: {raw}")
        if kind:
            if not target.is_relative_to(GUIDES) or not target.stat().st_size:
                raise ValueError(f"Missing guide artwork in {source}: {raw}")
            images.append(target)
    if not images:
        raise ValueError(f"No local artwork in {source}")
    return title[2:].strip(), text, images

def build(out=None):
    sources = sorted(p for p in GUIDES.rglob("README.md")
                     if "source" not in p.relative_to(GUIDES).parts and p.parent != GUIDES)
    if not sources:
        raise ValueError("No guides found")
    guides = {p: check(p) for p in sources}
    print(f"Validated {len(guides)} guides")
    if out is None:
        return
    import markdown
    out.mkdir()
    cards = []
    for source, (title, text, images) in guides.items():
        folder = source.parent.relative_to(ROOT)
        home = "../" * len(folder.parts)
        dest = out / folder
        dest.mkdir(parents=True, exist_ok=True)
        for image in images:
            copy = out / image.relative_to(ROOT)
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(image, copy)

        def link(match):
            raw = match[1]
            url = urlsplit(raw)
            if url.scheme or url.netloc or not url.path:
                return match[0]
            target = (source.parent / unquote(url.path)).resolve()
            if target.is_dir():
                target /= "README.md"
            if target in guides:
                href = home + quote(str(target.parent.relative_to(ROOT))) + "/"
            elif target in images:
                return match[0]
            else:
                href = REPO + "/blob/main/" + quote(str(target.relative_to(ROOT)))
            return 'href="' + href + ('#' + url.fragment if url.fragment else '') + '"'

        html = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
        html = re.sub(r'href="([^"]+)"', link, html)
        html = re.sub(r'<img ([^>]*?)src="([^"]+)"([^>]*)>', r'<a href="\2"><img \1src="\2"\3></a>', html)
        (dest / "index.html").write_text(page(title, f"<main>{html}</main>", home))
        label = {"anatomy-of-context-ferry": " · Ferry example", "call-7": " · Call 7"}.get(folder.name, "")
        cover = quote(str(images[0].relative_to(ROOT)))
        cards.append(f'<a href="{quote(str(folder))}/"><img loading="lazy" src="{cover}" alt="">{escape(title + label)}</a>')
    body = '<h1>The Way We Build</h1><div class="grid">' + "\n".join(cards) + '</div>'
    (out / "index.html").write_text(page("Illustrated guides", body, "./"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Build into a new directory after checking")
    build(parser.parse_args().out)
