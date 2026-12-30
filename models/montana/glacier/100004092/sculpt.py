#!/usr/bin/env python3
"""MANUAL bespoke: Glacier Park Women's Club (100004092), 1933 CCC log hall.
Read S7 (Text PDF pp.4-6) + photos embedded in Text PDF pp.30-36,41-47
(Photos PDF itself returns a 90px placeholder PNG, not a PDF - labelled).
Evidence: rectangular 32x80ft one-story front-gable saddle-notched log
building, 13 courses, faces WEST onto Hwy 2; full-width hipped open porch
on west facade on four peeled log posts, log rails/balusters at porch N/S
sides, centered six-panel door, paired 1/1 windows N+S of entry, wood
shingles in gable ends, knee bracket at apex; south elevation 4 openings
(3 paired 1/1 + eastern single wide fixed, drop-lap infill), north 4
(3 paired + eastern ribbon of 3), east rear 3 plywood-covered windows +
door on south side + book-drop; concrete foundation; corrugated metal
roof (green in photos) deep eaves/wide fascia.
FOOTPRINT: ML polygon 21.3x11.8m vs text 24.4x9.8m - ML is shorter and
wider (porch+eaves merged, width overstated). Model rooted in footprint:
main log block 9.8m wide (text) x 17.9m, porch 2.9m deep to west edge;
total length 20.8m inside ML length, flagged. Heights: eave 3.5m
(Overture 3.52 kept), gable peak 6.4m (Overture total 6.23, photo pitch).
Local: u east along long axis (footprint -3deg), v north. Origin centroid.
"""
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
 {'gersId':'b16b2007-dfed-4d4e-ab55-78a826ac5690','version':4,
  'outline':[[-113.2177328,48.4428069],[-113.2180149,48.4428156],[-113.2180218,48.4427171],[-113.2177397,48.4427084],[-113.2177328,48.4428069]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004092", "b16b2007-dfed-4d4e-ab55-78a826ac5690"
EU = (0.9986, -0.0523); EV = (0.0523, 0.9986); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
EAVE, PEAK = 3.5, 6.4
UW, UE, VW = -7.5, 10.4, 4.9   # main block west/east u, half width
PU = -10.4                     # porch west edge

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def seg(a, bb, inside):
        B.c = tuple(T(*inside)); return T(*a), T(*bb)
    def wall(a, bb, h, inside, mat="wall", h0=0.0, off=0.0):
        s = seg(a, bb, inside); B.wall(s[0], s[1], h, mat, h0, off)
    def rect(a, bb, t, w, h0, h1, inside, mat="accent", trim=True, mull=1):
        s = seg(a, bb, inside); B.rect(s[0], s[1], t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def boxuv(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    # concrete foundation plinth
    boxuv((UW+UE)/2, 0, UE-UW+0.15, 2*VW+0.15, 0, 0.35, "trim")
    boxuv((PU+UW)/2, 0, UW-PU, 2*VW, 0, 0.18, "wall")  # porch deck slab
    # main log walls (clapboard texture reads as horizontal log courses)
    wall((UW, -VW), (UE, -VW), EAVE, (0, 0))          # south
    wall((UE, VW), (UW, VW), EAVE, (0, 0))            # north
    wall((UW, VW), (UW, -VW), EAVE, (0, 0))           # west (behind porch)
    wall((UE, -VW), (UE, VW), EAVE, (0, 0))           # east rear
    # saddle-notched corner log ends: alternating protruding round-ish blocks
    for (cu, cv) in [(UW, -VW), (UW, VW), (UE, -VW), (UE, VW)]:
        for i in range(13):
            h = 0.35 + i * 0.245
            if i % 2 == 0: boxuv(cu, cv, 0.62, 0.30, h, h+0.22, "wall")
            else: boxuv(cu, cv, 0.30, 0.62, h, h+0.22, "wall")
    # main front-gable roof, ridge E-W, deep eaves; gable ends wood shingle (trim)
    ov = 0.38
    B.roof_quad("roof", (T(UW-ov, -VW-ov), EAVE), (T(UE+ov, -VW-ov), EAVE),
                (T(UE+ov, 0), PEAK), (T(UW-ov, 0), PEAK))
    B.roof_quad("roof", (T(UE+ov, VW+ov), EAVE), (T(UW-ov, VW+ov), EAVE),
                (T(UW-ov, 0), PEAK), (T(UE+ov, 0), PEAK))
    for u in (UW, UE):
        g.triangle("trim", P(T(u, -VW), EAVE), P(T(u, VW), EAVE), P(T(u, 0), PEAK))
    # wide fascia boards along eaves + gable barge
    wall((UW-ov, -VW-ov), (UE+ov, -VW-ov), EAVE+0.02, (0, 0), "trim", EAVE-0.34)
    wall((UE+ov, VW+ov), (UW-ov, VW+ov), EAVE+0.02, (0, 0), "trim", EAVE-0.34)
    # knee bracket at west apex
    boxuv(UW-0.35, 0, 0.75, 0.14, PEAK-0.85, PEAK-0.55, "trim")
    boxuv(UW-0.12, 0, 0.14, 0.14, PEAK-1.25, PEAK-0.55, "trim")
    # ---- hipped open porch across west facade ----
    pe, pt = 2.62, 3.45  # porch eave / top against wall
    # hip roof: west slope + N/S hip slopes, top edge at main west wall
    B.roof_quad("roof", (T(PU-0.25, -VW-0.3), pe), (T(PU-0.25, VW+0.3), pe),
                (T(UW+0.1, VW-0.9), pt), (T(UW+0.1, -VW+0.9), pt))
    g.triangle("roof", P(T(PU-0.25, -VW-0.3), pe), P(T(UW+0.1, -VW+0.9), pt),
               P(T(UW+0.1, -VW-0.3), pe))
    g.triangle("roof", P(T(PU-0.25, VW+0.3), pe), P(T(UW+0.1, VW+0.3), pe),
               P(T(UW+0.1, VW-0.9), pt))
    # fascia on porch west edge
    wall((PU-0.25, VW+0.3), (PU-0.25, -VW-0.3), pe+0.02, (0, 0), "trim", pe-0.30)
    # four peeled log posts
    for v in (-4.35, -1.45, 1.45, 4.35):
        c = T(PU+0.25, v); g.cylinder("wall", [c[0], 0.15, -c[1]], 0.14, pe-0.3, segments=10)
    # log rails + balusters at porch north and south sides
    for v in (-VW+0.15, VW-0.15):
        boxuv((PU+UW)/2, v, UW-PU-0.3, 0.09, 0.95, 1.05, "wall")
        boxuv((PU+UW)/2, v, UW-PU-0.3, 0.09, 0.45, 0.53, "wall")
        for i in range(7):
            boxuv(PU+0.55+i*0.36, v, 0.07, 0.07, 0.18, 0.95, "wall")
    # ---- fenestration ----
    # west front: centered door, paired windows N and S of entry
    wf = ((UW, VW), (UW, -VW)); ins = (0, 0)
    s = seg(wf[0], wf[1], ins); B.door(s[0], s[1], 0.5, w=1.05, h0=0.18, h1=2.35, transom=False)
    for t in (0.22, 0.78):  # paired 1/1 each side
        rect(wf[0], wf[1], t, 1.7, 1.05, 2.45, ins, mull=1)
    # south: 4 openings, westernmost 3 paired, eastern single wide fixed
    sf = ((UW, -VW), (UE, -VW))
    for t in (0.16, 0.40, 0.64):
        rect(sf[0], sf[1], t, 1.7, 1.05, 2.45, ins, mull=1)
    rect(sf[0], sf[1], 0.88, 1.9, 1.25, 2.35, ins, mull=0)
    # north: 4 openings, westernmost 3 paired, eastern ribbon of 3
    nf = ((UE, VW), (UW, VW))
    for t in (0.84, 0.60, 0.36):  # t from east end; west 3 paired
        rect(nf[0], nf[1], t, 1.7, 1.05, 2.45, ins, mull=1)
    rect(nf[0], nf[1], 0.12, 2.6, 1.05, 2.45, ins, mull=2)
    # east rear: 3 plywood-covered windows (trim panels) + door south side
    ef = ((UE, -VW), (UE, VW))
    for t in (0.30, 0.52, 0.78):
        rect(ef[0], ef[1], t, 1.0, 1.15, 2.45, ins, mat="trim", trim=False, mull=0)
    # book-drop slot in north covered window
    rect(ef[0], ef[1], 0.78, 0.55, 1.55, 1.68, ins, mat="accent", trim=False, mull=0)
    s = seg(ef[0], ef[1], ins); B.door(s[0], s[1], 0.12, w=1.0, h0=0.18, h1=2.35, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Glacier Park Women's Club", GERS, B,
      [0.42, 0.30, 0.20, 1], [0.16, 0.38, 0.30, 1], [0.13, 0.20, 0.16, 1],
      EAVE, PEAK,
      "Manual bespoke from S7 + Text-PDF photos pp.30-36,41-47 viewed (Photos PDF is placeholder PNG). "
      "32ft-wide saddle-notched log block (13 courses, corner log ends), front gable w/ shingle gable ends + knee bracket, "
      "full-width hipped porch on 4 peeled log posts w/ side log rails, green corrugated metal roofs, paired 1/1 windows per S7 counts, "
      "plywood-covered east windows + book drop. Eave 3.5m (Overture 3.52), peak 6.4m. ML footprint 21.3x11.8 vs text 24.4x9.8m: "
      "model 20.8m long x 9.8m wide rooted in footprint, mismatch flagged. No generator, no photo textures.",
      texture="clapboard")
