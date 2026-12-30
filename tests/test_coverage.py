import os, unittest
from coverage import load, summarise

class TestCoverage(unittest.TestCase):
    def setUp(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data", "mapping.csv")
        self.rows = load(path)
    def test_mapping_not_empty(self):
        self.assertGreaterEqual(len(self.rows), 10)
    def test_every_row_mapped(self):
        for row in self.rows:
            self.assertTrue(row["nist_csf_2_0"].strip())
            self.assertTrue(row["dora"].strip())
    def test_summary_counts(self):
        s = summarise(self.rows)
        self.assertEqual(s["mapped_controls"], len(self.rows))
        self.assertEqual(s["with_dora"], len(self.rows))

if __name__ == "__main__":
    unittest.main()
