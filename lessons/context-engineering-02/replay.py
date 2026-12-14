"""A fictional, read-only migration workshop. Run with Python 3.10+."""
import argparse
from dataclasses import asdict, dataclass
import json


@dataclass(frozen=True)
class Entry:
    source: str
    area: str
    name: str
    grain: str
    status: str
    owner: str


RECORDS = (
    Entry('catalog', 'orders', 'Orders', 'order', 'approved', 'Sales'),
    Entry('catalog', 'orders', 'SalesLines', 'order line', 'approved', 'Sales'),
    Entry('catalog', 'returns', 'Returns', 'return', 'approved', 'Service'),
    Entry('work', 'returns', 'R8', 'return line', 'planned', 'Service'),
)
NEEDS = {'orders': 'order line', 'returns': 'return line'}
CASES = {
    'A': ('orders', 'name', True),
    'B': ('orders', 'area', False),
    'C': ('orders', 'area', True),
    'D': ('returns', 'area', True),
    'E': ('returns', 'area', False),
}


def trace(call, area, lookup, include_grain, records=RECORDS):
    hits = [asdict(r) for r in records if getattr(r, lookup).lower() == area]
    sent = [{k: v for k, v in r.items() if k != 'grain' or include_grain} for r in hits]
    return dict(call=call, revision='v1', lookup=lookup, query=area, returned=hits,
                request=dict(need=NEEDS[area], candidates=sent))


def decide(request):
    """A conservative lab policy on exact strings, independent of the trace."""
    candidates = request['candidates']
    if any(not all(row.get(key) for key in ('source', 'grain', 'status', 'owner', 'name')) for row in candidates):
        return 'ask'
    matches = [row for row in candidates if row['grain'] == request['need']]
    if len(matches) != 1:
        return 'ask'
    row = matches[0]
    if row['source'] == 'catalog' and row['status'] == 'approved':
        return 'propose reuse of ' + row['name']
    if row['source'] == 'work' and row['status'] == 'planned':
        return 'coordinate ' + row['name'] + ' with ' + row['owner']
    return 'ask'


def run(call):
    receipt = trace(call, *CASES[call])
    receipt['proposal'] = decide(receipt['request'])
    return receipt


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('call', nargs='?', choices=CASES)
    cli.add_argument('--request', action='store_true', help='show only the input for an independent worker')
    options = cli.parse_args()
    for call in ([options.call] if options.call else CASES):
        receipt = run(call)
        if options.call:
            print(json.dumps(receipt['request'] if options.request else receipt, indent=2))
        else:
            print(call, '·', receipt['proposal'])
