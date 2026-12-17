import unittest
from main import bensin
class T(unittest.TestCase):
    def test_bensin(self): self.assertEqual(bensin(100,20,10000),(5.0,50000.0))
if __name__=="__main__": unittest.main()
