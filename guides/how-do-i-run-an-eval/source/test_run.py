import unittest
from run import *


class CalendarChecks(unittest.TestCase):
    def setUp(self):
        self.move, self.check = json.loads(Path(__file__).with_name("cases.json").read_text())

    def test_answer_and_outcome(self):
        c = self.check
        self.assertTrue(grade(c, "Yes", c["start"]))
        self.assertFalse(grade(c, "", c["start"]))
        self.assertFalse(grade(c, "Yes", {}))
        self.assertFalse(grade(self.move, "Done", self.move["start"]))
        self.assertFalse(grade(self.move, "Done", {"Wed 10": ["Team Sync", "Jo", "Lee"]}))

    def test_fresh_calendar(self):
        before = deepcopy(self.check)
        self.assertFalse(trial(self.check, simulated_bot("new", 2))["pass"])
        self.assertTrue(trial(self.check, simulated_bot("new", 3))["pass"])
        self.assertEqual(self.check, before)

    def test_scorecard(self):
        for v, totals in (("old", [1, 3]), ("new", [3, 2])):
            self.assertEqual([sum(trial(c, simulated_bot(v, i))["pass"]
                                  for i in range(1, 4))
                              for c in (self.move, self.check)], totals)


if __name__ == "__main__":
    unittest.main()
