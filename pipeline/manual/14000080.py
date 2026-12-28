#!/usr/bin/env python3
"""MANUAL bespoke: Haight-Bridgwater House (14000080), 502 Peosta, Helena, 1890.
TEXT-ONLY: Photos PDF is the NPS not-yet-digitized placeholder (1 page).
Read S7 in full. Evidence: modest woodframe rectangular house 24ft wide x
42ft deep (7.32x12.80m), concrete wall foundation, wood clapboard, asphalt
hipped roof topped with a gabled peak over majority, gable-roofed kitchen
extension north side, small shed-roofed enclosed entry 8.5x6ft off-centre
west on south facade (2-light storm door flanked by 1/1 fixed windows,
pair of 1/1 windows each side elevation), narrow hipped enclosed back
porch in ell at north end of east elevation (shingled half-walls, ribbons
of 1/1 fixed windows, storm door at south end, 2 concrete steps), hipped
bathroom/laundry addition NW within rectangular footprint, boxed eaves,
single metal stovepipe high on west slope of kitchen roof, shingle awning
at 45deg above each original double-hung window. South-east tall 1/1
window; east 2 evenly spaced 1/1 across hipped bay; west 2 + small bath
window; north kitchen window off-centre west, wide gable returns, louvered
vent near peak, porch pair (casement+fixed), bath window east side.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is an L/triangle 15.7x8.0m in
its axes (u=65.5deg NNE depth, v=WNW width), area 117m2 vs house 94m2,
merging house+garage/yard with front corner cut away. Sculpted evidence
form 7.32x12.80m along footprint axes (front SSW end u=-8.03 incl. entry,
east elevation v- side, west v+); garage (contributing, north, facing
Benton) not modeled in this single-building model. Heights: one story,
eave 3.15, gabled peak 5.55 by S7 form; Overture ML height 4.41/total
6.36 in manifest not used as eave (flagged). Colour inferred pale
clapboard (no photo) - labelled gap.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "14000080", "8f990fb3-1e94-41f3-8054-5dd0283e3ccc"
TH = math.radians(65.5); EU = (math.cos(TH), math.sin(TH)); EV = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, TOP = 3.15, 5.55
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(-0.6, 0); g = B.g
    def rect_walls(u0, u1, v0, v1, h, mat="wall", h0=0.0, off=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, off)
    def strip_rect(u0, u1, v0, v1, h0, h1, mat, off):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.strip(seg[0], seg[1], h0, h1, mat, off)
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-TH)
    def frustum(u0, u1, v0, v1, h0, iu, iv, h1, mat="roof", cap=True):
        a = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        bb = [(u0+iu, v0+iv), (u1-iu, v0+iv), (u1-iu, v1-iv), (u0+iu, v1-iv)]
        for k in range(4):
            B.roof_quad(mat, (T(*a[k]), h0), (T(*a[(k+1) % 4]), h0),
                        (T(*bb[(k+1) % 4]), h1), (T(*bb[k]), h1))
        if cap: box_uv(mat, bb[0][0], bb[2][0], bb[0][1], bb[2][1], h1-0.07, h1)
        return bb
    def awning(seg, t, w, h):
        # 45deg shingle awning above original double-hung window (S7)
        n, L = B.outward(seg[0], seg[1])
        cx = seg[0][0]+(seg[1][0]-seg[0][0])*t; cy = seg[0][1]+(seg[1][1]-seg[0][1])*t
        d = [(seg[1][0]-seg[0][0])/L, (seg[1][1]-seg[0][1])/L]
        for sgn in (-1, 1):
            pass
        p = []
        for du, off, hh in [(-0.55, 0.02, h+0.42), (0.55, 0.02, h+0.42),
                            (0.55, 0.48, h), (-0.55, 0.48, h)]:
            p.append([cx+d[0]*du*w+n[0]*off, hh, -(cy+d[1]*du*w+n[1]*off)])
        g.quad("roof", p[0], p[1], p[2], p[3], u=2, v=1)
    # main rectangular body: u depth (front -6.2 .. rear 4.8), v width +-3.66
    rect_walls(-6.2, 4.8, -3.66, 3.66, EAVE)
    strip_rect(-6.2, 4.8, -3.66, 3.66, 0, 0.42, "trim", 0.07)       # concrete foundation
    strip_rect(-6.2, 4.8, -3.66, 3.66, 2.94, EAVE, "trim", 0.09)    # boxed eaves
    # south hipped bay roof + gabled peak on top
    bb = frustum(-6.55, -0.45, -4.01, 4.01, EAVE, 1.75, 1.75, 4.72)
    # small gable cap (ridge along u) on truncated hip
    u0, u1, v0, v1 = bb[0][0], bb[2][0], bb[0][1], bb[2][1]
    B.roof_quad("roof", (T(u0, v0), 4.72), (T(u1, v0), 4.72), (T(u1, 0), TOP), (T(u0, 0), TOP))
    B.roof_quad("roof", (T(u1, v1), 4.72), (T(u0, v1), 4.72), (T(u0, 0), TOP), (T(u1, 0), TOP))
    for u in (u0, u1):
        g.triangle("wall", P(T(u, v0), 4.72), P(T(u, v1), 4.72), P(T(u, 0), TOP))
    # north kitchen gable roof (ridge along u, centre v=0.5), wide returns
    B.roof_quad("roof", (T(-0.8, -1.55), EAVE), (T(5.15, -1.55), EAVE),
                (T(5.15, 0.5), 4.88), (T(-0.8, 0.5), 4.88))
    B.roof_quad("roof", (T(5.15, 2.55), EAVE), (T(-0.8, 2.55), EAVE),
                (T(-0.8, 0.5), 4.88), (T(5.15, 0.5), 4.88))
    g.triangle("wall", P(T(4.8, -1.2), EAVE), P(T(4.8, 2.2), EAVE), P(T(4.8, 0.5), 4.88))
    box_uv("trim", 4.72, 4.92, -1.35, 2.35, 3.02, EAVE)  # gable return fascia hint
    # low hipped roofs over east porch (v-) and west bath addition (v+), north
    frustum(0.15, 5.05, -3.95, -1.15, 2.92, 0.85, 0.85, 3.62)
    frustum(0.55, 5.05, 2.15, 3.95, 2.98, 0.85, 0.85, 3.66)
    # metal stovepipe high on west slope of kitchen roof
    c = T(3.9, 1.75); g.cylinder("accent", [c[0], 4.05, -c[1]], 0.09, 1.15, segments=10)
    # enclosed entry, off-centre west (v+), 2.59 wide x 1.83 deep, shed roof
    rect_walls(-8.03, -6.2, 0.4, 3.0, 2.62)
    strip_rect(-8.03, -6.2, 0.4, 3.0, 0, 0.35, "trim", 0.06)
    B.roof_quad("roof", (T(-6.05, 0.22), 3.02), (T(-6.05, 3.18), 3.02),
                (T(-8.25, 3.18), 2.62), (T(-8.25, 0.22), 2.62))
    f = S(-8.03, 0.4, -8.03, 3.0)
    def tf(v): return (v-0.4)/2.6
    B.rect(f[0], f[1], tf(1.7), 0.95, 0.18, 2.28, mat="accent", mullions=0)  # storm door
    B.rect(f[0], f[1], tf(0.82), 0.55, 0.95, 2.05, mullions=0)
    B.rect(f[0], f[1], tf(2.58), 0.55, 0.95, 2.05, mullions=0)
    for v, seg in [(0.4, S(-6.2, 0.4, -8.03, 0.4)), (3.0, S(-8.03, 3.0, -6.2, 3.0))]:
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 0.55, 0.95, 2.05, mullions=0)
    box_uv("trim", -8.55, -8.03, 1.05, 2.35, 0, 0.18)
    # south elevation east tall window + awning
    sf = S(-6.2, -3.66, -6.2, 3.66)
    def tsf(v): return (v+3.66)/7.32
    B.rect(sf[0], sf[1], tsf(-2.2), 0.95, 0.85, 2.55, mullions=0); awning(sf, tsf(-2.2), 0.95, 2.62)
    # east elevation (v-): 2 windows hipped bay; porch ribbon + door north
    e = S(-6.2, -3.66, 4.8, -3.66)
    def te(u): return (u+6.2)/11.0
    for u in (-4.8, -2.2):
        B.rect(e[0], e[1], te(u), 0.9, 0.95, 2.5, mullions=0); awning(e, te(u), 0.9, 2.57)
    B.strip(e[0], e[1], 0.42, 1.18, "wall", 0.10)  # shingled porch half-wall (full run, subtle)
    for u in (1.55, 2.65, 3.75):
        B.rect(e[0], e[1], te(u), 0.92, 1.28, 2.42, mullions=0)
    B.rect(e[0], e[1], te(0.35), 0.92, 0.18, 2.3, mat="accent", mullions=0)  # porch storm door
    box_uv("trim", -0.15, 0.85, -4.25, -3.66, 0, 0.2)   # concrete steps
    box_uv("trim", -0.05, 0.75, -4.05, -3.66, 0.2, 0.38)
    # west elevation (v+): 2 windows + small bath window
    w = S(4.8, 3.66, -6.2, 3.66)
    def tw(u): return (4.8-u)/11.0
    for u in (-4.8, -2.2):
        B.rect(w[0], w[1], tw(u), 0.9, 0.95, 2.5, mullions=0); awning(w, tw(u), 0.9, 2.57)
    B.rect(w[0], w[1], tw(3.1), 0.7, 1.35, 2.3, mullions=0)
    # north elevation: kitchen window, vent, porch pair, bath window
    n = S(4.8, 3.66, 4.8, -3.66)
    def tn(v): return (3.66-v)/7.32
    B.rect(n[0], n[1], tn(1.15), 0.9, 0.95, 2.5, mullions=0); awning(n, tn(1.15), 0.9, 2.57)
    B.disc(n[0], n[1], tn(0.5), 0.42, 4.25, mat="accent", ring=True)
    B.rect(n[0], n[1], tn(-1.95), 0.72, 1.28, 2.42, mullions=0)   # casement
    B.rect(n[0], n[1], tn(-2.95), 0.72, 1.28, 2.42, mullions=0)   # fixed
    B.rect(n[0], n[1], tn(3.0), 0.7, 1.35, 2.3, mullions=0)       # bath
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Haight-Bridgwater House", GERS, B,
      [0.93, 0.89, 0.81, 1], [0.44, 0.42, 0.40, 1], [0.22, 0.26, 0.30, 1], EAVE, TOP,
      "Manual bespoke TEXT-ONLY (Photos PDF not digitized) from S7. Clapboard 24x42ft house, hipped roof with gabled peak, gabled kitchen extension north, shed enclosed entry SW, hipped enclosed back porch NE with shingled half-walls/ribbon windows, hipped bath addition NW, boxed eaves, shingle window awnings, stovepipe. Eave 3.15/peak 5.55 by form (Overture ML 4.41/6.36 not used as eave, flagged). Footprint L/triangle merges house+garage/yard; evidence dimensions along footprint axes (major mismatch flagged); garage omitted; colour inferred. No generator, no photo textures.",
      texture="clapboard")
