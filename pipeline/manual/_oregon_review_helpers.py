"""Independent-review primitives (tranche 7 reviewer, separate agent).
Only geometry primitives; which feature, where, and how big is decided
in each bespoke <ref>.py from its nomination Section 7 + photos."""
import math
__all__ = ["cap", "porch_cols", "bay", "turret", "arch_front",
           "belvedere", "monitor", "chimney_at", "gablet", "band2"]

def _earclip(pts):
    # simple ear clipping for a simple polygon (either winding)
    n = len(pts)
    if n < 3: return []
    area = sum(pts[i][0]*pts[(i+1) % n][1] - pts[(i+1) % n][0]*pts[i][1]
               for i in range(n)) / 2
    idx = list(range(n))
    if area < 0: idx.reverse()
    def cross(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    def inside(p, a, b, c):
        return cross(a, b, p) > 1e-9 and cross(b, c, p) > 1e-9 and cross(c, a, p) > 1e-9
    tris = []
    guard = 0
    while len(idx) > 3 and guard < 10000:
        guard += 1
        ear = False
        for k in range(len(idx)):
            i0, i1, i2 = idx[k-1], idx[k], idx[(k+1) % len(idx)]
            a, b, c = pts[i0], pts[i1], pts[i2]
            if cross(a, b, c) <= 1e-9: continue
            if any(inside(pts[j], a, b, c) for j in idx if j not in (i0, i1, i2)):
                continue
            tris.append((a, b, c)); del idx[k]; ear = True; break
        if not ear: break
    if len(idx) == 3:
        tris.append(tuple(pts[j] for j in idx))
    return tris

def cap(b, h, mat="roof", off=0.12):
    """Flat roof deck closing a hollow parapet, triangulated inside the
    actual footprint (concave/U plans keep their courtyard void)."""
    pts = b._offset(off)
    for a, bb, c in _earclip(pts):
        b.tri(mat, b.P(a, h), b.P(bb, h), b.P(c, h))

def band2(b, h0, h, mat="trim", off=0.14):
    b.walls(h, h0, mat, b._offset(off))

def _front(b, edge):
    a, c = b.edges()[edge]; n, L = b.outward(a, c)
    yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    mid = [(a[0]+c[0])/2, (a[1]+c[1])/2]
    return a, c, n, L, yaw, mid

def porch_cols(b, edge, width_frac=0.7, h=3.0, depth=2.0, ncols=4,
               roof_mat="roof", col_mat="trim", rail=True, t_off=0.0):
    a, c, n, L, yaw, mid = _front(b, edge)
    w = L * width_frac
    cx = mid[0] + (c[0]-a[0]) * t_off + n[0] * depth/2
    cy = mid[1] + (c[1]-a[1]) * t_off + n[1] * depth/2
    b.box(roof_mat, cx, cy, h, h+0.22, w, depth+0.3, yaw=yaw)
    b.box("stone", cx, cy, 0, 0.28, w, depth+0.2, yaw=yaw)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    for k in range(ncols):
        t = -w/2 + (w * k/(ncols-1) if ncols > 1 else 0)
        x = cx + d[0]*t + n[0]*(depth/2-0.15)
        y = cy + d[1]*t + n[1]*(depth/2-0.15)
        b.box(col_mat, x, y, 0.28, h, 0.22, 0.22, yaw=yaw)
    if rail:
        rx = cx + n[0]*(depth/2-0.15); ry = cy + n[1]*(depth/2-0.15)
        b.box(col_mat, rx, ry, 0.75, 0.95, w, 0.08, yaw=yaw)

def bay(b, edge, t=0.5, w=2.6, depth=0.9, h0=0.3, h1=5.6, mat="wall"):
    a, c, n, L, yaw, mid = _front(b, edge)
    x = a[0] + (c[0]-a[0])*t + n[0]*depth/2
    y = a[1] + (c[1]-a[1])*t + n[1]*depth/2
    b.box(mat, x, y, h0, h1, w, depth, yaw=yaw)
    gx = x + n[0]*(depth/2+0.04); gy = y + n[1]*(depth/2+0.04)
    b.box("glass", gx, gy, h0+0.7, h1-0.5, w*0.72, 0.1, yaw=yaw)
    b.box("roof", x, y, h1, h1+0.28, w+0.35, depth+0.35, yaw=yaw)

def turret(b, x, y, r=1.7, h=8.0, spire=3.2, n=8, mat="wall"):
    pts = [[x + r*math.cos(2*math.pi*i/n + 0.2),
            y + r*math.sin(2*math.pi*i/n + 0.2)] for i in range(n)]
    b.walls(h, 0, mat, pts)
    # window band near top
    pts2 = [[x + (r+0.06)*math.cos(2*math.pi*i/n + 0.2),
             y + (r+0.06)*math.sin(2*math.pi*i/n + 0.2)] for i in range(n)]
    b.walls(h-0.4, h-2.0, "glass", pts2)
    apex = [x, h+spire, -y]
    for i in range(n):
        b.tri("roof", b.P(pts[i], h), b.P(pts[(i+1) % n], h), apex)

def arch_front(b, edge, t=0.5, w=3.4, h0=0.2, h1=7.5, mat="trim"):
    a, c, n, L, yaw, mid = _front(b, edge)
    x = a[0] + (c[0]-a[0])*t + n[0]*0.22
    y = a[1] + (c[1]-a[1])*t + n[1]*0.22
    b.box(mat, x, y, h0, h1, w, 0.35, yaw=yaw)
    gx = x + n[0]*0.16; gy = y + n[1]*0.16
    b.box("glass", gx, gy, h0+0.3, h1-0.9, w*0.68, 0.14, yaw=yaw)
    # semicircular arch head (fan)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    cen = [gx, h1-0.9, -gy]
    for i in range(8):
        a1 = math.pi*i/8; a2 = math.pi*(i+1)/8
        p1 = [gx + d[0]*math.cos(a1)*w*0.34, h1-0.9 + math.sin(a1)*w*0.34,
              -(gy + d[1]*math.cos(a1)*w*0.34)]
        p2 = [gx + d[0]*math.cos(a2)*w*0.34, h1-0.9 + math.sin(a2)*w*0.34,
              -(gy + d[1]*math.cos(a2)*w*0.34)]
        b.tri("glass", cen, p1, p2)

def belvedere(b, x, y, w=4.5, d=4.5, h0=10.0, h=12.2):
    b.box("wall", x, y, h0, h, w, d)
    b.box("glass", x, y, h0+0.5, h-0.4, w+0.15, d+0.15)
    apex = [x, h+1.6, -y]
    cs = [[x-w/2-0.4, y-d/2-0.4], [x+w/2+0.4, y-d/2-0.4],
          [x+w/2+0.4, y+d/2+0.4], [x-w/2-0.4, y+d/2+0.4]]
    for i in range(4):
        b.tri("roof", b.P(cs[i], h), b.P(cs[(i+1) % 4], h), apex)

def monitor(b, x, y, w=14.0, d=5.0, h0=8.6, h=10.2, yaw=0):
    b.box("glass", x, y, h0, h, w, d, yaw=yaw)
    b.box("roof", x, y, h, h+0.35, w+0.5, d+0.9, yaw=yaw)

def chimney_at(b, x, y, h, mat="brick", s=0.85):
    b.box(mat, x, y, h-2.2, h, s, s)
    b.box("trim", x, y, h-0.25, h, s+0.25, s+0.25)

def gablet(b, edge, t=0.5, w=2.2, h0=5.5, h=8.6):
    """Steep front cross-gable panel with lancet window, on the front edge."""
    a, c, n, L, yaw, mid = _front(b, edge)
    x = a[0] + (c[0]-a[0])*t + n[0]*0.35
    y = a[1] + (c[1]-a[1])*t + n[1]*0.35
    b.box("wall", x, y, h0, h-1.1, w, 0.7, yaw=yaw)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    gx = x + n[0]*0.4; gy = y + n[1]*0.4
    b.box("glass", gx, gy, h0+0.5, h-1.5, 0.55, 0.12, yaw=yaw)
    p = lambda s, hh: [x + d[0]*s + n[0]*0.35, hh, -(y + d[1]*s + n[1]*0.35)]
    b.tri("wall", p(-w/2, h-1.1), p(w/2, h-1.1), p(0, h))
    b.tri("roof", p(-w/2-0.25, h-1.0), p(0, h+0.15),
          [x - n[0]*1.6, h+0.15, -(y - n[1]*1.6)])
    b.tri("roof", p(0, h+0.15), p(w/2+0.25, h-1.0),
          [x - n[0]*1.6, h+0.15, -(y - n[1]*1.6)])
