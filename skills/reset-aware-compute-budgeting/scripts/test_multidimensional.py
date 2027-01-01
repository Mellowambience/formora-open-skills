import unittest
from budget import Pool
from multidimensional import Allocator,compare_efficiency

def record(tokens,accepted=True,complete=True):return {"tokens":tokens,"accepted":accepted,"coverage_complete":complete}
class Tests(unittest.TestCase):
    def setUp(self):
        self.a=Allocator({"input_tpm":Pool("minute",1000,1000,True),
                          "requests_day":Pool("day",10,10,True)})
    def test_all_dimensions(self):self.assertTrue(self.a.reserve("q",{"input_tpm":500,"requests_day":2}))
    def test_request_gate(self):
        self.assertFalse(self.a.reserve("q",{"input_tpm":1,"requests_day":9}))
        self.assertFalse(self.a.dimensions["input_tpm"].reserved)
    def test_token_gate(self):self.assertFalse(self.a.reserve("q",{"input_tpm":801,"requests_day":1}))
    def test_missing_dimension(self):self.assertFalse(self.a.reserve("q",{"input_tpm":1}))
    def test_unknown_dimension(self):
        self.a.dimensions["requests_day"].remaining=None
        self.assertFalse(self.a.reserve("q",{"input_tpm":1,"requests_day":1}))
    def test_duplicate_job(self):
        self.assertTrue(self.a.reserve("q",{"input_tpm":1,"requests_day":1}))
        self.assertFalse(self.a.reserve("q",{"input_tpm":1,"requests_day":1}))
    def test_alias(self):
        self.a.dimensions["requests_day"]=self.a.dimensions["input_tpm"]
        self.assertFalse(self.a.reserve("q",{"input_tpm":1,"requests_day":1}))
    def test_independent_reset(self):
        self.assertTrue(self.a.reserve("q",{"input_tpm":500,"requests_day":7}))
        self.a.dimensions["input_tpm"].reset("next minute",1000,1000,True,True)
        self.assertFalse(self.a.reserve("r",{"input_tpm":1,"requests_day":2}))
    def test_better(self):
        self.assertEqual(compare_efficiency({"a":record(1000)},{"a":record(500)})["verdict"],"CANDIDATE")
    def test_quality(self):
        self.assertEqual(compare_efficiency({"a":record(1000)},{"a":record(500,False)})["verdict"],"HOLD")
    def test_failed_attempt_cost(self):
        self.assertEqual(compare_efficiency({"a":record(1000)},{"a":record(1100)})["verdict"],"KEEP_BASELINE")
    def test_missing_usage(self):
        self.assertEqual(compare_efficiency({"a":record(1000)},{"a":record(None)})["verdict"],"HOLD")
    def test_coverage(self):
        self.assertEqual(compare_efficiency({"a":record(1000)},{"a":record(500,complete=False)})["verdict"],"HOLD")
    def test_cohort(self):
        self.assertEqual(compare_efficiency({"a":record(1000)},{"b":record(500)})["verdict"],"HOLD")
if __name__=="__main__":unittest.main(verbosity=2)
