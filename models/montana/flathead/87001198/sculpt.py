#!/usr/bin/env python3
"""MANUAL bespoke: Keith, Harry C., House (87001198), Kalispell, 538 5th Ave E.
Read S7 + Photos pp.1,3 (p.5 interior; captions 2,4,6). Evidence: 2.5-story
Colonial Revival, frame+brick veneer 2 stories, coursed shingles on gambrel
ends, cut-stone foundation, cross gambrel wide returning eaves, enclosed
soffits, dentilated frieze, 3 brick chimneys (1 large corbeled), rounded SE
corner bay, half-hexagonal 2-story bays N+S, oriel w/ curved base in east
gambrel end above balcony entrance/main entrance, Doric-column porch+balcony
across entire east front wrapping NE corner to porte-cochere on north,
spindled balustrades, 1/1 windows, 12/1 + 12-light in gambrel ends, curved
glass in rounded bay.
Footprint (OSM, 19.9x16.6m local, axes u=east10deg v=north100deg) includes
east porch + NE porte-cochere: main block u[-10.4,6.8] v[-6.7,4.6], porch
east to u=9.35, porte-cochere north to v=8.97 for u>-2.26; NW notch is
real (no porch). Interpretation flagged in REVIEW. Eave 6.6m (Overture ML
6.65), gambrel top 11.2m (manifest total 11.36)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'3861d0d2-424e-4fd9-bf94-25afde219ac6','version':2,
  'outline':[[-114.304717,48.194497],[-114.30487,48.194479],[-114.304861,48.194447],[-114.304971,48.194434],[-114.304939,48.194318],[-114.304677,48.194349],[-114.304717,48.194497]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001198", "3861d0d2-424e-4fd9-bf94-25afde219ac6"
A = math.radians(10); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, TOP = 6.6, 11.2
U0, U1, V0, V1 = -10.4, 6.8, -6.7, 4.6   # main block
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"east": S(U1, V0, U1, V1), "north": S(U1, V1, U0, V1),
             "west": S(U0, V1, U0, V0), "south": S(U0, V0, U1, V0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.07)          # cut-stone foundation
        B.strip(seg[0], seg[1], 3.45, 3.62, "trim", 0.05)      # floor band
        B.strip(seg[0], seg[1], 6.05, 6.6, "trim", 0.16)       # dentilated frieze/eave
        # dentils
        n = int(math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]) / 0.65)
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.16, 6.12, 6.42, mat="trim", trim=False, mullions=0)
    def at_u(u): return (u-U0)/(U1-U0)
    def at_v(v): return (v-V0)/(V1-V0)
    # windows: south (photo p.1: regular 1/1 both floors, bay centre)
    s = faces["south"]
    for u in (-8.8, -6.2, 1.8, 4.4):
        B.rect(s[0], s[1], at_u(u), 1.05, 1.15, 3.05, mullions=0)
        B.rect(s[0], s[1], at_u(u), 1.05, 4.0, 5.85, mullions=0)
    # north (behind porte-cochere partly)
    nseg = faces["north"]
    for u in (-8.8, -6.0, 3.6, 5.6):
        B.rect(nseg[0], nseg[1], 1-at_u(u), 1.05, 1.15, 3.05, mullions=0)
        B.rect(nseg[0], nseg[1], 1-at_u(u), 1.05, 4.0, 5.85, mullions=0)
    # west rear
    w = faces["west"]
    for v in (-4.5, -1.0, 2.5):
        B.rect(w[0], w[1], 1-at_v(v), 1.05, 1.15, 3.05, mullions=0)
        B.rect(w[0], w[1], 1-at_v(v), 1.05, 4.0, 5.85, mullions=0)
    # east front behind porch: main door centre, windows flanking, balcony door above
    e = faces["east"]
    B.door(e[0], e[1], at_v(-1.05), w=1.5, h0=0.65, h1=3.1, double=True, transom=True)
    B.door(e[0], e[1], at_v(-1.05), w=1.4, h0=3.75, h1=5.9, double=True, transom=False)
    for v in (-5.2, -3.4, 1.4, 3.4):
        B.rect(e[0], e[1], at_v(v), 1.15, 1.15, 3.05, mullions=0)
        B.rect(e[0], e[1], at_v(v), 1.15, 4.0, 5.85, mullions=0)
    # half-hexagonal 2-story bays N & S (3 facets each, windows each facet)
    def hexbay(cu, side):  # side -1 south, +1 north
        vwall = V0 if side < 0 else V1; vtip = vwall + side*0.95
        poly = [(cu-1.9, vwall), (cu-1.15, vtip), (cu+1.15, vtip), (cu+1.9, vwall)]
        for (a1, b1), (a2, b2) in zip(poly, poly[1:]):
            seg = S(a1, b1, a2, b2)
            B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.06)
            B.strip(seg[0], seg[1], 6.05, 6.6, "trim", 0.14)
            B.rect(seg[0], seg[1], 0.5, 0.95, 1.2, 3.0, mullions=0)
            B.rect(seg[0], seg[1], 0.5, 0.95, 4.05, 5.8, mullions=0)
    hexbay(-1.8, -1); hexbay(-1.8, 1)
    # rounded SE corner bay: cylinder segment approximated by full cylinder
    c = T(U1-0.4, V0+0.4)
    g.cylinder("wall", [c[0], 0, -c[1]], 1.55, EAVE, segments=14)
    for ang in (-70, -35, 0):
        aa = A + math.radians(ang)
        px, py = c[0]+1.58*math.cos(aa), c[1]+1.58*math.sin(aa)
        seg = ([px-0.5*math.sin(aa), py+0.5*math.cos(aa)], [px+0.5*math.sin(aa), py-0.5*math.cos(aa)])
        B.rect(seg[0], seg[1], 0.5, 0.85, 1.2, 3.0, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.85, 4.05, 5.8, mullions=0)
    # ---- cross gambrel roof: two intersecting gambrel prisms ----
    def gambrel_prism(axis, lo, hi, cen, half, top):
        prof = [(-half, EAVE), (-half+1.55, 9.65), (-1.9, top), (1.9, top), (half-1.55, 9.65), (half, EAVE)]
        def pt(off, h, along):
            return (T(along, cen+off), h) if axis == "u" else (T(cen+off, along), h)
        for (o0, h0), (o1, h1) in zip(prof, prof[1:]):
            a, ha = pt(o0, h0, lo); bb, hb = pt(o1, h1, lo)
            cc, hc = pt(o1, h1, hi); d, hd = pt(o0, h0, hi)
            B.roof_quad("roof", (a, ha), (bb, hb), (cc, hc), (d, hd))
        for along, flip in [(lo, True), (hi, False)]:
            cen_p, _ = pt(0, 8.6, along)
            ring = [pt(o, h, along) for o, h in prof]
            for (p0, h0), (p1, h1) in zip(ring, ring[1:]):
                if flip: g.triangle("accent", P(cen_p, 8.6), P(p1, h1), P(p0, h0))
                else: g.triangle("accent", P(cen_p, 8.6), P(p0, h0), P(p1, h1))
    # main gambrel ridge E-W (east oriel end), cross gambrel ridge N-S narrower wing
    gambrel_prism("u", U0-0.3, U1+0.3, (V0+V1)/2, (V1-V0)/2+0.45, TOP)
    gambrel_prism("v", V0-0.3, V1+0.3, -2.0, 3.95, TOP-0.25)
    # gambrel-end windows: east oriel + 12-light units; south triple (p.1); north pair (p.3)
    # east end wall plane u=U1 (approx, profile inset) - windows as rects on segment
    eseg = S(U1+0.36, V0, U1+0.36, V1)
    for v in (-4.6, 2.6):
        B.rect(eseg[0], eseg[1], at_v(v), 0.95, 7.3, 8.9, mullions=2)
    B.rect(eseg[0], eseg[1], at_v(-1.05), 0.8, 9.9, 10.7, mullions=1)  # attic light
    sseg = S(U0, V0-0.36, U1, V0-0.36)
    for u in (-3.15, -2.0, -0.85):
        B.rect(sseg[0], sseg[1], at_u(u), 0.95, 7.2, 8.9, mullions=2)
    nseg2 = S(U1, V1+0.36, U0, V1+0.36)
    for u in (-2.75, -1.25):
        B.rect(nseg2[0], nseg2[1], 1-at_u(u), 0.95, 7.2, 8.9, mullions=2)
    B.rect(nseg2[0], nseg2[1], 1-at_u(-2.0), 0.75, 9.55, 10.5, mullions=1)
    # oriel window protruding east gambrel, curved base (tapered box stack)
    yaw = math.atan2(-EU[1], EU[0])
    for (du, h0, h1, wid) in [(0.25, 6.95, 7.35, 1.5), (0.5, 7.35, 9.15, 1.9), (0.35, 9.15, 9.5, 2.1)]:
        c = T(U1+du, -1.05); g.box("roof", [c[0], (h0+h1)/2, -c[1]], [0.95, h1-h0, wid], yaw=yaw)
    oseg = S(U1+1.0, -2.0, U1+1.0, -0.1)
    B.rect(oseg[0], oseg[1], 0.5, 1.55, 7.5, 9.0, mullions=2)
    # ---- porch + balcony L: east front and north porte-cochere ----
    def porch_run(seg, cols):
        a, bb = seg
        # deck slabs (ground porch floor + balcony) as strips + roof slab
        B.strip(a, bb, 0.45, 0.68, "trim", 0.0)
        B.strip(a, bb, 3.55, 3.8, "trim", 0.06)     # balcony deck edge / porch ceiling
        B.strip(a, bb, 6.25, 6.62, "roof", 0.10)    # porch roof edge
        for t in cols:
            px = a[0]+(bb[0]-a[0])*t; py = a[1]+(bb[1]-a[1])*t
            B.column(px, py, 0.68, 3.55, r=0.14)     # Doric columns
            B.column(px, py, 3.8, 6.25, r=0.11)
        # spindled balustrades both levels: rails + spindles
        for h0 in (0.68, 3.8):
            B.strip(a, bb, h0+0.78, h0+0.92, "trim", 0.02)
            B.strip(a, bb, h0+0.08, h0+0.2, "trim", 0.02)
            L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = int(L/0.5)
            for i in range(n):
                B.rect(a, bb, (i+0.5)/n, 0.055, h0+0.2, h0+0.78, mat="trim", trim=False, mullions=0)
    # east porch outer edge u=9.35, v V0..8.9 (wraps NE corner)
    porch_run(S(9.35, V0, 9.35, 8.9), [i/7 for i in range(8)])
    # north porte-cochere outer edge v=8.9, u -2.26..9.35 (open drive-through: no ground balustrade visually approximated by run)
    porch_run(S(9.35, 8.9, -2.26, 8.9), [i/6 for i in range(7)])
    # porch decks (horizontal slabs)
    def slab(u0, v0, u1, v1, h):
        a, bb, cc, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("trim", P(a, h), P(bb, h), P(cc, h), P(d, h), u=4, v=2, normal=[0, 1, 0])
    for h in (0.68, 3.8):
        slab(U1, V0, 9.45, 9.0, h); slab(-2.26, V1, 9.45, 9.0, h)
    def slab_r(u0, v0, u1, v1, h):
        a, bb, cc, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("roof", P(a, h), P(bb, h), P(cc, h), P(d, h), u=4, v=2, normal=[0, 1, 0])
    slab_r(U1, V0, 9.45, 9.0, 6.55); slab_r(-2.26, V1, 9.45, 9.0, 6.55)
    B.steps(*S(9.35, -2.0, 9.35, -0.1), 0.5, w=2.0, top=0.68, n=3)
    # chimneys: one large corbeled + two smaller
    for (u, v, wdt, h1) in [(-5.5, -1.0, 1.15, 12.3), (2.5, -1.0, 0.75, 11.9), (-1.8, 2.8, 0.75, 11.7)]:
        c = T(u, v); g.box("wall", [c[0], (8.5+h1)/2, -c[1]], [wdt, h1-8.5, wdt], yaw=yaw)
        c2 = T(u, v); g.box("wall", [c2[0], h1-0.18, -c2[1]], [wdt+0.28, 0.36, wdt+0.28], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Keith, Harry C., House", GERS, B,
      [0.52, 0.30, 0.24, 1], [0.30, 0.27, 0.25, 1], [0.24, 0.21, 0.19, 1], EAVE, TOP,
      "Manual bespoke from S7+Photos pp.1,3 viewed (p.5 interior). Brick veneer 2 stories, shingled cross-gambrel ends, dentil frieze, half-hex N/S bays, rounded SE bay, east oriel, Doric porch+balcony east wrapping to north porte-cochere, 3 chimneys. Footprint includes porch/porte-cochere; main-block split interpreted (flagged). Eave 6.6 Overture ML, top 11.2. No generator, no photo textures.",
      texture="brick")
