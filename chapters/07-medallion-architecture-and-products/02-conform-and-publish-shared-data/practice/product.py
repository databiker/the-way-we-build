"""Small, local teaching transformation; Python 3.11+, standard library only.

Run from any folder. Writes only to a new --out directory. No tenant access.
"""
import argparse
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = ['customer_id', 'month', 'region', 'status', 'seats', 'eligible', 'lost']


def rows(path):
    with Path(path).open(newline='') as handle:
        return list(csv.DictReader(handle))


def build(corrected=True, received=None):
    if received is None:
        # Repository lookup belongs only to the local fixture route. Uploaded
        # notebook resources use received mode and have no repository hierarchy.
        relative = 'chapters/06-data-engineering-building-blocks/02-make-the-implementation-reusable/practice'
        receiving = next((parent / relative for parent in HERE.parents
                          if (parent / relative / 'january.csv').is_file()
                          and (parent / relative / 'february.csv').is_file()), None)
        if receiving is None:
            raise RuntimeError('local fixture route requires repository; supply received table exports')
        bronze = rows(receiving / 'january.csv') + rows(receiving / 'february.csv')
    else:
        # Use the actual Chapter 6 table exports on the connected route.
        source_fields = ['event_id', 'customer_id', 'month', 'status', 'region', 'seats']
        delivered = rows(Path(received) / 'ch06_january.csv') + rows(Path(received) / 'ch06_february.csv')
        bronze = [{k: r[k] for k in source_fields} for r in delivered]
    bronze = [dict(r, revision='1') for r in bronze]
    if corrected:
        bronze += rows(HERE / 'corrections.csv')
    rejected, events = [], {}
    for original in bronze:
        r = dict(original)
        if not r['customer_id']:
            rejected.append(dict(r, reason='missing_customer_id'))
            continue
        r['region'] = r['region'].strip().upper()
        if r['status'] not in {'active', 'inactive'} or r['region'] not in {'WEST', 'EAST'}:
            raise ValueError('unexpected status or region')
        int(r['seats'])
        key = (r['event_id'], int(r['revision']))
        if key in events and events[key] != r:
            raise ValueError('conflicting same event revision')
        events[key] = r  # Exact replay collapses; conflicting replay fails above.
    latest = {}
    for (event, revision), r in sorted(events.items()):
        if event not in latest or revision > int(latest[event]['revision']):
            latest[event] = r
    silver = sorted(latest.values(), key=lambda r: (r['customer_id'], r['month']))
    indexed = {}
    for r in silver:
        key = (r['customer_id'], r['month'])
        if key in indexed:
            raise ValueError('two different events claim one customer-month')
        indexed[key] = r
    gold = []
    for customer in sorted({r['customer_id'] for r in silver}):
        for month, previous in [('2026-01', None), ('2026-02', '2026-01')]:
            current = indexed.get((customer, month))
            prior = indexed.get((customer, previous))
            # Missing observations remain unknown; absence never implies lost.
            known = current is not None
            eligible = int(known and prior is not None and prior['status'] == 'active')
            gold.append(dict(customer_id=customer, month=month,
                             region=(current or prior)['region'],
                             status=current['status'] if known else 'unknown',
                             seats=current['seats'] if known else '',
                             eligible=str(eligible),
                             lost=str(int(eligible == 1 and current['status'] == 'inactive'))))
    return bronze, rejected, silver, gold


def validate(gold):
    if len(gold) != 6 or any(set(r) != set(FIELDS) for r in gold):
        raise ValueError('row count or columns differ')
    if len({(r['customer_id'], r['month']) for r in gold}) != len(gold):
        raise ValueError('duplicate product key')
    for r in gold:
        if r['eligible'] not in {'0', '1'} or r['lost'] not in {'0', '1'}:
            raise ValueError('invalid flag')
        if int(r['lost']) > int(r['eligible']):
            raise ValueError('lost exceeds eligible')


def check(received=None):
    bronze, rejected, silver, gold = build(received=received)
    validate(gold)
    expected = rows(HERE / 'gold_expected.csv')
    bag = lambda rr: Counter(tuple(r[f] for f in FIELDS) for r in rr)
    assert bag(gold) == bag(expected), 'full records differ from hand-authored oracle'
    assert (len(bronze), len(rejected), len(silver)) == (9, 1, 6)
    _, _, _, before = build(False, received=received)
    assert bag(before) == bag(rows(HERE / 'gold_uncorrected_expected.csv')), 'uncorrected records differ'
    feb = [r for r in before if r['month'] == '2026-02']
    assert sum(int(r['eligible']) for r in feb) == 2
    assert sum(int(r['lost']) for r in feb) == 1
    assert next(r for r in feb if r['customer_id'] == 'C103')['status'] == 'unknown'
    for answer in rows(HERE / 'answers.csv'):
        selected = [r for r in gold if r['month'] == answer['month']
                    and (answer['region'] == 'ALL' or r['region'] == answer['region'])]
        eligible = sum(int(r['eligible']) for r in selected)
        lost = sum(int(r['lost']) for r in selected)
        assert (eligible, lost) == (int(answer['eligible']), int(answer['lost']))
        rate = lost / eligible if eligible else None
        assert (rate is None and answer['rate'] == 'BLANK') or (rate is not None and abs(rate - float(answer['rate'])) < 1e-9)
    bad = [dict(r) for r in gold]
    bad[-1] = dict(bad[0])
    try:
        validate(bad)
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate must be rejected')
    assert build(received=received)[3] == gold, 'repeat changed output'
    print('PASS: corrected records, missing key, duplicate, unknown, slices, contract rejection, repeat')
    return bronze, rejected, silver, gold


def write(path, records, fields):
    with path.open('w', newline='') as handle:
        w = csv.DictWriter(handle, fieldnames=fields)
        w.writeheader()
        w.writerows(records)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='new disposable output directory')
    parser.add_argument('--uncorrected', action='store_true', help='export the independently checked pre-correction baseline')
    parser.add_argument('--received', type=Path, help='actual Chapter 6 table-export directory, containing ch06_january.csv and ch06_february.csv')
    args = parser.parse_args()
    bronze, rejected, silver, gold = check(args.received)
    if args.uncorrected:
        bronze, rejected, silver, gold = build(False, received=args.received)
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        write(args.out / 'gold.csv', gold, FIELDS)
        write(args.out / 'silver.csv', silver, list(silver[0]))
        write(args.out / 'rejected.csv', rejected, list(rejected[0]))
        write(args.out / 'customers.csv',
              [dict(customer_id='C101', region='WEST'), dict(customer_id='C102', region='WEST'), dict(customer_id='C103', region='EAST')],
              ['customer_id', 'region'])
        write(args.out / 'months.csv', [dict(month=m) for m in ['2026-01', '2026-02', '2026-03']], ['month'])
