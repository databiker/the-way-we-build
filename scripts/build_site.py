"""Publish reviewed guides from the canonical book indexes as a static reading site."""
import argparse
import html
import re
import shutil
import struct
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from xml.etree import ElementTree as ET

import markdown
from markdown.treeprocessors import Treeprocessor

import book

ROOT = book.ROOT
REPO = "https://github.com/databiker/the-way-we-build"
e = html.escape


@dataclass(frozen=True)
class Guide:
    source: Path
    gid: str
    title: str
    part: str
    topic: str

    @property
    def route(self):
        return f"guides/{self.gid}/"


def published_guides():
    """The book's reading order and completion status are the only publication inventory."""
    result = []
    for part, topics in book.inventory():
        for topic, guides in topics:
            for source in guides:
                if book.guide_status(source) == "Reviewed":
                    text = book.read(source)
                    if not book.has_local_artwork(source, text):
                        raise ValueError(f"Reviewed guide lacks local artwork: {source}")
                    result.append(Guide(source, book.GUIDE_ID.search(text)[1],
                                        book.GUIDE.search(text)[1],
                                        book.GUIDE.search(book.read(part))[1],
                                        book.GUIDE.search(book.read(topic))[1]))
    return result


class Site:
    def __init__(self, out, base_path=""):
        self.out = Path(out).resolve()
        # A Pages project lives below /repository-name/; root hosting works too.
        self.base = "/" + base_path.strip("/") if base_path.strip("/") else ""
        if not re.fullmatch(r"(?:/[A-Za-z0-9._-]+)*", self.base):
            raise ValueError("Base path must be a local URL path")
        self.guides = published_guides()
        self.routes = {g.source.resolve(): g.route for g in self.guides}

    def url(self, route=""):
        return self.base + "/" + route

    def source_url(self, path):
        return REPO + "/blob/main/" + quote(path.relative_to(ROOT).as_posix())

    def media(self, path):
        path = path.resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Missing or out-of-repository media: {path}")
        route = "media/" + path.relative_to(ROOT).as_posix()
        target = self.out / route
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)  # Keep the committed image bytes unchanged.
        return self.url(quote(route))

    def render_guide(self, guide):
        lines = book.read(guide.source).splitlines()
        body = "\n".join(line for line in lines[1:]
                         if not re.match(r"^\*\*(Guide ID|Status):\*\*", line)
                         and not re.match(r"^\[(Topic overview|Editable illustration source|Shared storybook kit)\]\(", line))
        md = markdown.Markdown(extensions=["tables", "fenced_code"])
        md.treeprocessors.register(PublicationLinks(md, self, guide), "publication", 15)
        return md.convert(body)

    def layout(self, title, description, content, section="guides"):
        return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(description, quote=True)}">
  <meta name="theme-color" content="#f7efdf">
  <title>{e(title)} · The Way We Build</title>
  <link rel="stylesheet" href="{self.url('assets/site.css')}">
  <script src="{self.url('assets/site.js')}" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header wrap">
    <a class="wordmark" href="{self.url()}"><span class="brand-mark" aria-hidden="true">W</span>The Way We Build</a>
    <nav aria-label="Main navigation">
      <a href="{self.url('#guides')}" {'aria-current="page"' if section == 'guides' else ''}>The guides</a>
      <a href="{self.url('how-we-build/')}" {'aria-current="page"' if section == 'process' else ''}>How we build</a>
    </nav>
  </header>
  <main id="main">{content}</main>
  <footer class="site-footer wrap">
    <p>A growing illustrated field guide.<br><span>Built with agents. Reviewed by people.</span></p>
    <a href="{REPO}">Explore the workshop on GitHub <span aria-hidden="true">→</span></a>
  </footer>
  <dialog class="image-dialog" aria-labelledby="image-dialog-title">
    <div class="dialog-heading"><p id="image-dialog-title">Full-size illustration</p><button type="button" class="close-image" autofocus>Close</button></div>
    <p class="dialog-hint">Scroll across and down to explore the picture.</p>
    <div class="image-viewport" tabindex="0" role="region" aria-label="Scrollable full-size illustration"><img alt=""></div>
  </dialog>
