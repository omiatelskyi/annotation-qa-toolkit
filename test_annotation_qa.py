import unittest, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from annotation_qa import validate_records, cohens_kappa, class_balance, agreement_report, near_duplicates, leakage_check, jaccard
class TestQA(unittest.TestCase):
    def test_valid_records(self):
        r=validate_records([{"id":"1","text":"x","label":"failure"}], {"failure","normal"})
        self.assertTrue(r["valid"])
    def test_duplicate_and_bad_label(self):
        r=validate_records([{"id":"1","text":"x","label":"bad"},{"id":"1","text":"y","label":"failure"}], {"failure"})
        self.assertEqual(len(r["problems"]), 2)
    def test_kappa_perfect(self): self.assertEqual(cohens_kappa(["a","b","a"],["a","b","a"]), 1.0)
    def test_kappa_known(self):
        k=cohens_kappa(["failure","normal","failure"],["failure","normal","normal"])
        self.assertGreater(k, 0.0); self.assertLess(k, 0.6)
    def test_balance(self):
        b=class_balance([{"label":"a"},{"label":"a"},{"label":"b"}])
        self.assertEqual(b["a"]["count"], 2)
if __name__=="__main__": unittest.main()

class TestQAAdvanced(unittest.TestCase):
    def test_near_duplicates(self):
        recs=[{"id":"1","text":"pump failed at night"},{"id":"2","text":"pump failed at night"},{"id":"3","text":"valve ok"}]
        self.assertEqual(len(near_duplicates(recs)),1)
    def test_leakage(self):
        self.assertEqual(leakage_check([{"id":"t1","text":"same"}],[{"id":"s1","text":"same"}]), ["s1"])
    def test_jaccard(self): self.assertEqual(jaccard("a b c","a b c"), 1.0)
