#!/usr/bin/env python3
"""MANUAL bespoke: George Waddell House (98001300), 1896, 506 W. Third St,
Anaconda. Read S7 and Photos PDF pp.1,3 (captions 2,4: view to northwest,
view to north -- front is south, on W. Third). Evidence: 2.5-story Queen
Anne, steeply pitched irregular roof, cross gables with smaller gables at
the base of the octagonal turret rising above the entry porch, tent-roofed
turret crowned with ball and finial, wood shingles on roof, each gable a
single rectangular colored-glass window, south gable raised woodwork and
patterned shingles, east gable slightly projecting hood, parged stone
foundation, first floor clapboard, second floor imbricated shingles
flaring slightly at the bottom, front (south) gable projects slightly
from the recessed front porch with a pair of 1-over-1 windows at second
floor, cut-away bay at first floor with curvilinear brackets, Queen Anne
cottage window south + 1-over-1 side windows, recessed porch with
elaborate spindling sheltering modern door with original transom, other
elevations plainer, asymmetric 1-over-1 windows, no additions. A historic
garage/stable at the northern edge is a second contributing building --
NOT modeled (matched building is the house). Photos: striped light/dark
siding bands, dark tent roof with pale finial tip, arched porch opening.
FOOTPRINT FLAG (MAJOR): Microsoft ML polygon is a 20.4x12.6 m rotated
rectangle (256 m2) -- far wider than the ~9.8 m house front in the
photos; it appears merged with a neighbouring building along W. Third.
House sculpted at evidence size (9.8 m wide x 11 m deep) aligned to the
polygon's south (street) edge and offset to its western portion (house is
on the West Half of Lot 11); exact offset within the merged polygon is
uncertain and flagged. Overture ML height 5.14 m is below a 2.5-story
eave; eave 6.3 m, main ridge 9.8 m, turret finial 11.6 m by photo
proportion (manifest total 11.4 m retained approx.).
Local: u east along street edge, v north (inward)."""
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
 {'gersId':'87b60244-0823-408e-a320-15f0bcc2c8d6','version':4,
  'outline':[[-112.959407,46.129644],[-112.959668,46.129671],[-112.959692,46.129558],[-112.95943,46.129532],[-112.959407,46.129644]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98001300", "87b60244-0823-408e-a320-15f0bcc2c8d6"
# south edge of ML polygon: (-11,-4.78)->(9.22,-7.65); street direction EU
EU = (0.990, -0.140); EV = (0.140, 0.990)
ORIGIN = (-5.05, -5.63)   # house front-centre on street edge, western portion
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0],
                     ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])
