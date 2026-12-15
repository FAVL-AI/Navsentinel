import math
import unittest
from calibration import ACI, threshold
from smoke import run

class Tests(unittest.TestCase):
    def test_quantile(self):
        self.assertEqual(threshold(list(range(1, 10)), .2), 8)
    def test_extremes(self):
        self.assertEqual(threshold([1, 2], 0), math.inf)
        self.assertEqual(threshold([1, 2], 1), -math.inf)
        self.assertEqual(threshold([1, 2], .1), math.inf)
    def test_update(self):
        a = ACI(.1, .02); a.update(1); self.assertAlmostEqual(a.alpha, .082)
        a.update(0); self.assertAlmostEqual(a.alpha, .084)
    def test_determinism(self):
        self.assertEqual(run(), run())
    def test_miss_bookkeeping(self):
        rows = run()
        self.assertEqual(len(rows), 1500)
        for r in rows:
            self.assertEqual(r['aci_miss'], int(r['score'] > r['aci_threshold']))

if __name__ == '__main__': unittest.main()
