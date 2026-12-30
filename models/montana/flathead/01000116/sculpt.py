#!/usr/bin/env python3
"""MANUAL bespoke: Harrison Lake Patrol Cabin (01000116), c.1928, NPS rustic.
Read S7 + site map (14ft x 26ft, porch south, lake 100ft south of front) +
Photos pp.1(view NE: south porch gable + west wall door),3(view SW: north
gable end + east wall window),5/7/9 interiors (Z-brace door, woodstove).
Evidence: single-level square-notched logs w/ pole chinking, dark brown,
log-framed gable roof wood shingles, roofline extends forward (south) over
large front porch running width of structure on massive log posts, exposed
log purlin ends in south gable, vertical-board entry door w/o fenestration
on concrete stoop, two small wood-framed windows, partial concrete
foundation, metal stovepipe chimney near north end. Outhouse/hitchrack not
in listing - not modeled.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon 10.0x14.2m (~142m2) vs site-map
14x26ft = 4.3x7.9m (~34m2): ~2.3x linear oversize, wrong scale. Sculpted at
evidence size centered on footprint centroid, long axis aligned to footprint
(N-S, porch south); polygon left mostly empty. Heights by photo: eave 2.55m
ridge 4.25m; manifest area-default eave 5.0/total 8.74m rejected.
Local: u east, v north; cabin u -2.15..2.15, v -1.55..3.95; porch v -3.95..-1.55."""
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
 {'gersId':'dadd18da-f37f-4792-8d0e-34e6b80a20ba','version':1,
  'outline':[[-113.7558523,48.5272982],[-113.7559876,48.5272949],[-113.7559806,48.5271671],[-113.7558453,48.5271703],[-113.7558523,48.5272982]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "01000116", "dadd18da-f37f-4792-8d0e-34e6b80a20ba"
EU = (0.998, 0.06); EV = (-0.06, 0.998)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 2.55, 4.25
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0, 0)
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    faces = {"south": S(-2.15,-1.55, 2.15,-1.55), "east": S(2.15,-1.55, 2.15,3.95),
             "north": S(2.15,3.95, -2.15,3.95), "west": S(-2.15,3.95, -2.15,-1.55)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.3, "trim", 0.04)  # partial concrete foundation
    # horizontal log courses: protruding half-log strips each course
    for i in range(9):
        h = 0.32 + i*0.26
        for seg in faces.values():
            B.strip(seg[0], seg[1], h, h+0.13, "wall", 0.055)
            B.strip(seg[0], seg[1], h+0.19, h+0.24, "trim", 0.025)  # pole chinking
    # square-notched corner log ends, alternating protrusion
    for i in range(9):
        h = 0.3 + i*0.26
        for (u, v) in ((-2.15,-1.55),(2.15,-1.55),(2.15,3.95),(-2.15,3.95)):
            if i % 2 == 0: lbox("wall", u-0.32, u+0.32, v-0.13, v+0.13, h, h+0.2)
            else:          lbox("wall", u-0.13, u+0.13, v-0.32, v+0.32, h, h+0.2)
    # gable ends N (log) + S (behind porch, log); triangles
    for v in (3.95, -1.55):
        seg = S(-2.15, v, 2.15, v)
        B.poly(seg[0], seg[1], 0.5, 4.3, [(-0.5,EAVE),(0,EAVE+ (RIDGE-EAVE)),(0.5,EAVE)], "wall", 0.0)
        for i in range(4):  # gable log courses
            h = EAVE + 0.25 + i*0.34; w = 4.3*(RIDGE-h)/(RIDGE-EAVE)
            B.poly(seg[0], seg[1], 0.5, w, [(-0.5,h),(0.5,h),(0.5,h+0.12),(-0.5,h+0.12)], "wall", 0.05)
    # gable roof ridge N-S, extended south over porch to v=-4.35, wide eaves
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(sgn*2.55,-4.35),EAVE-0.12), (T(sgn*2.55,4.35),EAVE-0.12),
                    (T(0,4.35),RIDGE), (T(0,-4.35),RIDGE))
    # exposed purlin ends in south porch gable (photo p.1 row of log ends)
    pseg = S(-2.55,-4.35, 2.55,-4.35)
    for u in (-2.0,-1.2,-0.4,0.4,1.2,2.0):
        h = RIDGE - abs(u)/2.55*(RIDGE-EAVE) - 0.28
        B.disc(pseg[0], pseg[1], (u+2.55)/5.1, 0.24, h, "trim", 0.05)
    # ridge log + eave purlins
    lbox("wall", -0.11, 0.11, -4.4, 4.4, RIDGE-0.08, RIDGE+0.05)
    # porch: massive log posts at south corners + centre pair, beam, deck
    for u in (-2.05, 2.05):
        c = T(u, -3.85); B.column(c[0], c[1], 0, EAVE-0.15, r=0.17, mat="wall")
    lbox("wall", -2.3, 2.3, -4.0, -3.7, EAVE-0.42, EAVE-0.14)   # front beam
    lbox("wall", -2.3, 2.3, -4.05, -1.5, 0, 0.14)               # porch deck (dark)
    # door west wall near south (photo p.1), vertical boards, Z-brace, stoop
    wf = faces["west"]
    B.door(wf[0], wf[1], 0.82, w=0.92, h0=0.18, h1=2.08, transom=False)
    B.poly(wf[0], wf[1], 0.82, 0.8, [(-0.5,0.25),(0.5,0.25),(0.5,2.02),(-0.5,2.02)], "wall", 0.095)  # unfenestrated boards over door() panel
    for dt in (-0.045, 0.0, 0.045):  # vertical board seams
        B.rect(wf[0], wf[1], 0.82+dt, 0.05, 0.2, 2.05, mat="wall", trim=False, mullions=0)
    lbox("trim", -2.75, -2.1, -1.35, -0.35, 0, 0.18)            # concrete stoop
    # two small windows: east wall (photo p.3) + south wall under porch
    ef = faces["east"]
    B.rect(ef[0], ef[1], 0.45, 0.72, 1.25, 2.05, mullions=1)
    sf = faces["south"]
    B.rect(sf[0], sf[1], 0.28, 0.72, 1.25, 2.05, mullions=1)
    # metal stovepipe near north end, east of ridge (photos pp.1,3)
    c = T(0.55, 3.1); B.column(c[0], c[1], 3.4, 4.75, r=0.09, mat="accent")
    g.cylinder("accent", [c[0], 4.72, -c[1]], 0.16, 0.1, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Harrison Lake Patrol Cabin", GERS, B,
        [0.34,0.24,0.17,1], [0.38,0.33,0.28,1], [0.14,0.16,0.18,1], EAVE, 4.75,
        "Manual bespoke from S7+site map+Photos pp.1,3,5,7,9 viewed. Square-notched log cabin "
        "14x26ft (4.3x7.9m) incl south porch under extended gable, massive log posts, purlin ends, "
        "west board door, two small windows, metal stovepipe. Eave 2.55m ridge 4.25m by photo. "
        "FOOTPRINT MAJOR MISMATCH: Overture/OSM polygon 10x14.2m is ~2.3x linear oversize vs "
        "site-map dimensions; evidence-size cabin centered on centroid. No generator, no photo textures.",
        texture="clapboard")
