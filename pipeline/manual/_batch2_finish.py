"""Shared finish step for batch-2 bespoke scripts (metadata only;
all geometry decisions live in each <ref>.py)."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from footprint_builder import record, ROOT

def finish(b, *, eave, total, height_source, gaps, mismatch, quotes, photo_pages,
           iterations=2, review_notes=""):
    gers = record(b.ref)["gers"]
    stats = b.write(ROOT / "models/montana/by-gers" / gers / "model.gltf")
    print(b.ref, gers, stats)
    return stats

def panels(b, edge_idx, count, h0, h1, w=0.9, mat="glass", arch=False, door_at=None):
    """Trim-backed opening panels as thin boxes on a footprint edge (renders
    cleanly vs fan-triangulated openings; counts/heights set per building)."""
    a, c = b.edges()[edge_idx]; n, L = b.outward(a, c)
    yaw = math.atan2(c[1] - a[1], c[0] - a[0])
    for k in range(count):
        t = (k + 1) / (count + 1)
        x, y = a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t
        m = "door" if door_at is not None and k == door_at else mat
        hh0 = 0.05 if m == "door" else h0
        b.box("trim", x + n[0] * 0.05, y + n[1] * 0.05, hh0 - 0.09, h1 + 0.09,
              w + 0.22, 0.14, yaw=yaw)
        b.box(m, x + n[0] * 0.10, y + n[1] * 0.10, hh0, h1, w, 0.14, yaw=yaw)
        if arch:
            b.box("trim", x + n[0] * 0.08, y + n[1] * 0.08, h1, h1 + 0.28,
                  w * 0.72, 0.16, yaw=yaw)

def gable_prism(b, eave, ridge, axis="y", over=0.35):
    """Planar gable roof over footprint bbox (builder fan roof twists on long plans)."""
    xs = [p[0] for p in b.pts]; ys = [p[1] for p in b.pts]
    x0, x1, y0, y1 = min(xs) - over, max(xs) + over, min(ys) - over, max(ys) + over
    if axis == "y":  # ridge N-S
        cx = (min(xs) + max(xs)) / 2
        b.quad("roof", [x0, eave, -y0], [x0, eave, -y1], [cx, ridge, -y1], [cx, ridge, -y0])
        b.quad("roof", [x1, eave, -y1], [x1, eave, -y0], [cx, ridge, -y0], [cx, ridge, -y1])
        for y in (y0 + over, y1 - over):
            b.tri("wall", [x0 + over, eave, -y], [x1 - over, eave, -y], [cx, ridge, -y])
    else:
        cy = (min(ys) + max(ys)) / 2
        b.quad("roof", [x0, eave, -y0], [x1, eave, -y0], [x1, ridge, -cy], [x0, ridge, -cy])
        b.quad("roof", [x1, eave, -y1], [x0, eave, -y1], [x0, ridge, -cy], [x1, ridge, -cy])
        for x in (x0 + over, x1 - over):
            b.tri("wall", [x, eave, -y0 - over], [x, eave, -y1 + over], [x, ridge, -cy])

def hip_roof_bbox(b, eave, ridge, over=0.4, ridge_frac=0.45):
    xs = [p[0] for p in b.pts]; ys = [p[1] for p in b.pts]
    x0, x1, y0, y1 = min(xs) - over, max(xs) + over, min(ys) - over, max(ys) + over
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if (x1 - x0) >= (y1 - y0):
        r = [(cx - (x1 - x0) * ridge_frac / 2, cy), (cx + (x1 - x0) * ridge_frac / 2, cy)]
    else:
        r = [(cx, cy - (y1 - y0) * ridge_frac / 2), (cx, cy + (y1 - y0) * ridge_frac / 2)]
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        a, c = corners[i], corners[(i + 1) % 4]
        def near(p): return min(r, key=lambda q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)
        ra, rc = near(a), near(c)
        if ra is rc:
            b.tri("roof", [a[0], eave, -a[1]], [c[0], eave, -c[1]], [ra[0], ridge, -ra[1]])
        else:
            b.quad("roof", [a[0], eave, -a[1]], [c[0], eave, -c[1]],
                   [rc[0], ridge, -rc[1]], [ra[0], ridge, -ra[1]])
