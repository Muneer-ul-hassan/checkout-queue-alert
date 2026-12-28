import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from checkout_queue import count_in_zone, queue_status

ZONE = [(0.3, 0.18), (1.0, 0.18), (1.0, 1.0), (0.42, 1.0), (0.3, 0.55)]


class TestCheckoutQueue(unittest.TestCase):
    def test_count(self):
        boxes = [[1500, 300, 1700, 900], [100, 300, 300, 900]]  # one in, one in aisle
        self.assertEqual(count_in_zone(boxes, ZONE, 1920, 1080), 1)

    def test_alert_over_limit(self):
        self.assertEqual(queue_status(9, threshold=5), "OPEN_ANOTHER_TILL")
        self.assertEqual(queue_status(5, threshold=5), "QUEUE_OK")

    def test_empty(self):
        self.assertEqual(count_in_zone([], ZONE, 1920, 1080), 0)


if __name__ == "__main__":
    unittest.main()
