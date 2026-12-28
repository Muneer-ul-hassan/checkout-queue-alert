"""Checkout queue alert core: zone counting + threshold alert logic."""
def point_in_polygon(x, y, poly):
    inside = False; n = len(poly); j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi):
            inside = not inside
        j = i
    return inside

def count_in_zone(boxes, zone_frac, frame_w, frame_h):
    poly = [(x * frame_w, y * frame_h) for x, y in zone_frac]
    return sum(1 for b in boxes if point_in_polygon((b[0]+b[2])/2, (b[1]+b[3])/2, poly))

def queue_status(count, threshold=5):
    return "OPEN_ANOTHER_TILL" if count > threshold else "QUEUE_OK"
