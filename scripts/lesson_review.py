"""Connect the K-Dense matrix and Anthropic grader to the existing lesson checkpoint."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys

from reader_review import Trial, criteria

VALIDATOR = (Path(__file__).resolve().parents[1] / '.github/skills/create-lesson'
             / 'references/peer-review/scripts/validate_claim_evidence.py')


def required_text(value):
    return isinstance(value, str) and bool(value.strip())


def verify_grades(tests, grades):
    expected = list(criteria(tests).values())
    rows = grades['expectations']
    if sorted(row['text'] for row in rows) != sorted(expected):
        raise ValueError('Grades do not match the reserved expectations')
    for row in rows:
        if not required_text(row['evidence']) or type(row['passed']) is not bool:
            raise ValueError('Missing evidence or verdict for ' + row['text'])
    passed = sum(row['passed'] for row in rows)
    total = len(rows)
    summary = grades['summary']
    if (summary['passed'], summary['failed'], summary['total']) != (passed, total - passed, total):
        raise ValueError('Grading summary disagrees with the individual results')
    rate = summary['pass_rate']
    if type(rate) not in (float, int) or not math.isclose(rate, passed / total, abs_tol=0.005):
        raise ValueError('Incorrect grading pass rate')
    return passed, total


def review_inputs(root, folder, *, recording=False):
    reviews = root / 'reviews'
    inputs = {name: reviews / name for name in
              ('README.md', 'claims.csv', 'evals.json', 'application.md')}
    # A replay keeps its old grading file for comparison. Never require two
    # different grading formats from a new trial.
    diagnosis = reviews / 'diagnosis.json'
    if recording and not diagnosis.is_file():
        raise ValueError('Complete the independent reader diagnosis before recording review')
    if diagnosis.is_file():
        inputs['diagnosis.json'] = diagnosis
    if (reviews / 'grading.json').is_file() or not diagnosis.is_file():
        inputs['grading.json'] = reviews / 'grading.json'
    inputs['lesson-review.json'] = folder / 'illustrated-lesson/lesson-review.json'
    fingerprints = {}
    for name, path in inputs.items():
        data = path.read_bytes()
        if not data.strip():
            raise ValueError('Empty review file ' + str(path))
        fingerprints[name] = hashlib.sha256(data).hexdigest()
    # The upstream CLI can return success for a well-formed matrix with gaps.
    process = subprocess.run([sys.executable, str(VALIDATOR), str(inputs['claims.csv'])],
                             capture_output=True, text=True)
    if process.returncode:
        raise ValueError('Invalid claim matrix: ' + (process.stderr or process.stdout).strip())
    report = json.loads(process.stdout)
    if not report['claim_count'] or report['status'] != 'VALID_NO_RECORDED_GAPS':
        raise ValueError('Revisit the evidence for ' + str(report['claim_ids_requiring_resolution']))
    for warning in report['warnings']:
        print('Claim review warning:', warning, file=sys.stderr)
    print(f"{report['claim_count']} claims mapped.")
    if 'grading.json' in inputs:
        grades = json.loads(inputs['grading.json'].read_text())
        passed, total = verify_grades(json.loads(inputs['evals.json'].read_text()), grades)
        print(f'Historical binary review {passed}/{total}.')
    if 'diagnosis.json' in inputs:
        trial = Trial(root, folder)
        trial.report(trial.check())
    return fingerprints
