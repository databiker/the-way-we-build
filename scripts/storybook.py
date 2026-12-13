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
    lessons = [book, *book.get('following_lessons', [])]
    pages = [_lesson(out, lesson, number)
             for number, lesson in enumerate(lessons, 1)]
    template = (ROOT / 'site/storybook.html').read_text(encoding='utf-8')
    for number, (title, article) in enumerate(pages, 1):
        links = []
        for other in (number - 1, number + 1):
            if 1 <= other <= len(pages):
                label = f'‹ Lesson {other}' if other < number else f'Lesson {other} ›'
                heading = escape(pages[other - 1][0])
                links.append(f'<a href="{_page(other)}#lesson">{label} · {heading}</a>')
        fields = dict(title=escape(title), chapter=escape(book['chapter']),
                      number=escape(book['number']), article=article,
                      ending=('<p class="endnote">You’ve reached the last available lesson '
                              'in this chapter.</p>' if number == len(pages) else ''),
                      lesson_number=str(number), adjacent=''.join(links),
                      library='<a href="contents.html">All guides</a>' if library else '')
        html = re.sub(r'{{(\w+)}}', lambda m: fields[m[1]], template)
        (out / _page(number)).write_text(html, encoding='utf-8')


def _page(number):
    return 'index.html' if number == 1 else f'lesson-{number}.html'


def _lesson(out, book, number):
    topic = (ROOT / book['topic']).resolve()
    subprocess.run([sys.executable, str(ROOT / 'scripts/lesson_flow.py'),
                    str(topic), 'check'], check=True)
    flow = json.loads((topic / 'flow.json').read_text())
    folder = (topic / flow['lesson'][0]).parent / 'illustrated-lesson'
    source = (folder / 'README.md').read_text(encoding='utf-8')
    review = json.loads((folder / 'lesson-review.json').read_text())
    title = source.splitlines()[0].removeprefix('# ')
    article = markdown.markdown(source, extensions=['tables', 'fenced_code', 'sane_lists', 'toc'])
    out.mkdir(parents=True, exist_ok=True)
    headings = dict(book.get('art', {}))
    images = []

    def diagram(match):
        name = match[1]
        if not re.fullmatch(r'[\w-]+\.png', name):
            raise ValueError('Expected a local reviewed illustration ' + name)
        images.append(hashlib.sha256((folder / name).read_bytes()).hexdigest())
        directory = 'plates/' if number == 1 else f'plates/lesson-{number}/'
        path = directory + Path(name).stem + '.webp'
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
    if images != review['images']:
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

    article = re.sub(r'<(h[23])[^>]*>(.*?)</\1>', decorate, article)
    if headings:
        raise ValueError('Update artwork for renamed headings ' + str(list(headings)))
    lead = book.get('opening_paragraphs', 1)
    opening = article.split('<h2', 1)[0].split('</p>')
    if not 0 < lead < len(opening):
        raise ValueError('Place the workshop within the opening paragraphs')
    offset = len('</p>'.join(opening[:lead])) + len('</p>')
    article = article[:offset] + art('places/workshop', 'workshop') + article[offset:]
    for path in ('places/factory', 'characters/robot'):
        art(path, '')
    return title, article


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--config', type=Path, default=CONFIG)
    opts = parser.parse_args()
    render(opts.out, config=opts.config)
