import unittest
from core import TokenBucketLimiter

class TestRateLimiter(unittest.TestCase):
    def test_burst_and_refill(self):
        rl = TokenBucketLimiter(capacity=2, refill_per_sec=2.0)
        self.assertTrue(rl.allow("k", now=0.0)["allowed"])
        self.assertTrue(rl.allow("k", now=0.0)["allowed"])
        denied = rl.allow("k", now=0.0)
        self.assertFalse(denied["allowed"])
        self.assertGreater(denied["retry_after_sec"], 0)
        self.assertTrue(rl.allow("k", now=1.0)["allowed"])

if __name__ == "__main__":
    unittest.main()
