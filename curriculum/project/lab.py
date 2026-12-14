"""Small local exercise. No network, repository writes or agent credentials."""
import argparse
import ast
from collections import defaultdict
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'starter/handlers.py'
CASES = [
    ('new_ticket', '  Lost  bag ', 'Lost bag'),
    ('edit_ticket', '  Lost  bag ', 'Lost bag'),
    ('new_ticket', ' Ab-3\n\tURGENT! ', 'Ab-3 URGENT!'),
    ('edit_ticket', ' \n\t ', ''),
    ('shipping_label', '  Lost  bag ', 'Lost  bag'),
    ('refund', 30, True), ('refund', 31, False),
    ('exchange', 30, True), ('exchange', 31, False),
]


def candidates():
    """Repeat the guide's structural comparison on single-argument functions."""
    groups = defaultdict(list)
    for node in ast.parse(SOURCE.read_text(encoding='utf-8')).body:
        if not isinstance(node, ast.FunctionDef) or len(node.args.args) != 1:
            continue
        arg = node.args.args[0].arg
        for name in ast.walk(node):
            if isinstance(name, ast.Name) and name.id == arg:
                name.id = 'parameter'
        groups[tuple(ast.dump(s) for s in node.body)].append(f'{node.name} at {node.lineno}')
    return [matches for matches in groups.values() if len(matches) > 1]


def check(module, cases=CASES):
    failures = []
    for fn, arg, expected in cases:
        result = getattr(module, fn)(arg)
        if type(result) is not type(expected) or result != expected:
            failures.append(f'{fn}({arg!r}) produced {result!r}, expected {expected!r}')
    return failures


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['scan', 'smoke', 'check'])
    action = parser.parse_args().action
    if action == 'scan':
        for matches in candidates():
            print(SOURCE.name, ' | '.join(matches))
    else:
        from starter import handlers
        cases = CASES if action == 'check' else [('new_ticket', ' Lost bag ', 'Lost bag')]
        errors = check(handlers, cases)
        for error in errors:
            print('FAIL', error)
        print(f'{len(cases) - len(errors)}/{len(cases)} checks passed')
        sys.exit(bool(errors))
