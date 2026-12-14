"""Regression tests for one-stage article production and evidence of scope."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import article_flow as flow
from test_article_research import research_fixture


class ArticleTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / 'sample'
        self.write('questions.md', f'## [#396]({flow.REPO}396) What is a harness?\n'
                                   f'## [#431]({flow.REPO}431) When does more room help?')
        for stage in flow.STAGES:
            self.write(stage + '/README.md', 'Questions · #396 #431\nEvidence')
        research_fixture(self.root)
        self.write('writing/README.md', 'Change the tools.\n<!-- example -->\nRead June.\n'
                                        '<!-- /example -->\nCompare two budgets.')
        self.coverage = [dict(issue=396, status='answered', quote='Change the tools.', reason='Control'),
                         dict(issue=431, status='answered', quote='Compare two budgets.', reason='Limit')]
        self.write('technical-review/coverage.json', json.dumps(self.coverage))
        self.write('illustration/diagram.svg', '<svg/>')
        self.write('reader-evaluation/answers.md', 'Reader words')
        self.findings = {key: dict(result='demonstrated', quote='Reader words', reason='Trace')
                         for key in ('explanation', 'decision', 'changed_fact')}
        self.write('reader-evaluation/findings.json', json.dumps(self.findings))

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def status(self):
        return flow.inspect(self.root, flow.records(self.root))

    def submit(self, stage):
        flow.change(self.root, 'submit', stage, issue=100 + flow.STAGES.index(stage))

    def approve(self, stage):
        flow.change(self.root, 'accept', stage, reviewed=flow.records(self.root)[-1]['revision'])

    def test_stops_until_explicit_decision(self):
        self.submit('research')
        self.assertIn('Awaiting review', self.status()[1])
        with self.assertRaises(ValueError):
            self.submit('synthesis')
        with self.assertRaises(ValueError):
            self.submit('research')
        with self.assertRaises(ValueError):
            flow.change(self.root, 'accept', 'research', reviewed='wrong')
        self.approve('research')
        self.assertEqual(self.status()[0], 'synthesis')
        self.assertEqual(len(flow.records(self.root)), 1)

    def test_edited_input_stops_validation(self):
        self.submit('research')
        self.write('questions.md', (self.root / 'questions.md').read_text() + '\nDifferent scope')
        with self.assertRaisesRegex(ValueError, 'Original questions changed'):
            self.approve('research')
        with self.assertRaisesRegex(ValueError, 'Original questions changed'):
            flow.change(self.root, 'rework', 'research')

    def test_changed_evidence_invalidates_later_work(self):
        self.submit('research')
        self.approve('research')
        self.submit('synthesis')
        self.write('research/trace.txt', 'New evidence')
        with self.assertRaisesRegex(ValueError, 'Rework research'):
            self.approve('synthesis')
        flow.change(self.root, 'rework', 'research')
        self.assertEqual(self.status()[0], 'research')
        self.assertTrue((self.root / 'synthesis/README.md').exists())
        self.submit('research')
        self.assertEqual(len(flow.records(self.root)), 1)

    def test_site_validation_allows_stop_and_rejects_stale_review(self):
        self.submit('research')
        flow.check_articles(self.root.parent)
        self.write('research/trace.txt', 'edited')
        with self.assertRaisesRegex(ValueError, 'Rework research'):
            flow.check_articles(self.root.parent)

    def test_question_references_alone_cannot_submit_research(self):
        (self.root / 'research/gemini/run.json').unlink()
        with self.assertRaisesRegex(ValueError, 'Missing gemini'):
            self.submit('research')
        self.assertFalse(flow.records(self.root))

    def test_missing_question(self):
        self.write('research/README.md', 'Questions · #431')
        with self.assertRaisesRegex(ValueError, '396'):
            self.submit('research')

    def test_coverage_cannot_drop_issue_or_cite_example(self):
        for rows in [self.coverage[:1], [self.coverage[0]] * 2,
                     [dict(self.coverage[0], quote='Read June.'), self.coverage[1]]]:
            self.write('technical-review/coverage.json', json.dumps(rows))
            with self.assertRaises(ValueError):
                flow.revision(self.root, 'technical-review')

    def test_named_deferral(self):
        self.coverage[0] = dict(issue=396, status='deferred', reason='Provider-specific')
        self.write('technical-review/coverage.json', json.dumps(self.coverage))
        with self.assertRaisesRegex(ValueError, 'follow-up'):
            flow.revision(self.root, 'technical-review')
        self.coverage[0]['destination'] = '#555'
        self.write('technical-review/coverage.json', json.dumps(self.coverage))
        flow.revision(self.root, 'technical-review')

    def test_example_removal(self):
        self.assertEqual(flow.plain('a\n<!-- example -->\nb\n<!-- /example -->\nc'), 'a\nc')
        for text in ['<!-- example -->', '<!-- /example -->', '<!-- example -->\n<!-- example -->']:
            with self.assertRaises(ValueError):
                flow.plain(text)

    def test_reader_must_support_each_judgment(self):
        self.findings['decision']['quote'] = 'unrecorded'
        self.write('reader-evaluation/findings.json', json.dumps(self.findings))
        with self.assertRaisesRegex(ValueError, 'decision'):
            flow.revision(self.root, 'reader-evaluation')
        self.findings['decision'] = dict(result='untested', reason='No opportunity')
        self.write('reader-evaluation/findings.json', json.dumps(self.findings))
        flow.revision(self.root, 'reader-evaluation')

    def test_full_cycle_and_late_rework(self):
        for stage in flow.STAGES:
            self.submit(stage)
            self.approve(stage)
        self.assertIsNone(self.status()[0])
        self.write('illustration/diagram.svg', '<svg>changed</svg>')
        with self.assertRaisesRegex(ValueError, 'Rework illustration'):
            self.status()
        flow.change(self.root, 'rework', 'illustration')
        self.assertEqual(self.status()[0], 'illustration')
        self.assertEqual(len(flow.records(self.root)), 4)


if __name__ == '__main__':
    unittest.main()
