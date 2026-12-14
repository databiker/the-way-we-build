"""Run python3 -m unittest discover -s lessons/context-engineering-02"""
from dataclasses import replace
import unittest

from replay import RECORDS, decide, run, trace


class MigrationTest(unittest.TestCase):
    def test_one_change_at_a_time(self):
        a, b, c, d, e = map(run, 'ABCDE')
        self.assertEqual([r['proposal'] for r in (a, b, c, d, e)],
                         ['ask', 'ask', 'propose reuse of SalesLines', 'coordinate R8 with Service', 'ask'])
        self.assertEqual([r['name'] for r in a['returned']], ['Orders'])
        self.assertEqual(b['returned'], c['returned'])
        self.assertEqual(d['returned'], e['returned'])
        self.assertEqual(c['request']['candidates'], c['returned'])
        self.assertTrue(all('grain' not in r for r in b['request']['candidates']))

    def test_missing_source(self):
        request = run('C')['request']
        del request['candidates'][1]['source']
        self.assertEqual(decide(request), 'ask')

    def test_owner_required_and_no_guess_between_matches(self):
        for entries in [(), RECORDS[:1], RECORDS + (replace(RECORDS[1], name='NewLines'),),
                        [replace(RECORDS[1], owner='')], [replace(RECORDS[1], status='retired')]]:
            request = trace('X', 'orders', 'area', True, entries)['request']
            self.assertEqual(decide(request), 'ask')
