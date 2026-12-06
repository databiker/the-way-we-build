"""Local, constructed factory rehearsal. Python 3.11+, no network or board writes.

Validate evidence shape, blocked discovery, shared planning, claim/recovery and
one reproducible optimization candidate. Outputs are simulations, never releases.
"""
import argparse
import csv
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent


def discover(snapshot, model, denied=False):
    return dict(version=1, mode='constructed', model=model['id'],
                workspace=snapshot['workspace'], captured=snapshot['captured'],
                evidence=['legacy_models.json#' + model['id']],
                dependencies=[dict(id=s, binding=model['binding'],
                                   verified=not denied) for s in model['sources']],
                measures=model['measures'], security=model['security'],
                consumers=model['consumers'],
                unknowns=[dict(id=s, reason='simulated source definition access denied')
                          for s in model['sources']] if denied else [])


def validate(record):
    required = {'version', 'mode', 'model', 'workspace', 'captured', 'evidence',
                'dependencies', 'measures', 'security', 'consumers', 'unknowns'}
    if set(record) != required or record['version'] != 1:
        raise ValueError('unknown version or missing fields')
    if not all(record[k] for k in ['model', 'workspace', 'captured', 'evidence']):
        raise ValueError('missing provenance')
    for d in record['dependencies']:
        if set(d) != {'id', 'binding', 'verified'} or type(d['verified']) is not bool:
            raise ValueError('invalid dependency')
        if not d['id'] or not d['binding']:
            raise ValueError('missing source identity')
        if not d['verified'] and not any(u['id'] == d['id'] and u['reason'] for u in record['unknowns']):
            raise ValueError('unverified dependency must retain unknown')


def order(graph):
    if any(not set(deps) <= graph.keys() for deps in graph.values()):
        raise ValueError('missing prerequisite')
    done, sequence = set(), []
    while len(done) < len(graph):
        ready = sorted(n for n, deps in graph.items() if n not in done and set(deps) <= done)
        if not ready:
            raise ValueError('cycle')
        sequence.append(ready)
        done.update(ready)
    return sequence


def claim(owners, item, worker):
    if item in owners:
        return False
    owners[item] = worker
    return True


def check():
    snapshot = json.loads((HERE / 'legacy_models.json').read_text())
    a, b = [discover(snapshot, model) for model in snapshot['models']]
    failed = discover(snapshot, snapshot['models'][0], denied=True)
    for record in [a, b, failed]:
        validate(record)
    assert failed['unknowns'] and not failed['dependencies'][0]['verified']
    malformed = dict(failed, unknowns=[])
    try:
        validate(malformed)
    except ValueError:
        pass
    else:
        raise AssertionError('lost unknown was accepted')
    shared = {d['id'] for d in a['dependencies']} & {d['id'] for d in b['dependencies']}
    assert shared == {'training:source/customer-history'}
    # Proposed graph, not published work. Existing WO-PRODUCT-VERIFY is linked once.
    graph = {'WO-PRODUCT-VERIFY': [], 'CHURN-CONNECT': ['WO-PRODUCT-VERIFY'],
             'GROWTH-CONNECT': ['WO-PRODUCT-VERIFY'],
             'CHURN-RELEASE': ['CHURN-CONNECT'], 'GROWTH-RELEASE': ['GROWTH-CONNECT']}
    sequence = order(graph)
    cyclic = {k: list(v) for k, v in graph.items()}
    cyclic['WO-PRODUCT-VERIFY'] = ['CHURN-RELEASE']
    try:
        order(cyclic)
    except ValueError as error:
        assert str(error) == 'cycle'
    else:
        raise AssertionError('cycle accepted')
    owners = {}
    assert claim(owners, 'WO-PRODUCT-VERIFY', 'worker-a')
    assert not claim(owners, 'WO-PRODUCT-VERIFY', 'worker-b')
    # A single-process coordinator owns this dictionary; no distributed lock claim.
    deployed, verified = 'v1', False
    deployed = 'v2-failing-validation'
    assert not verified  # No dependent release on status alone.
    deployed = 'v1'  # Constructed rollback to recorded last-known-good fixture.
    verified = True
    assert deployed == 'v1' and verified
    with (HERE / 'legacy_history.csv').open(newline='') as handle:
        rows = list(csv.DictReader(handle))
    # Compare the newly built product to separately authored legacy records.
    # This checks Python fixture parity, never a deployed DAX query or security.
    product_path = HERE.parents[3] / '02-the-work/07-medallion-and-data-products/practice/02-conform-and-publish-shared-data/product.py'
    gold = runpy.run_path(str(product_path))['build']()[3]
    mapping = {'Cust': 'customer_id', 'Period': 'month', 'Region': 'region',
               'State': 'status', 'Seats': 'seats', 'Eligible': 'eligible', 'Lost': 'lost'}
    legacy_bag = sorted(tuple(r[k] for k in mapping) for r in rows)
    def parity(records):
        return sorted(tuple(r[k] for k in mapping.values()) for r in records) == legacy_bag
    assert parity(gold), 'new product differs from independent legacy fixture'
    candidate = [dict(r) for r in gold]
    candidate[-1]['lost'] = '0'
    assert not parity(candidate), 'wrong candidate escaped parity gate'
    restored = [dict(r) for r in gold]
    assert parity(restored), 'restored local records failed parity'
    feb = [r for r in rows if r['Period'] == '2026-02']
    assert sum(int(r['Eligible']) for r in feb) == 3
    assert sum(int(r['Lost']) for r in feb) == 2
    assert sum(int(r['Seats']) for r in feb if r['State'] == 'active') == 11
    proposal = dict(version=1, kind='optimization', rule='normalization-candidate-v1',
                    assets=['scratch:january_region', 'scratch:february_region', 'scratch:received_region'],
                    evidence='three uppercase rules plus one case-preserving broad-search false positive in the optimization factory rehearsal',
                    baseline=dict(duplicate_rule_definitions=3),
                    target=dict(shared_operations=1, caller_locations=3),
                    exclusions=['display_label preserves case by contract'],
                    consumers=['scratch:three-region-callers'],
                    risk='changing normalization changes keys/filters',
                    validation='isolated check_local.py; real deployment would additionally require full consumer regressions',
                    decision='proposed; reconcile with existing utility work before approval')
    print('PASS: local discovery, explicit unknown, shared graph, cycle, contested claim, simulated recovery, independent legacy parity')
    return dict(churn=a, growth=b, failed=failed, plan=dict(version=1, mode='proposed',
                graph=graph, sequence=sequence, unknowns=failed['unknowns']), optimization=proposal)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='new disposable output directory')
    args = parser.parse_args()
    records = check()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        for name, record in records.items():
            (args.out / (name + '.json')).write_text(json.dumps(record, indent=2) + '\n')
