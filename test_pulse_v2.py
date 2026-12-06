import tempfile
import unittest
from pathlib import Path
from pulse_history import append_result, read_history
from pulse_service import monitor, healthy

class PulseTests(unittest.TestCase):
    def test_disk(self):
        self.assertTrue(healthy(monitor({"disks":["."],"disk_threshold":100})))
        self.assertFalse(healthy(monitor({"disks":["/nonexistent/pulse"]})))
    def test_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"history.jsonl"
            self.assertEqual(read_history(path),[])
            append_result(path,[{"ok":True}])
            self.assertEqual(len(read_history(path)),1)