EAVE = 6.3

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 5.5))  # outward ref = house centre, not merged-polygon centroid
    def ubox(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=YAW)
    def gable_uv(u0, u1, v0, v1, eave, top, axis, gable_ends=("s", "n")):
        """Steep gable prism in local uv; axis 'v' ridge runs north, 'u' east."""
        if axis == "v":
            um = (u0 + u1) / 2
            B.roof_quad("roof", (T(u1, v0), eave), (T(u1, v1), eave), (T(um, v1), top), (T(um, v0), top))
            B.roof_quad("roof", (T(u0, v1), eave), (T(u0, v0), eave), (T(um, v0), top), (T(um, v1), top))
            if "s" in gable_ends:
                g.triangle("wall", P(T(u0 + 0.25, v0 + 0.25), eave), P(T(u1 - 0.25, v0 + 0.25), eave), P(T(um, v0 + 0.25), top))
            if "n" in gable_ends:
                g.triangle("wall", P(T(u1 - 0.25, v1 - 0.25), eave), P(T(u0 + 0.25, v1 - 0.25), eave), P(T(um, v1 - 0.25), top))
        else:
            vm = (v0 + v1) / 2
            B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave), (T(u1, vm), top), (T(u0, vm), top))
            B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave), (T(u0, vm), top), (T(u1, vm), top))
            if "w" in gable_ends:
                g.triangle("wall", P(T(u0 + 0.25, v1 - 0.25), eave), P(T(u0 + 0.25, v0 + 0.25), eave), P(T(u0 + 0.25, vm), top))
            if "e" in gable_ends:
                g.triangle("wall", P(T(u1 - 0.25, v0 + 0.25), eave), P(T(u1 - 0.25, v1 - 0.25), eave), P(T(u1 - 0.25, vm), top))
    # --- main block walls: u -4.9..4.9, v 1.0..11.0 (front recessed at v=1
    # except west gable bay projecting to v=0.2 and porch at v=0.6)
    faces = {"front": S(-4.9, 1.0, 4.9, 1.0), "rear": S(4.9, 11.0, -4.9, 11.0),
             "west": S(-4.9, 11.0, -4.9, 1.0), "east": S(4.9, 1.0, 4.9, 11.0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.7, "roof", 0.06)          # parged stone foundation
        B.strip(seg[0], seg[1], 3.05, 3.32, "trim", 0.09)      # flare at shingle floor
        B.strip(seg[0], seg[1], 4.55, 4.78, "trim", 0.05)      # siding band (photo stripes)
        B.strip(seg[0], seg[1], 6.02, 6.3, "trim", 0.12)       # eave frieze/cornice
    # west front gable bay projecting toward street
    bay = {"front": S(-4.9, 0.2, -1.1, 0.2), "west": S(-4.9, 1.0, -4.9, 0.2),
           "east": S(-1.1, 0.2, -1.1, 1.0)}
    for seg in bay.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0.01)
        B.strip(seg[0], seg[1], 0, 0.7, "roof", 0.07)
        B.strip(seg[0], seg[1], 3.05, 3.32, "trim", 0.10)
        B.strip(seg[0], seg[1], 4.55, 4.78, "trim", 0.06)
    # roofs: main ridge E-W, west front cross-gable, east cross-gable
    gable_uv(-5.15, 5.15, 1.6, 11.3, EAVE, 9.8, "u", gable_ends=("w", "e"))
    gable_uv(-5.15, -0.85, -0.05, 7.6, EAVE, 9.45, "v", gable_ends=("s",))
    gable_uv(1.9, 5.15, 3.2, 11.3, EAVE, 9.15, "v", gable_ends=("n",))
    # smaller gables at turret base (S7)
    gable_uv(-0.7, 2.1, 0.1, 3.4, 6.55, 7.35, "v", gable_ends=("s",))
    # south gable: patterned-shingle panel, raised woodwork, colored window
    gf = S(-4.65, -0.02, -1.35, -0.02)
    B.rect(gf[0], gf[1], 0.5, 1.15, 7.15, 8.15, mullions=1)
    B.disc(gf[0], gf[1], 0.5, 0.42, 8.62, "trim", 0.09, ring=True, seg=12)
    for t in (0.14, 0.86):  # raised woodwork diagonals (approx. as discs/strips)
        B.disc(gf[0], gf[1], t, 0.3, 7.0, "trim", 0.08, seg=8)
    # east gable colored window + projecting hood
    ge = S(5.12, 3.6, 5.12, 9.2)
    B.rect(ge[0], ge[1], 0.5, 1.0, 7.2, 8.2, mullions=1)
    ubox("roof", 5.3, 6.4, 0.42, 1.5, 8.35, 8.47)
    # pair of 1-over-1 windows, second floor of front gable bay
    bf = bay["front"]
    for t in (0.36, 0.64):
        B.rect(bf[0], bf[1], t, 0.82, 3.85, 5.85, mullions=0)
    # cut-away bay, first floor: angled corners, cottage window, brackets
    cut = [S(-4.55, -0.28, -1.45, -0.28)[0], S(-4.55, -0.28, -1.45, -0.28)[1]]
    B.wall(cut[0], cut[1], 3.05, "wall", 0.55, 0)
    for a, bb in [(T(-4.9, 0.2), T(-4.55, -0.28)), (T(-1.45, -0.28), T(-1.1, 0.2))]:
        B.wall(a, bb, 3.05, "wall", 0.55, 0)
        B.rect(a, bb, 0.5, 0.55, 1.05, 2.6, mullions=0)       # 1-over-1 side windows
    B.rect(cut[0], cut[1], 0.5, 1.9, 0.95, 2.45, mullions=2)  # cottage window
    B.rect(cut[0], cut[1], 0.5, 1.9, 2.5, 2.85, mat="accent", trim=False, mullions=3)  # colored transom
    for u in (-4.75, -1.25):                                   # curvilinear brackets
        ubox("trim", u, -0.05, 0.22, 0.5, 2.55, 3.1)
        ubox("trim", u, -0.18, 0.34, 0.3, 2.95, 3.18)
    ubox("trim", -3.0, -0.05, 3.6, 0.75, 3.05, 3.22)           # bay cap/flare
    # recessed entry porch under turret: arched spindled opening, door+transom
    pf = S(-1.1, 0.55, 2.3, 0.55)
    B.wall(pf[0], pf[1], 3.25, "wall", 0, 0)
    B.arch(pf[0], pf[1], 0.53, 1.85, 0.35, 3.05, mat="accent")
    for i in range(9):  # spindling in arch head
        u = -0.05 + i * 0.19
        a, bb = S(u, 0.42, u + 0.07, 0.42); B.strip(a, bb, 2.45, 3.02, "trim", 0.02)
    B.door(faces["front"][0], faces["front"][1], 0.565, w=1.05, h0=0.35, h1=2.5, transom=True)
    B.steps(pf[0], pf[1], 0.53, w=1.9, top=0.35, n=2)
    for u in (-0.95, 2.15):  # porch corner posts
        c = T(u, 0.55); B.column(c[0], c[1], 0.3, 3.25, r=0.09, mat="trim")
    ubox("roof", 0.6, 0.75, 3.7, 1.15, 3.25, 3.42)             # porch roof slab
    # east front bay windows both floors
    for h0, h1 in [(1.0, 2.7), (3.85, 5.85)]:
        B.rect(faces["front"][0], faces["front"][1], 0.845, 0.85, h0, h1, mullions=0)
    B.rect(faces["front"][0], faces["front"][1], 0.755, 0.62, 3.85, 5.85, mullions=0)
    # octagonal turret above porch: drum, windows, tent roof, ball+finial
    c = T(0.7, 1.55)
    g.cylinder("wall", [c[0], 3.35, -c[1]], 1.38, 3.25, segments=8)
    g.cylinder("trim", [c[0], 6.45, -c[1]], 1.5, 0.22, segments=8)   # cornice ring
    g.cylinder("trim", [c[0], 4.62, -c[1]], 1.44, 0.16, segments=8)  # band
    for ang_deg in (-90, -45, -135):  # S, SE, SW faces (plan angle, y north)
        a = math.radians(ang_deg)
        # face segment in plan, rotated into street frame
        du, dv = math.cos(a), math.sin(a)  # outward in (u,v): south = -v
        cu, cv = 0.7 + du * 1.30, 1.55 + dv * 1.30
        tu, tv = -dv, du
        seg = (T(cu - tu * 0.42, cv - tv * 0.42), T(cu + tu * 0.42, cv + tv * 0.42))
        B.rect(seg[0], seg[1], 0.5, 0.55, 5.15, 6.05, mullions=0)
    g.cylinder("roof", [c[0], 6.62, -c[1]], 1.62, 4.05, segments=8, radius_top=0.06)
    g.sphere("trim", [c[0], 10.95, -c[1]], 0.21, segments=12, rings=8)
    g.cylinder("trim", [c[0], 11.05, -c[1]], 0.035, 0.55, segments=6)
    # dormer on south slope of main roof, east portion (photo p.1)
    ubox("wall", 3.55, 2.75, 1.05, 1.1, 6.55, 7.95)
    gable_uv(2.95, 4.15, 2.1, 3.6, 7.95, 8.55, "v", gable_ends=("s",))
    de = S(3.05, 2.18, 4.05, 2.18)
    B.rect(de[0], de[1], 0.5, 0.62, 6.95, 7.8, mullions=0)
    # side + rear asymmetric 1-over-1 windows (plainer elevations)
    for name, ts in [("east", (0.28, 0.62)), ("west", (0.35, 0.7)), ("rear", (0.25, 0.55, 0.82))]:
        seg = faces[name]
        for t in ts:
            B.rect(seg[0], seg[1], t, 0.85, 1.05, 2.75, mullions=0)
            B.rect(seg[0], seg[1], t, 0.85, 3.9, 5.85, mullions=0)
    B.door(faces["rear"][0], faces["rear"][1], 0.42, w=1.0, h0=0.35, h1=2.5, transom=False)
    # chimney on main ridge
    ubox("accent", -1.6, 6.45, 0.75, 0.75, 9.2, 10.55)
    ubox("trim", -1.6, 6.45, 0.92, 0.92, 10.42, 10.58)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Waddell, George, House", GERS, B,
        [0.78, 0.72, 0.60, 1], [0.24, 0.22, 0.21, 1], [0.20, 0.26, 0.28, 1],
        EAVE, 11.6,
        "Manual bespoke from S7 + Photos pp.1,3 viewed. 2.5-story Queen Anne: cross gables, octagonal turret over recessed spindled entry porch with tent roof/ball/finial to 11.6m, front gable bay with paired windows, cut-away bay with cottage window and brackets, clapboard/shingle siding bands, parged stone foundation, colored gable windows, east dormer. Eave 6.3m (Overture ML height 5.14m rejected as below 2.5-story eave). FOOTPRINT MAJOR MISMATCH: ML polygon 20.4x12.6m merged/too wide; house sculpted 9.8x11m on street edge, western portion, offset uncertain flagged. Contributing garage/stable not modeled. Colors inferred from B&W photos. No generator, no photo textures.",
        texture="clapboard")