</body>
</html>'''

    def write(self, route, text):
        target = self.out / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def home(self):
        first = self.guides[0]
        owl = self.media(ROOT / "design/storybook/owl-shelf.png")
        groups = []
        for part, intro in (
            ("The Worker", "Get to know the models behind the answers."),
            ("The Work", "Follow the data, from shared definitions to Fabric pipelines."),
            ("The Workshop", "Equip an agent to do good work."),
            ("The Factory", "Make reliable delivery repeatable."),
        ):
            guides = [g for g in self.guides if g.part == part]
            if not guides:
                continue
            rows = "".join(f'''<li><a class="guide-row" href="{self.url(g.route)}"><span class="guide-number" aria-hidden="true">{n:02}</span><span><span class="guide-topic">{e(g.topic)}</span><span class="guide-title">{e(g.title)}</span></span><span class="row-arrow" aria-hidden="true">→</span></a></li>'''
                           for n, g in enumerate(guides, 1))
            groups.append(f'''<section class="collection" aria-labelledby="{part.lower().replace(' ', '-')}"><div class="collection-heading"><h3 id="{part.lower().replace(' ', '-')}">{part}</h3><p>{intro}</p></div><ol class="guide-list">{rows}</ol></section>''')
        feature_html = ""
        feature = next((g for g in self.guides if g.gid == "07.03"), None)
        if feature:
            feature_image = book.IMAGE.search(book.read(feature.source))
            image_src = self.media(feature.source.parent / unquote(feature_image[1]))
            feature_html = f'''<section class="featured wrap" aria-labelledby="featured-title"><div><p class="eyebrow">A look inside</p><h2 id="featured-title">A shared definition.<br>Two useful answers.</h2><p>See how a small change to the data helps two reports agree.</p><a class="text-link" href="{self.url(feature.route)}">Read: {e(feature.title)} <span aria-hidden="true">→</span></a></div><a class="featured-image" href="{self.url(feature.route)}"><img src="{image_src}" width="1672" height="941" loading="lazy" decoding="async" alt="An illustrated Silver ledger: two region labels are conformed so reports agree on customers and seats."></a></section>'''
        content = f'''
    <section class="hero wrap">
      <div class="hero-copy"><p class="eyebrow">An illustrated field guide</p><h1>Understand the work.<br>Learn how we build.</h1><p class="hero-intro">Data, analytics and AI agents, explained one picture at a time.</p><p class="hero-detail">For analysts and engineers finding their way into modern data engineering and working with agents.</p><div class="hero-actions"><a class="button" href="{self.url(first.route)}">Start reading <span aria-hidden="true">→</span></a><a href="#guides">Browse the guides</a></div></div>
      <div class="hero-art"><img src="{owl}" width="1774" height="887" alt="" fetchpriority="high"><p>A little clarity.<br>One concept at a time.</p></div>
    </section>
    {feature_html}
    <section class="library wrap" id="guides" aria-labelledby="library-title"><div class="section-heading"><p class="eyebrow">The collection</p><h2 id="library-title">Find your next idea.</h2><p>Read in order, or follow a question. These are the finished guides so far; the collection is growing.</p></div>{''.join(groups)}</section>
    <section class="workshop-note wrap"><span class="note-flourish" aria-hidden="true">✦</span><div><h2>The guides are also how we learn.</h2><p>We use agents to help make this collection, then inspect the results and improve the way we work. You can follow a real example from work order to finished guide.</p><a class="text-link" href="{self.url('how-we-build/')}">See how we build <span aria-hidden="true">→</span></a></div></section>'''
        self.write("", self.layout("Illustrated guides to data and AI agents",
                                   "Understand data, analytics and AI agents, one illustrated guide at a time.", content))

    def guide_pages(self):
        for i, guide in enumerate(self.guides):
            links = []
            if i:
                prev = self.guides[i - 1]
                links.append(f'<a href="{self.url(prev.route)}" rel="prev"><span>← Previous guide</span>{e(prev.title)}</a>')
            else:
                links.append(f'<a href="{self.url("#guides")}"><span>← The collection</span>All illustrated guides</a>')
            if i + 1 < len(self.guides):
                nxt = self.guides[i + 1]
                links.append(f'<a href="{self.url(nxt.route)}" rel="next"><span>Next guide →</span>{e(nxt.title)}</a>')
            else:
                links.append(f'<a href="{self.url("#guides")}"><span>Back to the collection →</span>More guides are on the way</a>')
            feedback = "https://github.com/databiker/the-way-we-build/issues/new?" + "title=" + quote(f"Reader feedback: {guide.title}") + "&body=" + quote(f"Guide: {guide.gid} — {guide.title}\n\nWhat was confusing, or what helped?\n")
            content = f'''<article class="reading wrap"><header class="guide-header"><a class="back-link" href="{self.url('#guides')}">← All guides</a><p class="eyebrow">{e(guide.part)} <span aria-hidden="true">/</span> {e(guide.topic)}</p><h1>{e(guide.title)}</h1><p class="reading-hint">One idea, illustrated. Tap any picture to explore it at full size.</p></header><div class="guide-body">{self.render_guide(guide)}</div><aside class="guide-notes" aria-label="Guide sources and feedback"><p><a href="{self.source_url(guide.source.with_name('research.md'))}">Sources and research</a> <span aria-hidden="true">·</span> <a href="{self.source_url(guide.source)}">View this guide on GitHub</a></p><a href="{e(feedback, quote=True)}">Something unclear? Share feedback</a></aside><nav class="reading-nav" aria-label="Guide navigation">{''.join(links)}</nav></article>'''
            self.write(guide.route, self.layout(guide.title, f"An illustrated guide: {guide.title}", content))

    def process_page(self):
        # Preserve the historical example without linking to an unpublished reader page.
        monitor_url = (self.url("guides/06.30/")
                       if any(g.gid == "06.30" for g in self.guides)
                       else REPO + "/pull/173")
        monitor_label = "How do we monitor a pipeline run?"
        if not any(g.gid == "06.30" for g in self.guides):
            monitor_label += " (review history on GitHub)"
        content = f'''<article class="process reading wrap"><header class="guide-header"><p class="eyebrow">An open workshop</p><h1>We build the guides.<br>We improve how we build.</h1><p class="hero-intro">This collection is both a learning resource and a working experiment in engineering with agents.</p></header><div class="prose"><p>A person chooses the outcome and sets the quality bar. An agent researches the question, develops the illustration and writes the explanation. A separate agent reviews the actual result. People decide what to publish.</p><h2>Follow one guide through the workshop.</h2><p>Take <a href="{monitor_url}">{e(monitor_label)}</a> The work started with a question about following a Fabric execution into the evidence that explains what happened.</p><ol class="process-steps"><li><h3>Give the work a clear outcome.</h3><p><a href="{REPO}/issues/139">Work order #139</a> defines the guide to develop. The repository supplies the teaching standards and original visual references.</p></li><li><h3>Make the answer visible.</h3><p>Research informs the explanation and illustration. The picture follows one pipeline run into its activities and an error record; the supporting words explain what to inspect.</p></li><li><h3>Inspect what was actually made.</h3><p>Human feedback identified that an earlier version had let screenshots replace the illustrated experience. The production and review guidance changed, and the guide was regenerated using the original references. Screenshots stayed as supporting material.</p></li><li><h3>Review, then publish.</h3><p><a href="{REPO}/pull/173">PR #173</a> records the revision, independent review and checks. Once approved and merged, a finished guide becomes part of this collection.</p></li></ol><h2>What makes this a factory?</h2><p>The repository holds the instructions, tools, examples and work. The factory is the coordinated process that uses them: take a work order, produce a deliverable, check it, repair it when needed and carry the lesson into the next job.</p><p>Some guides still need substantial human direction. We are testing how reliably fresh agents can use the same process. The public work history lets you inspect the evidence as it grows.</p><p><a class="button" href="{REPO}">Explore the repository <span aria-hidden="true">→</span></a></p></div></article>'''
        self.write("how-we-build", self.layout("How we build", "Follow a real illustrated guide from work order through revision and review to publication.", content, "process"))

    def build(self):
        if not self.guides:
            raise ValueError("No reviewed guides to publish")
        # Never clear an arbitrary destination or write into canonical source folders.
        if self.out == ROOT or ROOT.is_relative_to(self.out) or self.out.is_relative_to(ROOT / 'book'):
            raise ValueError("Output must not contain the repository or overlap the book")
        self.out.mkdir(parents=True, exist_ok=True)
        shutil.copytree(ROOT / "site/assets", self.out / "assets", dirs_exist_ok=True)
        shutil.copytree(ROOT / "design/storybook/fonts", self.out / "assets/fonts", dirs_exist_ok=True)
        self.home()
        self.guide_pages()
        self.process_page()
        self.write("404", self.layout("Page not found", "Return to the illustrated guides.",
            f'<section class="reading wrap guide-header"><p class="eyebrow">A missing page</p><h1>Let’s find your way back.</h1><p>This guide may have moved. <a href="{self.url("#guides")}">Browse the collection</a>.</p></section>'))
        shutil.copyfile(self.out / "404/index.html", self.out / "404.html")
        (self.out / ".nojekyll").touch()
        print(f"Built {len(self.guides)} reviewed guides in {self.out} (base: {self.base or '/'})")


