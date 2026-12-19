import unittest
from simulate import TRACE, simulate


class QueueTests(unittest.TestCase):
    def test_event_order(self):
        self.assertEqual([r["backlog"] for r in simulate([6, 0, 3])], [2, 0, 0])

    def test_conservation(self):
        for cap in (1, 4, 9):
            for bound in (None, 0, 3, 16):
                total = 0
                for row in simulate(TRACE, cap, bound):
                    total += row["offered"] - row["served"] - row["rejected"]
                    self.assertEqual(total, row["backlog"])
                    self.assertTrue(0 <= row["served"] <= cap)
                    if bound is not None:
                        self.assertLessEqual(total, max(0, bound - cap))

    def test_zero_limit(self):
        self.assertEqual(simulate([9], limit=0)[0]["rejected"], 9)

    def test_invalid_input(self):
        for args in [([-1],), ([1.1],), ([1], 0), ([1], 4, -1)]:
            with self.assertRaises(ValueError):
                simulate(*args)

    def test_trace_drains(self):
        for bound in (16, None):
            self.assertEqual(simulate(TRACE, limit=bound)[-1]["backlog"], 0)
