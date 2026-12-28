# AI Checkout Queue Alert

Camera-only checkout queue monitoring for supermarket and retail managers.
Person detection (YOLOv8l) counts shoppers inside a defined checkout-zone
polygon on the existing CCTV feed and raises an "OPEN ANOTHER TILL" alert
when the queue passes the manager's limit — before customers walk out.

## Buyer and problem
- **Buyer:** supermarket / retail chain managers and store operations teams (UK first).
- **Problem:** queues build up at the tills while staff are elsewhere. By the
  time a manager notices, customers are already leaving. The CCTV camera is
  already there; extra queue sensors cost money per lane.

## Demo result (verified, 28 Dec 2026 reel)
- 12-second reel, horizontal full-frame footage (no crop/zoom), all text
  inside the safe zone.
- **9 shoppers** counted in the checkout queue area, alert limit **5** —
  alert: "OPEN ANOTHER TILL".
- Excluded from the count: the cashier, a partial head behind the till, a
  man in the next lane, and background shoppers at other checkouts.
- Count frame-checked by hand against the numbered badges on screen; the
  dashboard number always equals the visible numbered boxes.
- Footage was supplied by the project owner for this demo; it is not
  bundled in this repo.

## Run (pull and run)
Core zone-counting + threshold logic has no heavy dependencies:

```bash
python3 demo/count_demo.py
python3 -m unittest discover -s tests -v
```

For live detection on your own camera footage, install the detector stack
(`pip install -r requirements.txt`), run YOLOv8l person detection
(`classes=[0]`), pass each frame's person boxes to
`count_in_zone(boxes, zone, frame_w, frame_h)` from
`src/checkout_queue/__init__.py`, and call `queue_status(count, threshold=5)`.

## Honest limits
- The checkout zone is a polygon calibrated per camera; a new camera angle
  needs the zone redrawn before counts mean anything.
- People fully hidden behind other shoppers or shelving are not counted;
  the count is people visible in the zone, not a perfect headcount.
- This counts people in a zone — it does not measure wait time, till speed
  or basket value, and it is not a POS or staff-scheduling system. The alert
  tells the manager to look; the staffing decision stays human.
- Demo footage is a supplied clip, not a live store feed; a real pilot needs
  validation on the store's own camera.
