#!/usr/bin/env python3
"""MANUAL bespoke: Daniels County Courthouse (95000535), Scobey, ex-Commercial Hotel.
Read S7 + Photos pp.1,3,5 (captions 2,4,6: front faces east, south side p.1,
north side p.3, back/west p.5).
Evidence: 2.5-story wood frame; long gable-roofed mass = south half, flat-roofed
2-story north half (stucco, roofline steps down to rear, abuts neighbour north);
clapboard false front masking irregular massing, original paired attic windows
now offset in south portion; full-width open 2-story porch, square columns,
square rails/sign panels 2nd story (lettering omitted), hipped porch roof;
1927 front windows large square, divided vertically, transoms, banded either
side of off-centre-north entrance (single door in filled double doorway,
2-part transom); upper 1/1 double-hung front+north; south wall regular single
windows both stories; rear west paired/single windows, 2nd-story rear door with
wooden fire stairs, paneled single-light door in gable end; wood shingle gable;
1-story south-rear appendage + 1954 gabled vault at rear SW corner (p.5).
FOOTPRINT FLAG (MAJOR): Overture polygon ~33x26m irregular, merged with
adjoining buildings E/N (1-story neighbours in photos) - far larger than the
courthouse. Model is evidence form ~16m front (5 porch bays) x 20m deep,
front aligned to footprint east edge direction, inset west; rest left empty.
Heights: false front 9.0m, gable ridge 9.4m, eave 6.4m by photo proportion
(2 tall stories + attic false front); Overture ML 5.88m rejected as too low.
Local: u north along east front, v west inward. Facade plane v=2.2 (porch front v=0).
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
 {'gersId':'06fbd80c-76b6-4e78-a6da-a09af08095a3','version':4,
  'outline':[[-105.4205837,48.7907495],[-105.4206002,48.7907945],[-105.4203848,48.7908288],[-105.4204338,48.7909624],[-105.4207709,48.7909088],[-105.4207598,48.7908787],[-105.4208384,48.7908662],[-105.420806,48.7907777],[-105.4207375,48.7907886],[-105.4207155,48.7907285],[-105.4205837,48.7907495]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95000535", "06fbd80c-76b6-4e78-a6da-a09af08095a3"
EU = (-0.24, 0.97); EV = (-0.97, -0.24); ORIGIN = (11.5, 2.0)  # porch-front centre
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, FALSE, RIDGE = 6.4, 9.0, 9.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 11))
    yaw = math.atan2(-EU[1], EU[0])
    def ubox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=yaw)
    # main masses: south gabled half u[-8,0], north flat half u[0,8], depth v[2.2,20]
    # front wall (behind porch) full width to false-front top
    f = S(-8, 2.2, 8, 2.2); B.wall(f[0], f[1], FALSE, "wall")
    B.strip(f[0], f[1], FALSE - 0.35, FALSE, "trim", 0.12)          # false-front cap cornice
    B.strip(f[0], f[1], 0, 0.5, "trim", 0.06)
    # south wall, north wall (stucco upper; same wall mat), rear walls
    s = S(-8, 2.2, -8, 20); B.wall(s[0], s[1], EAVE, "wall")
    n = S(8, 20, 8, 2.2); B.wall(n[0], n[1], 7.0, "wall")
    r_s = S(-8, 20, 0, 20); B.wall(r_s[0], r_s[1], EAVE, "wall")    # rear gable end below
    r_n = S(0, 20, 8, 20); B.wall(r_n[0], r_n[1], 6.2, "wall")      # north roof steps down rear
    mid = S(0, 2.2, 0, 20)                                          # party line step face above north roof
    B.wall(mid[0], mid[1], RIDGE - 0.6, "wall", 6.9, 0)
    # south gable roof: ridge u=-4, v 1.9..20.3 ; gable triangles front(rear of false front)/rear
    B.roof_quad("roof", (T(-8.3, 2.5), EAVE), (T(-8.3, 20.3), EAVE), (T(-4, 20.3), RIDGE), (T(-4, 2.5), RIDGE))
    B.roof_quad("roof", (T(-4, 2.5), RIDGE), (T(-4, 20.3), RIDGE), (T(0.3, 20.3), EAVE), (T(0.3, 2.5), EAVE))
    g.triangle("wall", P(T(-8, 20), EAVE), P(T(0, 20), EAVE), P(T(-4, 20), RIDGE))
    # north flat roof, stepping down toward rear (two slabs)
    for v0, v1, h in [(2.2, 11, 7.0), (11, 20, 6.2)]:
        a, bb, c, d = T(0, v0), T(8, v0), T(8, v1), T(0, v1)
        g.quad("roof", P(a, h), P(bb, h), P(c, h), P(d, h), u=3, v=3, normal=[0, 1, 0])
        B.strip(S(8, v0, 8, v1)[0], S(8, v0, 8, v1)[1], h - 0.25, h, "trim", 0.1)
    ubox(-4, 6, 0.7, 0.7, RIDGE - 0.8, RIDGE + 0.7, "trim")         # chimney on ridge
    # --- 2-story full-width porch, v[0,2.2], 5 bays, square columns
    for i in range(6):
        u = -8 + i * 3.2; c = T(u, 0.15)
        B.column(c[0], c[1], 0, 6.15, r=0.14, mat="trim", square=True)
    # porch floors / beams
    ubox(0, 1.1, 16.4, 2.5, 3.05, 3.25, "trim")
    ubox(0, 1.1, 16.4, 2.6, 0, 0.18, "trim")  # porch ground deck
    ubox(0, 0.15, 16.4, 0.35, 6.0, 6.25, "trim")
    ubox(0, 0.15, 16.4, 0.35, 3.05, 3.3, "trim")
    # upper sign/rail panels between columns (blank, no lettering)
    pf = S(-8, 0, 8, 0)
    for i in range(5):
        B.rect(pf[0], pf[1], (i + 0.5) / 5, 2.7, 3.45, 4.55, mat="trim", trim=False, mullions=0)
        B.rect(pf[0], pf[1], (i + 0.5) / 5, 2.3, 3.62, 4.38, mat="wall", trim=False, mullions=0)
    # hipped porch roof sloping up to false front
    B.roof_quad("roof", (T(-8.4, -0.3), 6.25), (T(8.4, -0.3), 6.25), (T(8, 2.4), 7.15), (T(-8, 2.4), 7.15))
    g.triangle("roof", P(T(8.4, -0.3), 6.25), P(T(8, 2.4), 7.15), P(T(8.4, 2.4), 6.25))
    g.triangle("roof", P(T(-8, 2.4), 7.15), P(T(-8.4, -0.3), 6.25), P(T(-8.4, 2.4), 6.25))
    def at(u): return (u + 8) / 16
    # front ground: banded large square windows w/ transoms either side of entrance u=1.6
    for u in (-6.4, -3.6, -0.9, 4.3, 6.7):
        B.rect(f[0], f[1], at(u), 1.9, 0.85, 2.75, mullions=1)
        B.rect(f[0], f[1], at(u), 1.9, 2.82, 3.02, mat="accent", trim=False, mullions=1)
    B.door(f[0], f[1], at(1.6), w=1.15, h0=0.12, h1=2.7, transom=True)
    B.steps(f[0], f[1], at(1.6), w=2.0, top=0.25, n=2)
    # front upper 1/1 double-hung across; attic pair offset south in false front
    for u in (-6.4, -3.2, 0, 3.2, 6.4):
        B.rect(f[0], f[1], at(u), 0.95, 3.85, 5.75, mullions=0)
    for u in (-4.9, -3.7):
        B.rect(f[0], f[1], at(u), 0.85, 7.45, 8.55, mullions=0)
    # south wall regular singles both stories
    for v in (5, 8.5, 12, 15.5, 18.5):
        B.rect(s[0], s[1], (v - 2.2) / 17.8, 0.95, 1.0, 2.8, mullions=0)
        B.rect(s[0], s[1], (v - 2.2) / 17.8, 0.95, 3.9, 5.8, mullions=0)
    B.strip(s[0], s[1], 0, 0.9, "trim", 0.07)                       # stone-ish base seen p.1
    # north wall upper windows (lower abuts neighbour)
    for v in (5.5, 9.5, 13.5, 17.5):
        B.rect(n[0], n[1], (20 - v) / 17.8, 0.95, 3.9, 5.8, mullions=0)
    # rear west: paired/single, 2nd-story door + fire stair, gable door
    for u in (-6.8, -5.6, -1.2):
        B.rect(r_s[0], r_s[1], (u + 8) / 8, 0.9, 1.0, 2.8, mullions=0)
    for u in (-6.2, -1.4):
        B.rect(r_s[0], r_s[1], (u + 8) / 8, 0.9, 3.9, 5.8, mullions=0)
    B.door(r_s[0], r_s[1], 0.55, w=1.0, h0=3.25, h1=5.45, transom=False)
    B.rect(r_s[0], r_s[1], 0.5, 0.9, 6.9, 8.7, mat="accent", mullions=0)  # gable-end door, no access
    for u in (2.0, 4.5, 6.8):
        B.rect(r_n[0], r_n[1], u / 8, 0.95, 1.0, 2.8, mullions=0)
        B.rect(r_n[0], r_n[1], u / 8, 0.95, 3.9, 5.7, mullions=0)
    # wooden fire stair down from rear 2nd-story door (p.5), stepped boxes + rails
    for i in range(10):
        ubox(-3.6 + i * 0.42, 21.1, 0.46, 1.1, 3.05 - i * 0.31, 3.2 - i * 0.31, "trim")
    ubox(-3.9, 21.1, 1.6, 1.2, 3.1, 3.25, "trim")
    ubox(-1.7, 21.65, 4.6, 0.08, 2.2, 2.32, "trim")
    # rear 1-story appendages: south-rear (weathered, p.5 left) + 1954 vault SW (p.5 right, gabled)
    for (u0, u1, v0, v1, h, gabled) in [(-1, 5.5, 20, 24.5, 3.1, False), (-8.5, -3.5, 20, 24, 3.0, True)]:
        for seg in [S(u0, v1, u1, v1), S(u1, v1, u1, v0), S(u0, v0, u0, v1)]:
            B.wall(seg[0], seg[1], h, "wall")
        if gabled:
            um = (u0 + u1) / 2
            B.roof_quad("roof", (T(u0 - 0.25, v0), h), (T(u0 - 0.25, v1 + 0.25), h), (T(um, v1 + 0.25), h + 1.3), (T(um, v0), h + 1.3))
            B.roof_quad("roof", (T(um, v0), h + 1.3), (T(um, v1 + 0.25), h + 1.3), (T(u1 + 0.25, v1 + 0.25), h), (T(u1 + 0.25, v0), h))
            g.triangle("wall", P(T(u0, v1), h), P(T(u1, v1), h), P(T(um, v1), h + 1.3))
        else:
            a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
            g.quad("roof", P(a, h + 0.15), P(bb, h + 0.15), P(c, h + 0.15), P(d, h + 0.15), u=2, v=2, normal=[0, 1, 0])
    B.rect(S(-8.5, 24, -3.5, 24)[0], S(-8.5, 24, -3.5, 24)[1], 0.5, 1.0, 1.1, 2.3, mullions=0)
    B.door(S(-1, 24.5, 5.5, 24.5)[0], S(-1, 24.5, 5.5, 24.5)[1], 0.3, w=1.0, h0=0.1, h1=2.3, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Daniels County Courthouse", GERS, B,
      [0.93, 0.90, 0.84, 1], [0.34, 0.31, 0.28, 1], [0.16, 0.19, 0.22, 1], EAVE, RIDGE,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. White clapboard false front 9.0m, south gable ridge 9.4m/eave 6.4m, north flat-roof stucco half stepping down rear, full-width 2-story porch square columns blank sign panels, attic pair offset south, rear fire stair + appendages. Overture ML height 5.88m rejected (flagged); footprint merged with neighbours, evidence form inset (major mismatch flagged). No generator, no photo textures, no lettering.",
      texture="clapboard")
