import unittest
from main import disk_health
class Test(unittest.TestCase):
 def test_disk(self):
  self.assertTrue(0<=disk_health()["used_percent"]<=100)
