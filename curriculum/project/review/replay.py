"""Reproduce the contrasting reviews in memory. Start with untouched starter files."""
from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab import CASES, check, candidates
from starter import handlers
from solution import handlers as reviewed


def compare():
    base = {name: getattr(handlers, name) for name, _, _ in CASES}
    shared = dict(new_ticket=reviewed.new_ticket, edit_ticket=reviewed.edit_ticket)
    variants = [
        ('Starting revision', {}, [0, 1, 2]),
        ('Only create changed', {'new_ticket': reviewed.new_ticket}, [1]),
        ('Every string changed', dict(shared, shipping_label=reviewed.new_ticket), [4]),
        ('Reviewed patch', {name: getattr(reviewed, name) for name in base}, []),
    ]
    for description, changes, expected in variants:
        candidate = SimpleNamespace(**{**base, **changes})
        failed = [i for i, case in enumerate(CASES) if check(candidate, [case])]
        if failed != expected:
            raise ValueError(f'{description} failed cases {failed}. Use an untouched starter.')
        smoke = check(candidate, [('new_ticket', ' Lost bag ', 'Lost bag')])
        if smoke:
            raise ValueError(smoke)
        print(f'{description} · smoke 1/1 · full {len(CASES)-len(failed)}/{len(CASES)}')
        for index in failed:
            print('  ', *check(candidate, [CASES[index]]))
    changed = list(CASES)
    changed[1] = ('edit_ticket', '  Lost\u00a0bag ', 'Lost bag')
    if (check(reviewed, changed) or reviewed.new_ticket(' Lost\u00a0bag ') != 'Lost bag'
            or reviewed.shipping_label(' Lost\u00a0bag ') != 'Lost\u00a0bag'):
        raise ValueError('The independent whitespace probe failed')
    print('Reviewer probe · nonbreaking space preserved only on shipping labels')
    if len(candidates()) != 2:
        raise ValueError('Expected two groups in the untouched starter')


if __name__ == '__main__':
    compare()
