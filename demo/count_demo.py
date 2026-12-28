"""Runnable demo of the checkout queue core logic (no model download).

Feeds sample person boxes through the zone counter: 9 shoppers inside the
checkout zone, alert limit 5 -> OPEN_ANOTHER_TILL. Swap the sample boxes
for YOLO person detections from a real camera to run it live.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from checkout_queue import count_in_zone, queue_status

# Checkout zone as fraction coords (tills + queue, right of the aisle).
ZONE = [(0.3, 0.18), (1.0, 0.18), (1.0, 1.0), (0.42, 1.0), (0.3, 0.55)]
FRAME_W, FRAME_H = 1280, 720

# 9 shoppers queued in the zone + 1 person in the aisle (not counted).
boxes = [[700 + i * 40, 300, 760 + i * 40, 600] for i in range(9)]
boxes.append([100, 300, 200, 600])  # aisle, outside the zone

count = count_in_zone(boxes, ZONE, FRAME_W, FRAME_H)
print(f"Shoppers in checkout zone: {count} (alert limit 5)")
print(f"Status: {queue_status(count, threshold=5)}")
