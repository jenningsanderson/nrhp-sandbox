#!/usr/bin/env python3
"""MANUAL bespoke: House at 818 South Eighth, Bozeman (87002318).
Read nomination text + viewed Photos p.1 (caption p.2: looking NW),
cache-first. Evidence: c.1900 two-story L-shaped-plan frame residence,
gable-front sidehall form with side ell with separate entrance,
returning cornice, entrance transom; open front porch wraps around the
ell across entire front (square support posts, shiplap-sided apron,
dentilated frieze; photo: low hip/shed porch roof, lattice panel by ell
door, raised porch floor); two-bay asymmetrical facade, offset front
entrance, one-over-one double-hung windows, cottage window with stained
glass in upper part; bevel siding, diamond-cut shingles in gable ends,
corner boards with decorative molded tops, concrete foundation; gable
roof wine/grey asphalt shingles, dormers, overhanging eaves, one central
brick chimney. Photo adds: white siding, steep main gable (two upper
windows), cross-gable ell (paired upper windows in its gable end),
porch posts across both sections, ell door + cottage window under porch.
FOOTPRINT FLAG: Overture/OSM L polygon in local frame (u NE across SE
front, v NW front->rear) spans u -5.2..5.9, v -10.5..8.7 (19.2 m deep)
with SE notch in front of ell. Main block + ell sculpted in front
~11 m (photo proportions); rear ~8 m filled with a lower inferred rear
wing so model roots in footprint -- that rear mass is unseen in photo/
text and may be a merged addition; flagged, not asserted as historic.
Overture ML height 3.43 m is porch/eave-ish, rejected for two-story
house; main eave 5.55 m, main ridge 8.55 m, ell ridge 7.85 m by photo."""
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
 {'gersId':'fb360f14-c738-4668-870e-337d7c9dced5','version':2,
  'outline':[[-111.0347562,45.6707133],[-111.0348848,45.6706704],[-111.0347781,45.6705141],[-111.0347127,45.6705359],[-111.0347361,45.6705702],[-111.0346729,45.6705913],[-111.0347562,45.6707133]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87002318", "fb360f14-c738-4668-870e-337d7c9dced5"
EAVE, RIDGE, ELL_RIDGE = 5.55, 8.55, 7.85
ANG = math.radians(25.3)   # u axis NE; v NW
# local volumes: main u[-5.2,0.5] v[-10.5,0.7]; ell u[0.5,5.9] v[-6.28,0.7];
# inferred rear wing u[-5.2,5.9] v[0.7,8.69]

def rotate(B):
    c, s = math.cos(ANG), math.sin(ANG)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i + 1], -a[i + 2]
                a[i] = u * c - v * s; a[i + 2] = -(u * s + v * c); a[i + 1] = h

def build():
    pts, _ = footprint(GERS)
    loc = [[-5.2, -10.5], [5.9, -10.5], [5.9, 8.69], [-5.2, 8.69]]
    B = Builder(loc); g = B.g

    def walls(u0, u1, v0, v1, h1, mat="wall", h0=0.0):
        B.c = ((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in [([u0, v0], [u1, v0]), ([u1, v0], [u1, v1]),
                     ([u1, v1], [u0, v1]), ([u0, v1], [u0, v0])]:
            B.wall(a, b, h1, mat, h0)
    def frieze(u0, u1, v0, v1, h):
        B.c = ((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in [([u0, v0], [u1, v0]), ([u1, v0], [u1, v1]),
                     ([u1, v1], [u0, v1]), ([u0, v1], [u0, v0])]:
            B.strip(a, b, h - 0.28, h, "trim", 0.14)

    # --- main gable-front block + side ell + inferred rear wing
    walls(-5.2, 0.5, -10.5, 0.7, 0.45, "roof")       # concrete foundation
    walls(-5.2, 0.5, -10.5, 0.7, EAVE, "wall", 0.45)
    walls(0.5, 5.9, -6.28, 0.7, 0.45, "roof")
    walls(0.5, 5.9, -6.28, 0.7, EAVE - 0.35, "wall", 0.45)
    walls(-5.2, 5.9, 0.7, 8.69, 0.4, "roof")
    walls(-5.2, 5.9, 0.7, 8.69, 5.0, "wall", 0.4)    # inferred rear wing
    frieze(-5.2, 0.5, -10.5, 0.7, EAVE)
    frieze(0.5, 5.9, -6.28, 0.7, EAVE - 0.35)
    # corner boards with decorative molded tops
    for u, v in [(-5.2, -10.5), (0.5, -10.5), (5.9, -6.28), (-5.2, 8.69), (5.9, 8.69)]:
        B.box("trim", u - 0.10, u + 0.10, v - 0.10, v + 0.10, 0.45, EAVE - 0.3)
        B.box("trim", u - 0.16, u + 0.16, v - 0.16, v + 0.16, EAVE - 0.62, EAVE - 0.30)
    # roofs: main gable ridge v (front gable diamond shingles = trim),
    # ell cross-gable ridge u, rear wing hip lower
    B.gable(-5.2, 0.5, -10.5, 0.7, EAVE, RIDGE, axis="y", over=0.42, gable_mat="trim")
    B.gable(0.5, 5.9, -6.28, 0.7, EAVE - 0.35, ELL_RIDGE, axis="x", over=0.42, gable_mat="trim")
    B.hip(-5.2, 5.9, 0.7, 8.69, 5.0, 7.15, inset=3.6, over=0.35)
    # central brick chimney on main ridge (photo, behind front peak)
    B.chimney(-2.35, -6.4, 7.6, 9.35, w=0.72, mat="roof")
    # small dormers (text; unseen slopes, inferred): main SW slope + ell rear
    B.c = (-4.6, -3.0)
    B.wall([-5.05, -3.75], [-5.05, -2.25], 6.85, "wall", 5.55)
    B.wall([-5.05, -2.25], [-3.55, -2.25], 6.85, "wall", 5.95)
    B.wall([-3.55, -3.75], [-5.05, -3.75], 6.85, "wall", 5.95)
    g.triangle("trim", P([-5.12, -3.85], 6.85), P([-5.12, -2.15], 6.85), P([-5.12, -3.0], 7.45))
    g.quad("roof", P([-5.25, -3.95], 6.82), P([-5.25, -3.0], 7.48),
           P([-3.35, -3.0], 7.48), P([-3.35, -3.95], 7.05), u=2, v=1)
    g.quad("roof", P([-5.25, -3.0], 7.48), P([-5.25, -2.05], 6.82),
           P([-3.35, -2.05], 7.05), P([-3.35, -3.0], 7.48), u=2, v=1)
    B.c = (-2.35, -3.0)
    B.rect([-5.05, -3.75], [-5.05, -2.25], 0.5, 0.85, 5.85, 6.70, "accent", True, 1)

    # --- wrap-around porch: main front + main side in notch + ell front
    # floors/aprons (shiplap apron = trim), square posts, dentil frieze,
    # low sloped porch roofs
    porch = [(-5.35, 0.65, -12.35, -10.5),      # across main front
             (0.5, 2.35, -10.5, -6.28),          # wrap along main ell-side
             (0.5, 6.05, -8.15, -6.28)]          # across ell front
    for u0, u1, v0, v1 in porch:
        B.box("trim", u0, u1, v0, v1, 0.0, 0.55)                    # apron/floor
    B.roof_quad("roof", ([-5.53, -12.53], 3.02), ([0.83, -12.53], 3.02),
                ([0.83, -10.25], 3.62), ([-5.53, -10.25], 3.62))   # main front
    B.roof_quad("roof", ([2.53, -10.68], 3.02), ([2.53, -6.10], 3.02),
                ([0.35, -6.10], 3.62), ([0.35, -10.68], 3.62))     # side wrap, slopes u
    B.roof_quad("roof", ([0.32, -8.33], 3.02), ([6.23, -8.33], 3.02),
                ([6.23, -6.03], 3.62), ([0.32, -6.03], 3.62))      # ell front
    posts = [(-5.05, -12.05), (-3.2, -12.05), (-1.35, -12.05), (0.35, -12.05),
             (2.05, -9.6), (2.05, -7.9), (0.8, -7.85), (2.6, -7.85), (4.4, -7.85), (5.75, -7.85)]
    for u, v in posts:
        B.column(u, v, 0.55, 3.05, r=0.13, square=True)
        B.box("trim", u - 0.19, u + 0.19, v - 0.19, v + 0.19, 2.78, 3.05)
    # dentilated frieze along porch front edges
    B.c = (0.3, -9.0)
    for a, b in [([-5.35, -12.35], [0.65, -12.35]), ([0.5, -8.15], [6.05, -8.15]),
                 ([2.35, -10.5], [2.35, -8.15])]:
        B.strip(a, b, 2.82, 3.04, "trim", 0.05)
        n, L = B.outward(a, b)
        for i in range(int(L / 0.30)):
            B.rect(a, b, (i + 0.5) / int(L / 0.30), 0.13, 2.62, 2.82,
                   mat="trim", trim=False, mullions=0)
    # lattice panel by ell door (photo)
    B.c = (3.2, -7.0)
    B.wall([1.55, -8.05], [2.45, -8.05], 2.75, "accent", 0.55)

    # --- fenestration
    B.c = (-2.35, -4.9)
    main_front = ([-5.2, -10.5], [0.5, -10.5])
    for t in (0.28, 0.72):   # two upper windows in/near gable (photo)
        B.rect(main_front[0], main_front[1], t, 0.85, 3.85, 5.35, "accent", True, 1)
    B.door(main_front[0], main_front[1], 0.30, w=0.98, h0=0.55, h1=2.72, transom=True)
    B.rect(main_front[0], main_front[1], 0.74, 1.45, 1.15, 2.95, "accent", True, 1)  # cottage
    B.poly(main_front[0], main_front[1], 0.74, 1.45,
           [(-0.5, 2.52), (0.5, 2.52), (0.5, 2.95), (-0.5, 2.95)], "trim", 0.095)  # stained top
    B.steps(main_front[0], [-5.2, -12.35], 0.0, w=1.6, top=0.55, n=3) if False else None
    B.c = (-3.5, -11.4)
    B.steps([-4.35, -12.35], [-2.75, -12.35], 0.5, w=1.6, top=0.55, n=3)
    # ell front: separate entrance + cottage window (photo)
    B.c = (3.2, -2.8)
    ell_front = ([0.5, -6.28], [5.9, -6.28])
    B.door(ell_front[0], ell_front[1], 0.38, w=0.95, h0=0.55, h1=2.68, transom=True)
    B.rect(ell_front[0], ell_front[1], 0.76, 1.35, 1.15, 2.90, "accent", True, 1)
    B.poly(ell_front[0], ell_front[1], 0.76, 1.35,
           [(-0.5, 2.50), (0.5, 2.50), (0.5, 2.90), (-0.5, 2.90)], "trim", 0.095)
    # ell front upper wall blank in photo (windows are in gable end)
    # ell NE gable end: paired upper windows (photo) + ground window
    ell_end = ([5.9, -6.28], [5.9, 0.7])
    for t in (0.38, 0.62):
        B.rect(ell_end[0], ell_end[1], t, 0.62, 3.95, 5.45, "accent", True, 1)
    B.rect(ell_end[0], ell_end[1], 0.5, 0.9, 1.15, 2.85, "accent", True, 1)
    # main SW side + rear wing windows (inferred, equally spaced)
    B.c = (-2.35, -4.9)
    sw = ([-5.2, 0.7], [-5.2, -10.5])
    for t in (0.25, 0.55, 0.85):
        B.rect(sw[0], sw[1], t, 0.88, 1.15, 2.90, "accent", True, 1)
        B.rect(sw[0], sw[1], t, 0.88, 3.85, 5.30, "accent", True, 1)
    B.c = (0.35, 4.7)
    rear = ([5.9, 8.69], [-5.2, 8.69])
    for t in (0.22, 0.50, 0.78):
        B.rect(rear[0], rear[1], t, 0.9, 1.1, 2.8, "accent", True, 1)
        B.rect(rear[0], rear[1], t, 0.9, 3.55, 4.85, "accent", True, 1)
    B.door(rear[0], rear[1], 0.50, w=0.92, h0=0.3, h1=2.45, transom=False)
    for side in (([5.9, 0.7], [5.9, 8.69]), ([-5.2, 8.69], [-5.2, 0.7])):
        for t in (0.3, 0.7):
            B.rect(side[0], side[1], t, 0.9, 1.1, 2.8, "accent", True, 1)
            B.rect(side[0], side[1], t, 0.9, 3.55, 4.85, "accent", True, 1)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "House at 818 South Eighth", GERS, B,
                [0.93, 0.91, 0.86, 1],   # white bevel siding (photo)
                [0.42, 0.36, 0.36, 1],   # wine/grey asphalt shingles (text)
                [0.17, 0.20, 0.23, 1],
                EAVE, RIDGE,
                "Manual bespoke from NRHP text + Photos p.1 viewed; eave "
                "5.55m/main ridge 8.55m photo proportion (Overture ML "
                "3.43m rejected). FOOTPRINT FLAG: 19.2m-deep L polygon; "
                "main+ell in front ~11m, rear wing inferred/unseen. "
                "No generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()
