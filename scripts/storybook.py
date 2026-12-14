"""Render the Option D cover, chapter and verified illustrated lesson for Pages."""
import argparse
import hashlib
from html import escape, unescape
import json
from pathlib import Path
import re
import subprocess
import sys

import markdown
import chapter_reading
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'site/storybook.json'


def export(source, target, size):
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        image.thumbnail((size, size), Image.Resampling.LANCZOS)
        image.save(target, 'WEBP', quality=92, method=5)
        return image.size


def render(out, library=False, config=CONFIG):
    book = json.loads(config.read_text(encoding='utf-8'))
    reading = [book, *book.get('following_lessons', [])]
    opening = book.get('opening')
    lessons = [*([opening] if opening else []), *reading]
    start = 0 if opening else 1
    pages = {n: _lesson(out, lesson, n) for n, lesson in enumerate(lessons, start)}
    template = (ROOT / 'site/storybook.html').read_text(encoding='utf-8')
    for number, (title, article) in pages.items():
        links = []
        is_opening = number == 0
        details = opening if is_opening else book
        help_text = ''
        if details.get('lookup'):
            source = (ROOT / details['topic'] / details['lookup']).read_text(encoding='utf-8')
            question, note = source.strip().split('\n', 1)
            help_text = ('<details class="lookup" id="copilot-controls"><summary>'
                         + escape(question.removeprefix('# ')) + '</summary>'
                         + markdown.markdown(note.strip()) + '</details>')
        if is_opening:
            links.append('<a href="https://github.com/databiker/the-way-we-build/issues/393">'
                         'Part I · Five chapters on GitHub</a>')
            links.append('<a href="worker.html#lesson">Further reading · '
                         + escape(pages[1][0]) + '</a>')
        else:
            if opening:
                links.append('<a href="index.html#lesson">‹ Back to Part I</a>')
            for other in (number - 1, number + 1):
                if 1 <= other <= len(reading):
                    label = f'‹ Lesson {other}' if other < number else f'Lesson {other} ›'
                    heading = escape(pages[other][0])
                    links.append(f'<a href="{_page(other, opening)}#lesson">{label} · {heading}</a>')
        ending = ''
        if is_opening:
            ending = ('<p class="endnote"><a class="continue" href="https://github.com/databiker/the-way-we-build/issues/424">'
                      '<small>Opening question on GitHub ↗</small>Chapter 2 · I hit Go</a></p>')
        elif number == len(reading):
            ending = '<p class="endnote">You’ve reached the last available lesson in this chapter.</p>'
        fields = dict(title=escape(title), chapter=escape(details['chapter']),
                      number=escape(details.get('label', 'Chapter ' + details['number'])),
                      short_title=escape(details.get('short_title', details['chapter'])),
                      subtitle=escape(details.get('subtitle', 'A field guide to engineering work with AI')),
                      article=article, help=help_text,
                      ending=ending,
                      reading='chapter' if is_opening else f'lesson {number}',
                      folio='' if is_opening else f' &nbsp;·&nbsp; Lesson {number}',
                      adjacent=''.join(links),
                      library='<a href="contents.html">All guides</a>' if library else '')
        html = re.sub(r'{{(\w+)}}', lambda m: fields[m[1]], template)
        (out / _page(number, opening)).write_text(html, encoding='utf-8')


def _page(number, opening):
    if number == 0:
        return 'index.html'
    if number == 1:
        return 'worker.html' if opening else 'index.html'
    return f'lesson-{number}.html'


def question_pages(article, breaks=(), notes=None):
    """Keep the reviewed order and original fragment IDs, with one question per turn."""
    for anchor in breaks:
        match = re.compile(r'<h3 id="' + re.escape(anchor) + r'">(.+?)</h3>')
        article, count = match.subn(lambda m: f'<h2 id="{anchor}">{m[1]}</h2>', article)
        if count != 1:
            raise ValueError('Missing or ambiguous page break at ' + anchor)
    chunks = re.split(r'(?=<h[12] id=")', article)
    if chunks.pop(0).strip() or not chunks:
        raise ValueError('The chapter must begin with a question')
    pages = []
    for chunk in chunks:
        head = re.match(r'<h[12] id="([^"]+)">(.+?)</h[12]>', chunk)
        figure = re.search(r'<p><img [^>]+></p>\s*<p class="caption">.*?</p>', chunk)
        if not head or not figure or chunk.count('<img ') != 1:
            raise ValueError('Each question needs a heading and one captioned illustration')
        anchor, title = head.groups()
        intro = re.sub(r'<(/?)h3\b', r'<\1h2', chunk[head.end():figure.start()].strip())
        follow = chunk[figure.end():].strip()
        follow = re.sub(r'<(/?)h3\b', r'<\1h2', follow)
        pages.append((anchor, title, intro, figure[0], follow))

    def turn(index, step):
        if not 0 <= index + step < len(pages):
            return ''
        anchor, name = pages[index + step][:2]
        rel, label = ('prev', '‹ Previous') if step < 0 else ('next', 'Next ›')
        return f'<a href="#{anchor}" rel="{rel}"><small>{label}</small>{name}</a>'

    # Keep optional reading aids separate from the reviewed lesson and caption.
    notes = dict(notes or {})
    blocks = []
    for i, (anchor, title, intro, figure, follow) in enumerate(pages):
        note = notes.pop(anchor, '')
        aid = (f'<aside class="page-note">{markdown.markdown(note)}</aside>' if note else '')
        blocks.append(
            f'<section class="question" aria-labelledby="{anchor}">\n'
            f'<div class="intro"><h1 id="{anchor}">{title}</h1>\n{intro}</div>\n'
            f'<figure>{figure}{aid}</figure>\n<div class="follow">{follow}</div>\n'
            f'<div class="turns">{turn(i, -1)}{turn(i, 1)}</div>\n</section>')
    if notes:
        raise ValueError('Unknown page for reading aid ' + ', '.join(notes))
    return '\n'.join(blocks)


