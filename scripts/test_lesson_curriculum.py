"""Exercise both an independent source inventory and the lesson checkpoint order."""
from contextlib import redirect_stdout
import csv
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import lesson_curriculum as curriculum
import lesson_flow as flow


class MappingTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        with patch('sys.argv', ['lesson_flow.py', str(self.root), 'init', '--target', 'W2']):
            flow.main()
        self.manifest = json.loads((self.root / 'flow.json').read_text())
        for stage, paths in self.manifest.items():
            for name in paths:
                path = self.root / name
                path.parent.mkdir(exist_ok=True)
                if stage == 'brief':
                    path.write_text(path.read_text() + 'The case isolates a lookup error before the next handoff.')
                elif stage == 'question':
                    target = flow.book.read_map()['W2']
                    path.write_text(target['question'] + '\n' + target['research'])
                else:
                    path.write_text(stage)
        self.goals = [['A', 'documentation', 'Trace a search', 'here', 'needed now'],
                      ['B', 'documentation', 'Verify use', 'later', 'lesson four']]
        self.rows = [['A', 'Trace a search', 'lesson', '2', 'direct', 'trace'],
                     ['B', 'Verify use', '', '2', 'none', 'later']]
        self.cases = [dict(prompt=str(i), prompt_cues=[str(i)], expectations=[str(i)], objective_ids=[['A']])
                      for i in range(3)]
        self.save()
        for stage in ('brief', 'question', 'research', 'synthesis', 'documentation'):
            flow.inspect(self.root, stage)

    def save(self):
        for path, header, data in [(curriculum.RESERVATION[0], curriculum.REQUIREMENTS, self.goals),
                                   (curriculum.AUDIT, curriculum.COVERAGE, self.rows)]:
            with (self.root / path).open('w', newline='') as out:
                writer = csv.writer(out)
                writer.writerow(header.split(','))
                writer.writerows(data)
        flow.write(self.root / 'reviews/evals.json',
                   {'operator': {'target': 'W2', 'expectation': '1'}, 'evals': self.cases})

    def test_reservation_precedes_plan(self):
        self.assertEqual(flow.inspect(self.root)[0], 'curriculum')
        with self.assertRaisesRegex(ValueError, 'Revisit curriculum'):
            flow.inspect(self.root, 'plan')
        flow.inspect(self.root, 'curriculum')
        flow.inspect(self.root, 'plan')
        flow.inspect(self.root, 'lesson')
        flow.inspect(self.root, 'visuals')
        self.assertEqual(flow.inspect(self.root)[0], 'review')
        self.cases[0]['prompt'] = 'Easier task'
        self.save()
        self.assertEqual(flow.inspect(self.root)[0], 'curriculum')
        with self.assertRaisesRegex(ValueError, 'Revisit curriculum'):
            flow.inspect(self.root, 'lesson')

    def test_reserve_only_requested_application_checks(self):
        for cue in (None, [], [''], ['from a different question']):
            self.cases[1]['prompt_cues'] = cue
            self.save()
            with self.assertRaisesRegex(ValueError, 'cue'):
                flow.inspect(self.root, 'curriculum')

    def test_outcome_without_assessment(self):
        self.goals[1][3] = 'here'
        self.save()
        with self.assertRaisesRegex(ValueError, 'Missing assessment for B'):
            flow.inspect(self.root, 'curriculum')

    def test_stale_source(self):
        self.goals[0][1] = 'invented quote'
        self.save()
        with self.assertRaisesRegex(ValueError, 'explanation'):
            flow.inspect(self.root, 'curriculum')

    def test_omission_or_shallow_mention(self):
        flow.inspect(self.root, 'curriculum')
        flow.inspect(self.root, 'plan')
        for level in ('partial', 'indirect', 'none'):
            self.rows[0][4] = level
            self.save()
            with self.assertRaisesRegex(ValueError, 'teaching evidence for A'):
                flow.inspect(self.root, 'lesson')
        self.rows.pop()
        self.save()
        with self.assertRaisesRegex(ValueError, 'every source requirement'):
            flow.inspect(self.root, 'lesson')

    def test_comparison_labels_match_the_source(self):
        earlier = self.root / 'curriculum/baseline.csv'
        earlier.write_bytes((self.root / curriculum.AUDIT).read_bytes())
        self.rows[0][4] = 'partial'
        self.save()
        for baseline, prefix in [(True, 'Earlier draft · direct 1 · partial 0'),
                                 (False, 'Current lesson · direct 0 · partial 1')]:
            output = StringIO()
            with redirect_stdout(output):
                curriculum.report(self.root, baseline)
            self.assertTrue(output.getvalue().splitlines()[-1].startswith(prefix))

    def test_invented_excerpt(self):
        flow.inspect(self.root, 'curriculum')
        flow.inspect(self.root, 'plan')
        self.rows[0][2] = 'nonexistent words'
        self.save()
        with self.assertRaisesRegex(ValueError, 'exact lesson excerpt'):
            flow.inspect(self.root, 'lesson')

    def test_drop_stage(self):
        flow.inspect(self.root, 'curriculum')
        self.manifest.pop('curriculum')
        flow.write(self.root / 'flow.json', self.manifest)
        with self.assertRaisesRegex(ValueError, 'curriculum'):
            flow.inspect(self.root, 'plan')

    def test_malformed_links(self):
        for group in ([], [['B']], [['unknown']], [['A'], ['A']]):
            self.cases[0]['objective_ids'] = group
            self.save()
            with self.assertRaises(ValueError):
                flow.inspect(self.root, 'curriculum')
