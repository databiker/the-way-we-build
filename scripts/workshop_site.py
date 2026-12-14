"""Check the workshop guides and optionally build their illustrated reading site."""
import argparse
import json
import re
import shutil
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "guides"
REPO = "https://github.com/databiker/the-way-we-build"
STYLE = """
body{margin:auto;max-width:72rem;background:#fffaf0;color:#322215;padding:4vw;font:1.15rem/1.6 Georgia,serif}
a{color:#164677;text-underline-offset:.18em}h1,h2{line-height:1.15}h1{font-size:clamp(2rem,5vw,3.7rem)}
nav,footer{border-block:1px solid #cdac72;padding:1em 0;margin:1em auto;font:600 1rem system-ui}
main{max-width:48rem;margin:auto;overflow-wrap:anywhere}img{width:100%;height:auto}
.contents{max-width:58rem}
.opening{max-width:42rem}.example{display:grid;grid-template-columns:3fr 2fr;align-items:center;gap:2rem;margin:2rem 0}
.example figure{margin:0;text-align:center}.example figure img{display:block;max-width:21rem;margin:auto}
.case-chapters{display:grid;grid-template-columns:max-content 1fr;gap:.8rem 1.5rem}
.case-chapters dt{font-weight:bold}.case-chapters dd{margin:0}
@media(max-width:38rem){.example,.case-chapters{display:block}.case-chapters dd{margin:.2rem 0 1rem}.example figure{margin:1.25rem 0}.example figure img{max-width:15rem}}

.chapter{border-top:1px solid #cdac72;padding:2rem 0;display:grid;grid-template-columns:minmax(8rem,12rem) 1fr;gap:2rem}
.chapter img{display:block;box-shadow:0 4px 14px #55371022}.chapter h2{margin-top:0}
.chapter li{margin:.45rem 0}.chapter ul,.chapter ol{padding-left:1.6rem}
details summary{cursor:pointer;color:#164677}.reading-links{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem}
@media(max-width:38rem){.chapter{display:block}.chapter>a{display:block;float:right;width:5.3rem;margin:0 0 .75rem .75rem}.chapter details{clear:both}}
pre{overflow:auto}table{display:block;overflow:auto}
"""

def page(title, body, home):
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · The Way We Build</title><style>{STYLE}</style>
<nav><a href="{home}">The Way We Build</a> &nbsp; / &nbsp; Illustrated guides</nav>
{body}
<footer><a href="{home}contents.html">All guides</a> · <a href="{REPO}">GitHub</a></footer></html>"""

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

def contents(guides):
    chapters = json.loads((ROOT / "site/reading-order.json").read_text())
    titles = {}
    for source, (title, _, _) in guides.items():
        slug = source.parent.relative_to(GUIDES).as_posix()
        suffix = {"anatomy-of-context-ferry": " · Ferry example",
                  "anatomy-of-an-agent-harness/call-7": " · Call 7"}.get(slug, "")
        titles[slug] = title + suffix

    sequence = ["what-is-an-agent-factory-builder", "what-does-the-engineer-do", "the-operators-field-guide"]
    locations = {slug: ("start-here", "Field guide") for slug in sequence}
    sections = []

    def guide_link(slug, prefix=""):
        return f'<a href="{prefix}guides/{quote(slug)}/">{escape(titles[slug])}</a>'

    for chapter in chapters:
        title = chapter["title"]
        anchor = title.lower().replace(" ", "-")
        order, related = chapter["sequence"], chapter["related"]
        for slug in order + related:
            if slug not in titles or slug in locations:
                raise ValueError(f"Missing or repeated guide in reading order: {slug}")
            locations[slug] = anchor, title
        sequence.extend(order)
        first = order[0]
        cover = guides[GUIDES / first / "README.md"][2][0].relative_to(ROOT)
        steps = "".join(f"<li>{guide_link(slug)}</li>" for slug in order)
        more = "".join(f"<li>{guide_link(slug)}</li>" for slug in related)
        sections.append(
            f'<section class="chapter" id="{anchor}"><a href="guides/{quote(first)}/">'
            f'<img loading="lazy" src="{quote(cover.as_posix())}" alt="{escape(titles[first], quote=True)}"></a>'
            f'<div><h2>{escape(title)}</h2><p>{escape(chapter["question"])}</p><ol>{steps}</ol>'
            f'<details><summary>Explore more in this chapter ({len(related)})</summary><ul>{more}</ul>'
            '</details></div></section>'
        )
    extra = [slug for slug in titles if slug not in locations]
    if extra:
        items = "".join(f"<li>{guide_link(slug)}</li>" for slug in extra)
        sections.append(f'<section id="new-guides"><h2>New guides</h2><ul>{items}</ul></section>')

    navigation = {}
    for slug, (anchor, title) in locations.items():
        home = "../" * (len(Path(slug).parts) + 1)
        links = [f'<a href="{home}contents.html#{anchor}">{escape(title)} contents</a>']
        if slug in sequence:
            i = sequence.index(slug)
            if i:
                links.append("Previous · " + guide_link(sequence[i - 1], home))
            if i + 1 < len(sequence):
                links.append("Next · " + guide_link(sequence[i + 1], home))
        navigation[slug] = '<nav class="reading-links" aria-label="Reading order">' + " ".join(links) + '</nav>'

    restart_guide = GUIDES / "what-survives-a-vs-code-restart" / "README.md"
    artwork = guides[restart_guide][2][0].relative_to(ROOT)
    opening = Template((ROOT / "site/start-here.html").read_text()).substitute(
        repo=REPO, artwork=quote(artwork.as_posix()), first_guide=f"guides/{quote(sequence[0])}/",
    )
    body = '<main class="contents">' + opening + "".join(sections) + '</main>'
    return body, navigation


def build(out=None):
    sources = sorted(p for p in GUIDES.rglob("README.md")
                     if "source" not in p.relative_to(GUIDES).parts and p.parent != GUIDES)
    if not sources:
        raise ValueError("No guides found")
    guides = {p: check(p) for p in sources}
    print(f"Validated {len(guides)} guides")
    body, navigation = contents(guides)
    if out is None:
        return
    import markdown
    out.mkdir()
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
        slug = source.parent.relative_to(GUIDES).as_posix()
        reading_links = navigation.get(slug, "")
        (dest / "index.html").write_text(page(title, f"<main>{html}{reading_links}</main>", home))
    (out / "contents.html").write_text(page("Illustrated guides", body, "./"))
    from storybook import render
    render(out, library=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Build into a new directory after checking")
    args = parser.parse_args()
    if args.out is None:
        # The existing guide-validation job checks the inventory before publication.
        from factory_curriculum import check_audit, read_map
        counts = check_audit(read_map())
        print(f'Curriculum accounts for {counts[0]} guides and {counts[1]} illustrated lessons')
    build(args.out)
