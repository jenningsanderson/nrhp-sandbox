#!/usr/bin/env python3
"""MANUAL bespoke: Big Timber Town Hall (98000125), 1909, Frank Larson.
Read nomination S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: two-story rectangular 30x60ft, front concrete brick (now painted),
remaining walls uncoursed sandstone, flat roof now metal, full-height brick
piers w/ every sixth course recessed (quoin effect), corbeled brick cornice
rising at center to small gable, open square belfry behind w/ hipped flared
roof on built-up corner posts, original bell. Ground floor: projecting sheet
metal cornice, piers dividing four unequal bays, largest bay fire doors w/
four-light transom (now metal overhead door), flanking narrow 1/1 windows w/
flattened arches + stone sills in brick-filled bays corbeled beneath cornice,
last bay entry single door + square transom. Upper: four evenly spaced 1/1
windows (shortened 1950s, infill above) between continuous rusticated stone
sill/lintel, small sheet metal cornice above lintel. Rear upper: two pairs of
windows toward outside walls. 1955 one-story 30x55ft steel post/beam addition
at rear, shed roof built-up asphalt, two overhead garage doors + pedestrian
door to alley. Photos: p.1 c.1915 streetscape looking NE (theater NW, garage
SE are neighbours); p.3 rear looking W over addition roof; p.5 front looking
generally E from McLeod, dark-painted facade, entry at NW(left), narrow
window, overhead fire door centre, narrow window SE(right).
FOOTPRINT: Overture polygon is merged block (35.5x30.7m bbox). Its SE strip
is this building exactly in depth: front SE corner (-7.66,-16.07) + 35.05m
(60ft original + 55ft addition) NE = far NE corner (18.46,6.73). Model is
9.14m (30ft) wide strip along SE edge; NW remainder is neighbours, left
empty. Polygon strip width ~7.9m vs text 30ft=9.14m: text width used, flagged.
Heights by photo proportion: parapet 8.0, centre gable 8.9, belfry roof 11.6
(manifest area-default 5.0/8.85 rejected as too low for 2 tall stories+belfry).
Local: u SE->NW across facade, v SW->NE depth. Origin front SE corner.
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
 {'gersId':'e9aac07f-3c44-462f-8045-1abf1d09c29c','version':1,
  'outline':[[-109.9536064,45.8340398],[-109.9538782,45.8338584],[-109.9537574,45.8337624],[-109.9534206,45.8339687],[-109.9534822,45.8340224],[-109.9535425,45.83399],[-109.9536064,45.8340398]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98000125", "e9aac07f-3c44-462f-8045-1abf1d09c29c"
EU = (-0.662, 0.749); EV = (0.749, 0.662); ORIGIN = (-7.66, -16.07)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
W, D1, D2 = 9.14, 18.29, 35.05   # width, original depth, total w/ addition
PAR = 8.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(W / 2, D1 / 2); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=yaw)
    def poly_uv(mat, lst):  # planar fan, lst=[(u,v,h)]
        p3 = [P(T(u, v), h) for u, v, h in lst]
        for i in range(1, len(p3) - 1):
            g.triangle(mat, p3[0], p3[i], p3[i + 1])
    def rq(mat, a, b_, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b_[0], b_[1]), b_[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    front = S(0, 0, W, 0); se = S(0, 0, 0, D1); nw = S(W, 0, W, D1); rear = S(W, D1, 0, D1)
    # original block walls (sandstone sides/rear: trim course strips over wall)
    B.wall(front[0], front[1], PAR, "wall", 0, 0)
    for seg in (se, nw, rear):
        B.wall(seg[0], seg[1], 7.7, "wall", 0, 0)
        for h in (1.1, 2.2, 3.3, 4.4, 5.5, 6.6):
            B.strip(seg[0], seg[1], h, h + 0.09, "trim", 0.03)
    # flat metal roof behind parapet
    rq("roof", (0, 0, 7.7), (W, 0, 7.7), (W, D1, 7.7), (0, D1, 7.7))
    # front: full-height quoin piers (recessed-course strips)
    for u in (0.35, 2.05, 6.55, 7.75, W - 0.35):
        B.rect(front[0], front[1], u / W, 0.62, 0, PAR, mat="wall", trim=False, mullions=0)
        for h in [0.55 + 0.62 * i for i in range(12)]:
            B.rect(front[0], front[1], u / W, 0.66, h, h + 0.09, mat="trim", trim=False, mullions=0)
    # corbeled cornice + centre small gable
    for h0, h1, off in [(7.45, 7.68, 0.14), (7.68, 7.9, 0.26), (7.9, PAR, 0.18)]:
        B.strip(front[0], front[1], h0, h1, "wall", off)
    for i in range(26):
        B.rect(front[0], front[1], (i + 0.5) / 26, 0.16, 7.68, 7.9, mat="wall", trim=False, mullions=0)
    poly_uv("wall", [(3.15, -0.16, 7.9), (6.0, -0.16, 7.9), (4.57, -0.16, 8.9)])
    poly_uv("trim", [(3.3, -0.2, 7.95), (5.85, -0.2, 7.95), (4.57, -0.2, 8.78)])
    # sheet-metal cornices: over ground floor + over upper lintel
    B.strip(front[0], front[1], 4.18, 4.42, "accent", 0.30)
    B.strip(front[0], front[1], 7.18, 7.38, "accent", 0.20)
    # continuous rusticated stone sill + lintel, upper windows (shortened, infill above)
    B.strip(front[0], front[1], 4.92, 5.1, "trim", 0.12)
    B.strip(front[0], front[1], 6.78, 6.98, "trim", 0.12)
    for u in (1.55, 3.85, 6.05, 8.05):
        B.rect(front[0], front[1], u / W, 0.95, 5.1, 6.78, mullions=0)
        B.rect(front[0], front[1], u / W, 0.95, 6.78, 7.18, mat="wall", trim=False, mullions=0)
    # ground bays SE->NW: narrow window, fire doors, narrow window, entry
    for u in (1.2, 7.15):
        B.arch(front[0], front[1], u / W, 0.72, 1.15, 3.75)
        B.rect(front[0], front[1], u / W, 1.15, 3.9, 4.18, mat="wall", trim=False, mullions=0)
    # overhead fire door: panelled accent slab + 4-light transom
    B.rect(front[0], front[1], 4.35 / W, 3.5, 0.05, 3.55, mat="accent", mullions=3)
    for h in (0.95, 1.85, 2.7):
        B.rect(front[0], front[1], 4.35 / W, 3.5, h, h + 0.08, mat="trim", trim=False, mullions=0)
    B.rect(front[0], front[1], 4.35 / W, 3.5, 3.62, 4.12, mullions=3)
    B.door(front[0], front[1], 8.45 / W, w=1.0, h0=0.05, h1=3.0, transom=True)
    B.steps(front[0], front[1], 8.45 / W, w=1.5, top=0.24, n=2)
    # side windows (party walls largely blank; a few small, inferred)
    for seg, vs in [(se, (6, 12)), (nw, (6, 12))]:
        for v in vs:
            B.rect(seg[0], seg[1], v / D1, 0.9, 5.2, 6.7, mullions=0)
    # rear upper two pairs toward outside walls (small sliding units + infill)
    for u in (1.1, 2.15, 7.0, 8.05):
        B.rect(rear[0], rear[1], (W - u) / W, 0.85, 5.35, 6.55, mullions=0)
        B.rect(rear[0], rear[1], (W - u) / W, 0.85, 6.55, 7.15, mat="wall", trim=False, mullions=0)
    # ---- open square belfry behind centre gable ----
    bu0, bu1, bv0, bv1 = 2.95, 6.2, 1.15, 4.1
    box_uv("roof", bu0 - 0.15, bu1 + 0.15, bv0 - 0.15, bv1 + 0.15, 7.7, 8.05)  # base curb
    for u, v in [(bu0, bv0), (bu1, bv0), (bu1, bv1), (bu0, bv1)]:
        box_uv("trim", u - 0.19, u + 0.19, v - 0.19, v + 0.19, 8.05, 10.6)
        box_uv("accent", u - 0.1, u + 0.1, v - 0.1, v + 0.1, 8.5, 9.9)  # recessed panel
    # rails between posts
    for seg in [S(bu0, bv0, bu1, bv0), S(bu1, bv0, bu1, bv1), S(bu1, bv1, bu0, bv1), S(bu0, bv1, bu0, bv0)]:
        B.strip(seg[0], seg[1], 8.55, 8.72, "trim", 0.02)
        B.strip(seg[0], seg[1], 10.35, 10.6, "trim", 0.02)
    # bell
    bc = T((bu0 + bu1) / 2, (bv0 + bv1) / 2)
    g.sphere("accent", [bc[0], 9.7, -bc[1]], 0.72, y_scale=1.15)
    g.cylinder("accent", [bc[0], 10.25, -bc[1]], 0.16, 0.4, segments=8)
    # hipped roof w/ flared eaves: two stages
    def hip_stage(e, h_e, inset, h_t):
        a = [(bu0 - e, bv0 - e), (bu1 + e, bv0 - e), (bu1 + e, bv1 + e), (bu0 - e, bv1 + e)]
        c = (bu0 + bu1) / 2; cv = (bv0 + bv1) / 2
        b_ = [(bu0 + inset, bv0 + inset), (bu1 - inset, bv0 + inset),
              (bu1 - inset, bv1 - inset), (bu0 + inset, bv1 - inset)]
        for k in range(4):
            rq("roof", (*a[k], h_e), (*a[(k + 1) % 4], h_e), (*b_[(k + 1) % 4], h_t), (*b_[k], h_t))
        return b_
    hip_stage(0.9, 10.6, 0.6, 11.15)          # flared eave stage
    top = hip_stage(-0.6, 11.15, 1.45, 12.0)    # upper hip to near-point
    box_uv("accent", 4.42, 4.72, 2.47, 2.77, 11.95, 12.25)  # finial cap
    # ---- 1955 rear addition ----
    a_se, a_nw, a_rear = S(0, D1, 0, D2), S(W, D2, W, D1), S(0, D2, W, D2)
    for seg in (a_se, a_nw):
        B.wall(seg[0], seg[1], 3.95, "wall", 0, 0)
        for v in range(2, 17, 2):
            B.rect(seg[0], seg[1], v / (D2 - D1), 0.14, 0, 3.95, mat="trim", trim=False, mullions=0)
    B.wall(a_rear[0], a_rear[1], 3.95, "wall", 0, 0)
    rq("roof", (0, D1, 4.35), (W, D1, 4.35), (W, D2, 3.95), (0, D2, 3.95))  # shed roof
    for u in (2.4, 6.4):
        B.rect(a_rear[0], a_rear[1], u / W, 3.1, 0.05, 3.3, mat="accent", mullions=2)
        for h in (0.9, 1.75, 2.55):
            B.rect(a_rear[0], a_rear[1], u / W, 3.1, h, h + 0.08, mat="trim", trim=False, mullions=0)
    B.door(a_rear[0], a_rear[1], 8.55 / W, w=0.95, h0=0.05, h1=2.6, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Big Timber Town Hall", GERS, B,
      [0.84, 0.78, 0.68, 1], [0.52, 0.50, 0.47, 1], [0.30, 0.35, 0.40, 1], PAR, 12.25,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. 30x60ft 2-story concrete-brick front/sandstone sides, flat metal roof, quoin piers, corbeled cornice + centre gable, open belfry w/ bell + flared hip roof to 12.25m, fire-door bay + narrow windows + entry, 1955 30x55ft rear addition w/ 2 overhead doors. Footprint merged block: model is SE 9.14m strip, depth exact to far NE corner (major mismatch flagged); heights by photo proportion, manifest 5.0/8.85 rejected. No generator, no photo textures.",
      texture="brick")
