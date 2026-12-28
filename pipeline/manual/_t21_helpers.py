"""Primitives for tranche-21 bespoke scripts; form decisions in each <ref>.py.
Only geometry primitives, in the pattern of _t10_helpers/_oregon_review_helpers."""
import math
from _oregon_tranche1_helpers import band, prism, cone, rect, dormer

def _fg(b, front):
    a, c = b.edges()[front]; n, L = b.outward(a, c)
    return a, c, n, L, math.atan2(c[1]-a[1], c[0]-a[0])

def gambrel_roof(b, eave, ridge):
    """Two-pitch gambrel over footprint bbox along principal axis."""
    ax = b._axis(); perp = [-ax[1], ax[0]]
    proj = [(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
    pp = [(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
    lo, hi, plo, phi = min(proj)-0.35, max(proj)+0.35, min(pp)-0.35, max(pp)+0.35
    mid = eave + (ridge-eave)*0.55; inset = (phi-plo)*0.22
    def P(u, v, z): return [b.cx+ax[0]*u+perp[0]*v, z, -(b.cy+ax[1]*u+perp[1]*v)]
    for sgn, v0 in [(-1, plo), (1, phi)]:
        v1 = v0 - sgn*inset
        b.quad("roof", P(lo, v0, eave), P(hi, v0, eave), P(hi, v1, mid), P(lo, v1, mid))
        b.quad("roof", P(lo, v1, mid), P(hi, v1, mid), P(hi, 0, ridge), P(lo, 0, ridge))
    for u in (lo+0.35, hi-0.35):
        b.tri("wall", P(u, plo+0.35, eave), P(u, phi-0.35, eave), P(u, 0, ridge))

def saltbox_roof(b, eave, ridge):
    """Asymmetric gable: short steep front slope, long rear slope (lean-to)."""
    ax = b._axis(); perp = [-ax[1], ax[0]]
    proj = [(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
    pp = [(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
    lo, hi, plo, phi = min(proj)-0.3, max(proj)+0.3, min(pp)-0.3, max(pp)+0.3
    vr = plo + (phi-plo)*0.32
    def P(u, v, z): return [b.cx+ax[0]*u+perp[0]*v, z, -(b.cy+ax[1]*u+perp[1]*v)]
    b.quad("roof", P(lo, plo, eave), P(hi, plo, eave), P(hi, vr, ridge), P(lo, vr, ridge))
    b.quad("roof", P(lo, vr, ridge), P(hi, vr, ridge), P(hi, phi, eave-1.6), P(lo, phi, eave-1.6))
    for u in (lo+0.3, hi-0.3):
        b.tri("wall", P(u, plo+0.3, eave), P(u, phi-0.3, eave-1.6), P(u, vr, ridge))

def halftimber_front(b, front, h0, h1, studs=7):
    a, c, n, L, yaw = _fg(b, front)
    for hh in (h0, h1-0.28):
        x = (a[0]+c[0])/2 + n[0]*0.13; y = (a[1]+c[1])/2 + n[1]*0.13
        b.box("accent", x, y, hh, hh+0.28, L*0.96, 0.12, yaw=yaw)
    for k in range(studs):
        t = (k+0.5)/studs
        x = a[0]+(c[0]-a[0])*t + n[0]*0.13; y = a[1]+(c[1]-a[1])*t + n[1]*0.13
        b.box("accent", x, y, h0, h1, 0.22, 0.12, yaw=yaw)

def mission_parapet(b, front, eave, peak):
    """Stepped/curved Mission parapet panel on front edge + corner piers."""
    a, c, n, L, yaw = _fg(b, front)
    for t, w, h in [(0.5, 0.34, peak), (0.22, 0.2, eave+0.9), (0.78, 0.2, eave+0.9),
                    (0.04, 0.09, eave+1.3), (0.96, 0.09, eave+1.3)]:
        x = a[0]+(c[0]-a[0])*t + n[0]*0.18; y = a[1]+(c[1]-a[1])*t + n[1]*0.18
        b.box("wall", x, y, eave-0.4, h, L*w, 0.36, yaw=yaw)
    x = (a[0]+c[0])/2 + n[0]*0.42; y = (a[1]+c[1])/2 + n[1]*0.42
    b.box("glass", x, y, peak-1.15, peak-0.45, 0.8, 0.14, yaw=yaw)  # round-ish attic light

def false_front(b, front, eave, peak):
    a, c, n, L, yaw = _fg(b, front)
    x = (a[0]+c[0])/2 + n[0]*0.16; y = (a[1]+c[1])/2 + n[1]*0.16
    b.box("wall", x, y, eave-0.3, peak-0.9, L*0.98, 0.32, yaw=yaw)
    b.box("trim", x+n[0]*0.05, y+n[1]*0.05, peak-0.95, peak-0.65, L*0.9, 0.4, yaw=yaw)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    cen = [x+n[0]*0.2, peak-0.65, -(y+n[1]*0.2)]
    for sgn in (-1, 1):
        p = [x+d[0]*sgn*L*0.44+n[0]*0.2, peak-0.65, -(y+d[1]*sgn*L*0.44+n[1]*0.2)]
        b.tri("wall", cen, p, [x+n[0]*0.2, peak, -(y+n[1]*0.2)])

def cupola_lookout(b, eave, total):
    """D-6 cupola: catwalk deck+rail at eave, glazed cupola, hip cap."""
    band(b, eave-0.12, eave+0.05, "accent", 0.55)
    for i, (a, c) in enumerate(b.edges()):
        n, L = b.outward(a, c); yaw = math.atan2(c[1]-a[1], c[0]-a[0])
        x = (a[0]+c[0])/2 + n[0]*0.5; y = (a[1]+c[1])/2 + n[1]*0.5
        b.box("accent", x, y, eave+0.75, eave+0.88, L+0.9, 0.09, yaw=yaw)
    b.box("glass", b.cx, b.cy, eave+0.35, total-0.85, 1.95, 1.95)
    b.box("wall", b.cx, b.cy, eave, eave+0.4, 2.15, 2.15)
    cs = rect(b.cx, b.cy, 2.7, 2.7); apex = [b.cx, total, -b.cy]
    for i in range(4):
        b.tri("roof", b.P(cs[i], total-0.85), b.P(cs[(i+1) % 4], total-0.85), apex)

def corner_turrets(b, front, h, size=1.7):
    """Square castellated turrets at both front corners (Druhot)."""
    a, c, n, L, yaw = _fg(b, front)
    for pt in (a, c):
        x, y = pt[0]-n[0]*0.3, pt[1]-n[1]*0.3
        b.box("wall", x, y, 0, h, size, size, yaw=yaw)
        b.box("trim", x, y, h, h+0.45, size+0.35, size+0.35, yaw=yaw)
        b.box("glass", x+n[0]*(size/2+0.05), y+n[1]*(size/2+0.05), h-2.6, h-1.1, 0.6, 0.12, yaw=yaw)

def water_tower(b, front, h=13.7):
    """Truncated battered water tower at a front corner (Bybee, ~45ft)."""
    a, c, n, L, yaw = _fg(b, front)
    x, y = c[0]-n[0]*2.2, c[1]-n[1]*2.2
    for i in range(5):
        s = 5.2 - i*0.55
        b.box("wall", x, y, i*h/5, (i+1)*h/5, s, s, yaw=yaw)
    cs = rect(x, y, 3.6, 3.6, yaw); apex = [x, h+1.7, -y]
    for i in range(4):
        b.tri("roof", b.P(cs[i], h), b.P(cs[(i+1) % 4], h), apex)

def piazza(b, front, h=5.6):
    """Two-storey front piazza: posts, upper deck+rail, shed roof (Floed)."""
    a, c, n, L, yaw = _fg(b, front)
    for lvl, hh in [(0, h/2), (1, h)]:
        mid = [(a[0]+c[0])/2+n[0]*1.05, (a[1]+c[1])/2+n[1]*1.05]
        b.box("roof" if lvl else "stone", mid[0], mid[1], hh-0.22, hh, L*0.92, 2.3, yaw=yaw)
        for k in range(5):
            t = 0.06+0.88*k/4
            x = a[0]+(c[0]-a[0])*t+n[0]*2.0; y = a[1]+(c[1]-a[1])*t+n[1]*2.0
            b.box("trim", x, y, hh-h/2, hh-0.22, 0.2, 0.2)
        rx = mid[0]+n[0]*1.05; ry = mid[1]+n[1]*1.05
        b.box("trim", rx, ry, hh-h/2+0.75, hh-h/2+0.92, L*0.88, 0.08, yaw=yaw)

def arched_porch(b, front, h=3.4, w_frac=0.3):
    a, c, n, L, yaw = _fg(b, front)
    x = (a[0]+c[0])/2 + n[0]*0.85; y = (a[1]+c[1])/2 + n[1]*0.85
    b.box("wall", x, y, 0, h, L*w_frac, 1.7, yaw=yaw)
    b.box("door", x+n[0]*0.9, y+n[1]*0.9, 0.1, h-0.8, 1.15, 0.14, yaw=yaw)
    b.box("wall", x, y, h, h+0.55, L*w_frac*0.55, 1.85, yaw=yaw)  # stepped parapet

def twin_gables(b, front, eave, peak):
    """Twin front gablets over bays (Abraham duplex)."""
    from _oregon_review_helpers import gablet
    gablet(b, front, t=0.26, w=3.0, h0=eave-0.6, h=peak)
    gablet(b, front, t=0.74, w=3.0, h0=eave-0.6, h=peak)

def tile_fringe(b, eave):
    band(b, eave-0.55, eave+0.15, "accent", 0.38)  # red tile fringe over flat roof

def solarium(b, front, h=3.4):
    """Segmental-arched glazed solarium wing on front-right (Bosworth)."""
    a, c, n, L, yaw = _fg(b, front)
    x = a[0]+(c[0]-a[0])*0.82 + n[0]*1.5; y = a[1]+(c[1]-a[1])*0.82 + n[1]*1.5
    b.box("wall", x, y, 0, h, 4.6, 3.1, yaw=yaw)
    b.box("glass", x+n[0]*1.62, y+n[1]*1.62, 0.7, h-0.55, 3.9, 0.14, yaw=yaw)
    cs = rect(x, y, 5.0, 3.5, yaw); apex = [x, h+1.15, -y]
    for i in range(4):
        b.tri("roof", b.P(cs[i], h), b.P(cs[(i+1) % 4], h), apex)