class PublicationLinks(Treeprocessor):
    def __init__(self, md, site, guide):
        super().__init__(md)
        self.site, self.guide = site, guide

    def run(self, root):
        for node in list(root.iter()):
            attr = "src" if node.tag == "img" else "href" if node.tag == "a" else None
            if not attr:
                continue
            url = urlsplit(node.get(attr, ""))
            if url.scheme or url.netloc or not url.path:
                continue
            target = (self.guide.source.parent / unquote(url.path)).resolve()
            if target.is_dir():
                target /= "README.md"
            if not target.is_relative_to(ROOT) or not target.is_file():
                raise ValueError(f"Unresolved local link in {self.guide.source}: {node.get(attr)}")
            suffix = "#" + quote(unquote(url.fragment)) if url.fragment else ""
            if target in self.site.routes:
                node.set(attr, self.site.url(self.site.routes[target]) + suffix)
            elif target.suffix.lower() in book.IMAGE_SUFFIXES:
                node.set(attr, self.site.media(target) + suffix)
            else:
                node.set(attr, self.site.source_url(target) + suffix)
                if target.name == "README.md" and target.is_relative_to(ROOT / "book"):
                    note = ET.SubElement(node, "span", {"class": "source-note"})
                    note.text = " (draft on GitHub)"
            if node.tag == "img":
                node.set("loading", "lazy")
                node.set("decoding", "async")
                if target.suffix.lower() == ".png":
                    with target.open("rb") as image:
                        header = image.read(24)
                    if header.startswith(b"\x89PNG\r\n\x1a\n"):
                        width, height = struct.unpack(">II", header[16:24])
                        node.set("width", str(width))
                        node.set("height", str(height))
        # Full-size image URLs remain usable with JavaScript disabled.
        for parent in list(root.iter()):
            if parent.tag == "a":
                continue
            for i, node in enumerate(list(parent)):
                if node.tag == "img":
                    link = ET.Element("a", {"href": node.get("src"), "class": "expand-image",
                                             "aria-label": "Open full-size image: " + node.get("alt", "Illustration")})
                    link.tail, node.tail = node.tail, None
                    link.append(node)
                    hint = ET.SubElement(link, "span", {"class": "image-hint"})
                    hint.text = "Explore the full-size picture →"
                    parent.remove(node)
                    parent.insert(i, link)
                elif node.tag == "table":
                    block = ET.Element("div", {"class": "table-block"})
                    hint = ET.SubElement(block, "p", {"class": "table-hint"})
                    hint.text = "Swipe across the table to read all columns."
                    wrapper = ET.Element("div", {"class": "table-scroll", "tabindex": "0",
                                                 "role": "region", "aria-label": "Scrollable comparison table"})
                    wrapper.append(node)
                    block.append(wrapper)
                    parent.remove(node)
                    parent.insert(i, block)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "_site")
    parser.add_argument("--base-path", default="/the-way-we-build")
    args = parser.parse_args()
    # Build into a new directory so guides removed from publication cannot survive a rebuild.
    if args.out.exists():
        parser.error("Output directory already exists; choose a fresh destination or remove _site first")
    Site(args.out, args.base_path).build()


if __name__ == "__main__":
    main()
