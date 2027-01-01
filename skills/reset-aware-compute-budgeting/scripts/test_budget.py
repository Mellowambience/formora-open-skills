import unittest
from budget import Pool

class BudgetTests(unittest.TestCase):
    def setUp(self): self.p=Pool("1",1000,1000,True)
    def test_reserve_exact(self): self.assertTrue(self.p.reserve("one",800)); self.assertEqual(self.p.headroom(),0)
    def test_over_budget(self): self.assertFalse(self.p.reserve("one",801))
    def test_shared_total(self): self.assertTrue(self.p.reserve("agent-a",500)); self.assertFalse(self.p.reserve("agent-b",301))
    def test_duplicate_job(self): self.assertTrue(self.p.reserve("one",10)); self.assertFalse(self.p.reserve("one",10))
    def test_unknown(self): self.p.remaining=None; self.assertIsNone(self.p.headroom()); self.assertFalse(self.p.reserve("a",1))
    def test_stale(self): self.p.fresh=False; self.assertFalse(self.p.reserve("a",1))
    def test_invalid_observation(self): self.p.remaining=1001; self.assertIsNone(self.p.headroom())
    def test_small_round_up(self): self.p=Pool("1",7,7,True); self.assertEqual(self.p.headroom(),5)
    def test_below_reserve(self): self.p.remaining=199; self.assertEqual(self.p.headroom(),0)
    def test_evidence_unique(self): self.assertTrue(self.p.receipt("agent-a","r",5,True)); self.assertFalse(self.p.receipt("agent-b","r",5,True))
    def test_unverified_no_credit(self): self.assertFalse(self.p.receipt("a","r",5,False))
    def test_no_credit_as_capacity(self): self.p.receipt("a","r",10,True); self.assertEqual(self.p.headroom(),800)
    def test_reset_preserve_credit(self):
        self.p.receipt("a","r",5,True); self.p.reserve("a",300)
        self.assertTrue(self.p.reset("2",1000,600,True,True)); self.assertEqual(self.p.earned,{"a":5}); self.assertEqual(self.p.headroom(),400)
    def test_reset_no_confirmation(self): self.assertFalse(self.p.reset("2",1000,1000,False,True))
    def test_reset_unreconciled(self): self.assertFalse(self.p.reset("2",1000,1000,True,False))
    def test_same_cycle_no_refill(self): self.assertFalse(self.p.reset("1",1000,1000,True,True))
    def test_invalid_request(self): self.assertFalse(self.p.reserve("a",-1)); self.assertFalse(self.p.reserve("a",True))

if __name__ == "__main__": unittest.main(verbosity=2)
