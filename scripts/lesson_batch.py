"""Checkpointed illustration queue. The host runs the emitted worker requests."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def orders(folder):
    plan = (folder / 'visual-plan.md').read_text()
    slots = json.loads((folder / 'placement.json').read_text())
    jobs = {}
    for part in re.split(r'(?m)(?=^## )', plan):
        match = re.match(r'## (\d+)\. ', part)
        if not match:
            continue
        key = match[1].zfill(2)
        filename = re.findall(r'\*\*Filename\*\*.*?`([\w.-]+\.png)`', part)
        require(len(filename) == 1 and key not in jobs, f'Bad brief {key}')
        slot = slots[key]
        name = slot.get('asset', filename[0])
        require(re.fullmatch(key + r'-[\w-]+\.png', name), f'Bad asset {name}')
        brief = part.strip() + '\n'
        if slot.get('continuity'):
            brief += '\nContinuity — ' + slot['continuity'] + '\n'
        jobs[key] = (brief, name, slot)
    require(jobs and set(slots) == set(jobs), 'Plan and placements disagree')
    return jobs


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)


def dispatch(folder, limit):
    out = folder / 'illustrated-lesson'
    count = 0
    for key, (brief, name, _) in orders(folder).items():
        work = out / 'work' / key
        path = work / 'brief.md'
        if path.exists():
            require(path.read_text() == brief, f'{key}: changed brief, review before replacing work')
        if (work / 'accepted.json').exists():
            verified(folder, key)
            print(key, 'accepted, skip')
            continue
        if count >= limit:
            continue
        write(path, brief.encode())
        if (out / name).exists():
            print(key, 'review', out / name)
        else:
            print(key, 'illustrate', path, '->', out / name)
        count += 1


def evidence(folder, key):
    brief, name, _ = orders(folder)[key]
    out = folder / 'illustrated-lesson'
    work = out / 'work' / key
    require((work / 'brief.md').read_text() == brief, 'Stale work order')
    image = (out / name).read_bytes()
    require(image.startswith(b'\x89PNG\r\n\x1a\n') and image[-8:-4] == b'IEND', 'Incomplete PNG')
    files = [work / f'{n}.md' for n in ('reader', 'critique')]
    for path in files:
        require(path.read_text().strip(), f'Empty {path}')
    return dict(asset=name, image=digest(image), brief=digest(brief.encode()),
                reviews={p.name: digest(p.read_bytes()) for p in files})


def accept(folder, key, sha, alt, caption, decision):
    record = evidence(folder, key)
    require(sha == record['image'], 'Reviewed SHA-256 differs from current PNG')
    require(alt.strip() and decision.strip(), 'Describe the figure and why it passed')
    record.update(alt=alt, caption=caption, decision=decision)
    dest = folder / 'illustrated-lesson' / 'work' / key / 'accepted.json'
    write(dest, (json.dumps(record, indent=2, ensure_ascii=False) + '\n').encode())


def verified(folder, key):
    path = folder / 'illustrated-lesson' / 'work' / key / 'accepted.json'
    record = json.loads(path.read_text())
    require(all(record.get(k) == v for k, v in evidence(folder, key).items()),
            f'{key}: inputs changed since review')
    require(record['alt'].strip() and record['decision'].strip(), 'Incomplete acceptance')
    return record


def assemble_with_images(folder):
    source = (folder / 'section.md').read_text()
    images = []
    previous = -1
    for key, (_, _, slot) in orders(folder).items():
        r = verified(folder, key)
        images.append(r['image'])
        marker = '## ' + slot['before']
        hits = list(re.finditer('^' + re.escape(marker) + '$', source, re.M))
        require(len(hits) == 1 and hits[0].start() > previous, f'Placement conflict: {marker}')
        start = hits[0].start()
        left, right = source[:start], source[start:]
        if slot.get('remove_mermaid'):
            scope = left.rfind('\n## ')
            snippet, count = re.subn(r'(?ms)^```mermaid\n.*?^```\n\n', '', left[scope:])
            require(count == 1, 'Expected one flowchart in the preceding section')
            left = left[:scope] + snippet
        block = f"![{r['alt']}]({r['asset']})\n\n"
        if r['caption']:
            block += f"*{r['caption']}*\n\n"
        previous = len(left + block)
        source = left + block + right
    return source.encode(), images


def assemble(folder):
    return assemble_with_images(folder)[0]


def reading_fingerprint(data, images):
    # Bind the reader's handoff to the Markdown AND the ordered PNGs.
    return digest(json.dumps([digest(data), *images], separators=(',', ':')).encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('dispatch').add_argument('--limit', type=int, default=2)
    sub.add_parser('assemble')
    sub.add_parser('check')
    sub.add_parser('finish').add_argument('sha256')
    a = sub.add_parser('accept')
    for option in ('key', 'sha256', 'alt', 'decision'):
        a.add_argument(option)
    a.add_argument('--caption', default='')
    args = parser.parse_args()
    folder = args.folder
    out = folder / 'illustrated-lesson'
    if args.action == 'dispatch':
        require(args.limit > 0, 'Positive batch size required')
        return dispatch(folder, args.limit)
    if args.action == 'accept':
        return accept(folder, args.key, args.sha256, args.alt, args.caption, args.decision)
    data, images = assemble_with_images(folder)
    fingerprint = reading_fingerprint(data, images)
    page = out / 'README.md'
    if args.action == 'assemble':
        write(page, data)
        print('Send only this lesson and its images to a fresh reader:', page, fingerprint)
        return
    require(page.read_bytes() == data, 'Lesson differs from assembly')
    reading = (out / 'lesson-reader.md').read_bytes()
    require(reading.strip(), 'Missing lesson reading')
    proof = dict(lesson=digest(data), reading=digest(reading), images=images)
    dest = out / 'lesson-review.json'
    if args.action == 'finish':
        require(args.sha256 == fingerprint, 'Lesson or illustrations changed during reading')
        write(dest, (json.dumps(proof, indent=2) + '\n').encode())
    require(json.loads(dest.read_text()) == proof, 'Lesson review is stale')
    print('Verified', len(proof['images']), 'illustrations and final reading')


if __name__ == '__main__':
    try:
        main()
    except (OSError, KeyError, ValueError) as err:
        raise SystemExit(str(err)) from err