def _lesson(out, book, number):
    topic = (ROOT / book['topic']).resolve()
    if book.get('parts'):
        source, figures = chapter_reading.verified(topic)
        folder = topic
    else:
        subprocess.run([sys.executable, str(ROOT / 'scripts/lesson_flow.py'),
                        str(topic), 'check'], check=True)
        flow = json.loads((topic / 'flow.json').read_text())
        folder = (topic / flow['lesson'][0]).parent / 'illustrated-lesson'
        source = (folder / 'README.md').read_text(encoding='utf-8')
        review = json.loads((folder / 'lesson-review.json').read_text())
        figures = None
    title = source.splitlines()[0].removeprefix('# ')
    article = markdown.markdown(source, extensions=['tables', 'fenced_code', 'sane_lists', 'toc'])
    out.mkdir(parents=True, exist_ok=True)
    headings = dict(book.get('art', {}))
    images = []

    def diagram(match):
        name = match[1]
        if figures is not None:
            if name not in figures:
                raise ValueError('Unknown chapter illustration ' + name)
        elif not re.fullmatch(r'[\w-]+\.png', name):
            raise ValueError('Expected a local reviewed illustration ' + name)
        images.append(hashlib.sha256((folder / name).read_bytes()).hexdigest())
        directory = 'plates/opening/' if number == 0 else (
            'plates/' if number == 1 else f'plates/lesson-{number}/')
        prefix = name.split('/')[0] + '/' if figures is not None else ''
        path = directory + prefix + Path(name).stem + '.webp'
        w, h = export(folder / name, out / path, 2400)
        return f' loading="lazy" width="{w}" height="{h}" src="{path}"'

    # Transform only the lesson's images, before adding any decorative artwork.
    article = re.sub(r'<img [^>]+>', lambda image: re.sub(
        r' src="([^"]+)"', diagram, image[0]), article)
    # Only the paragraph directly following a plate can be its caption.
    article = re.sub(r'(<p><img [^>]+></p>\s*)<p>(?=<em>)',
                     r'\1<p class="caption">', article)
    if book.get('row_headers'):
        article = re.sub(r'(<tr>\s*)<td>(.*?)</td>',
                         r'\1<th scope="row">\2</th>', article)
    expected = list(figures.values()) if figures is not None else review['images']
    if images != expected:
        raise ValueError('The rendered illustrations differ from the approved sequence')

    def art(path, css):
        if not re.fullmatch(r'(objects|characters|places)/[a-z0-9-]+', path):
            raise ValueError('Invalid art path ' + path)
        src = f'art/{path}.webp'
        w, h = export(ROOT / f'design/{path}.png', out / src,
                      1650 if path.startswith('places/') else 850)
        return (f'<img loading="lazy" class="{css}" width="{w}" height="{h}" '
                f'src="{src}" alt="">')

    def decorate(match):
        heading = unescape(re.sub('<[^>]+>', '', match[2]))
        path = headings.pop(heading, None)
        if not path:
            return '<div class="divider" aria-hidden="true">✽</div>' + match[0]
        return art(path, 'vignette ' + Path(path).name) + match[0]

    if figures is None:
        article = re.sub(r'<(h[23])[^>]*>(.*?)</\1>', decorate, article)
    if headings:
        raise ValueError('Update artwork for renamed headings ' + str(list(headings)))
    lead = book.get('opening_paragraphs', 1)
    opening = article.split('<h2', 1)[0].split('</p>')
    if not 0 < lead < len(opening):
        raise ValueError('Place the workshop within the opening paragraphs')
    offset = len('</p>'.join(opening[:lead])) + len('</p>')
    workshop = art('places/workshop', 'workshop')
    if book.get('preview') and images:
        insert = '<button id="preview" hidden>' + escape(book['preview']) + '</button>'
    else:
        insert = workshop
    article = article[:offset] + insert + article[offset:]
    if figures is not None:
        article = question_pages(article, book.get("page_breaks", ()), book.get("page_notes"))
    for path in ('places/factory', 'characters/robot'):
        art(path, '')
    return title, article


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--config', type=Path, default=CONFIG)
    opts = parser.parse_args()
    render(opts.out, config=opts.config)
