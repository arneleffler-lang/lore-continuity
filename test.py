import unittest
from lore import plan, guarded_call, handoff

class Tests(unittest.TestCase):
    def test_numeric(self):
        self.assertEqual(plan(10400,12000,3000)["remaining"],1600)
        for value in (True, "1", -1, 0.1, None):
            with self.assertRaises(ValueError):
                plan(value,100,10)
    def test_policy(self):
        called = []
        with self.assertRaises(RuntimeError):
            guarded_call(10,20,11,lambda:called.append(1))
        self.assertFalse(called)
        self.assertEqual(guarded_call(10,20,10,lambda:"ok"), "ok")
        self.assertIn("10 tokens remaining",handoff("one","two","three",plan(10,20,15)))

if __name__ == "__main__":
    unittest.main()
