#!/usr/bin/env python3
"""MANUAL bespoke: Herzog, J. M., House (85002164), 1892 + 1902-05 Queen Anne
addition, Missoula. Read S7 + Photos pp.1,3(view NW: SE turret, south gable
+bay left, east gable right, wraparound porch),5(view SW: east side, NE hip
porch, side porch),7(view SE: rear/west, 1-story hip rear addition, carport
NOT modeled). Evidence: 2-story irregular plan, bevel siding + corner boards,
octagonal SE corner turret w/ bell-shaped roof + finial, stained-glass upper
sashes in turret, intersecting projecting gables w/ returned eaves under hip
roof, imbrication in gable ends, two 1st-floor bay windows w/ stained-glass
transoms + clipped corners, wide 1-story balustrated porch wrapping SE corner
around turret (turned posts, lattice below deck, paired brackets, spindle
trim), small 1-story hip porch NE corner, water table over rubble stone
foundation, enclosed soffits/wide fascia, decorative lintels, 1/1 sash,
oriel west (1971 fixed windows), three short brick chimneys, rear 1-story
hip addition.
Principal faces south+east (SE corner, photo viewpoint; Toole Ave frontage).
Footprint OSM 10.9x19.0m irregular used as envelope incl porch (south/east
edges) + north wing + rear addition protrusion; main walls inset for porch.
Heights: eave 6.2m hip ridge 9.3m turret bell 11.2m finial 11.65m by photo;
Overture ML 5.34m is roof-mean, not eave (flagged).
Local: u east, v north, footprint coords as-is."""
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
 {'gersId':'9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10','version':2,
  'outline':[[-114.0083156,46.8783233],[-114.0083547,46.8783235],[-114.0083562,46.8781905],[-114.0082138,46.8781897],[-114.0082129,46.878269],[-114.0082391,46.8782691],[-114.0082385,46.8783264],[-114.0082631,46.8783265],[-114.0082627,46.8783613],[-114.0083151,46.8783616],[-114.0083156,46.8783233]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85002164", "9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10"
EAVE, RIDGE = 6.2, 9.3

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0.3, 0.5)
    # main south block walls: u -5.1..4.0, v -6.2..0.7 ; north wing u -5.1..3.8, v 0.7..7.0
    blocks = [(-5.1, 4.0, -6.2, 0.7), (-5.1, 3.8, 0.7, 7.0)]
    allfaces = []
    for (x0, x1, y0, y1) in blocks:
        faces = [([x0,y0],[x1,y0]), ([x1,y0],[x1,y1]), ([x1,y1],[x0,y1]), ([x0,y1],[x0,y0])]
        allfaces += faces
        for seg in faces:
            B.wall(seg[0], seg[1], EAVE, "wall")
            B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)        # rubble stone + water table
            B.strip(seg[0], seg[1], EAVE-0.32, EAVE, "trim", 0.24)  # wide fascia/soffit
    south = ([-5.1,-6.2],[4.0,-6.2]); east = ([4.0,-6.2],[4.0,0.7])
    east2 = ([3.8,0.7],[3.8,7.0]); west = ([-5.1,7.0],[-5.1,-6.2])
    north = ([3.8,7.0],[-5.1,7.0])
    # corner boards
    for (x, y) in ((-5.1,-6.2),(-5.1,7.0),(3.8,7.0)):
        B.box("trim", x-0.11, x+0.11, y-0.11, y+0.11, 0.55, EAVE)
    # hip roofs: south block + north wing (ridge N-S), overlapping valleys
    B.hip(-5.1, 4.0, -6.2, 0.7, EAVE, RIDGE, inset=3.2, over=0.35)
    B.hip(-5.1, 3.8, 0.7, 7.0, EAVE, RIDGE-0.25, inset=3.0, over=0.35)
    # projecting gables: south (centre u=-2.2) + east (centre v=-2.6), imbricated ends
    def proj_gable_south(cu):
        seg = ([cu-1.9,-6.35],[cu+1.9,-6.35])
        B.poly(seg[0], seg[1], 0.5, 3.8, [(-0.5,EAVE-0.1),(0,9.05),(0.5,EAVE-0.1)], "wall", 0.02)
        B.poly(seg[0], seg[1], 0.5, 3.0, [(-0.5,EAVE+0.55),(0,8.85),(0.5,EAVE+0.55)], "roof", 0.06)  # imbrication
        B.rect(seg[0], seg[1], 0.5, 1.15, 6.55, 8.0, mullions=1)
        for sgn in (-1, 1):
            B.roof_quad("roof", ([cu+sgn*2.15,-6.6],EAVE), ([cu+sgn*2.15,-2.6],EAVE+1.5),
                        ([cu,-2.6],9.05+0.7), ([cu,-6.6],9.05))
            B.box("trim", cu+sgn*2.0-0.14, cu+sgn*2.0+0.14, -6.55, -6.0, EAVE-0.3, EAVE)  # returns
    def proj_gable_east(cv):
        seg = ([4.15,cv-1.9],[4.15,cv+1.9])
        B.poly(seg[0], seg[1], 0.5, 3.8, [(-0.5,EAVE-0.1),(0,9.05),(0.5,EAVE-0.1)], "wall", 0.02)
        B.poly(seg[0], seg[1], 0.5, 3.0, [(-0.5,EAVE+0.55),(0,8.85),(0.5,EAVE+0.55)], "roof", 0.06)
        B.rect(seg[0], seg[1], 0.5, 1.15, 6.55, 8.0, mullions=1)
        for sgn in (-1, 1):
            B.roof_quad("roof", ([4.4,cv+sgn*2.15],EAVE), ([0.4,cv+sgn*2.15],EAVE+1.5),
                        ([0.4,cv],9.75), ([4.4,cv],9.05))
    proj_gable_south(-2.2); proj_gable_east(-2.6)
    # octagonal SE turret centre (4.0,-6.2) r1.75, 2 stories + bell roof + finial
    TC = (4.0, -6.2); TR = 1.75
    tpts = [[TC[0]+TR*math.cos(math.radians(22.5+45*i)), TC[1]+TR*math.sin(math.radians(22.5+45*i))] for i in range(8)]
    for i in range(8):
        a, bb = tpts[i], tpts[(i+1) % 8]
        B.wall(a, bb, EAVE+0.55, "wall")
        B.strip(a, bb, 0, 0.55, "trim", 0.05)
        B.strip(a, bb, 3.35, 3.55, "trim", 0.07)       # story band
        B.strip(a, bb, EAVE+0.3, EAVE+0.58, "trim", 0.2)  # turret eave
        # windows on outward faces (S, SE, E + diagonals): stained upper sash
        ang = 45+45*i
        if ang % 360 in (225, 270, 315, 0, 45):
            B.rect(a, bb, 0.5, 0.78, 4.15, 6.15, mullions=0)
            B.rect(a, bb, 0.5, 0.78, 5.55, 6.15, mat="trim", trim=False, mullions=1)  # stained sash
            B.rect(a, bb, 0.5, 0.78, 1.15, 3.15, mullions=0)
    # bell roof: 3-stage mansard_poly over octagon + finial
    B.mansard_poly([[TC[0]+(TR+0.28)*math.cos(math.radians(22.5+45*i)),
                     TC[1]+(TR+0.28)*math.sin(math.radians(22.5+45*i))] for i in range(8)],
                   EAVE+0.58, 10.35, inset=1.45, bell=True)
    g.cylinder("roof", [TC[0], 10.3, -TC[1]], 0.38, 0.8, segments=8)
    g.cylinder("accent", [TC[0], 11.2, -TC[1]], 0.05, 0.5, segments=6)
    g.cylinder("trim", [TC[0], 11.55, -TC[1]], 0.13, 0.14, segments=8)
    # wraparound porch SE: deck along south+east, curved around turret
    B.box("trim", -0.6, 4.0, -8.05, -6.15, 0.55, 0.78)          # south deck (east of bay, photo p.3)
    B.box("trim", 3.95, 5.75, -6.2, 0.7, 0.55, 0.78)            # east deck
    B.box("accent", -0.6, 4.0, -8.05, -7.95, 0.05, 0.55)        # lattice skirt S
    B.box("accent", 5.65, 5.75, -6.2, 0.7, 0.05, 0.55)          # lattice E
    # curved deck corner segment (fan)
    for i in range(4):
        a1 = math.radians(-90+22.5*i); a2 = math.radians(-90+22.5*(i+1))
        p1 = [TC[0]+2.85*math.cos(a1), TC[1]+2.85*math.sin(a1)]
        p2 = [TC[0]+2.85*math.cos(a2), TC[1]+2.85*math.sin(a2)]
        g.quad("trim", P(p1,0.78), P(p2,0.78), P(TC,0.78), P(TC,0.78), u=1, v=1, normal=[0,1,0])
        B.wall(p1, p2, 0.78, "accent", 0.05, 0)
    # porch roof: hip slabs S/E + curved fan around turret, spindle frieze
    B.roof_quad("roof", ([-0.85,-8.3],3.62), ([4.0,-8.3],3.62), ([4.0,-6.05],4.25), ([-0.85,-6.05],4.25))
    B.roof_quad("roof", ([6.0,-6.2],3.62), ([6.0,0.95],3.62), ([3.85,0.95],4.25), ([3.85,-6.2],4.25))
    for i in range(4):
        a1 = math.radians(-90+22.5*i); a2 = math.radians(-90+22.5*(i+1))
        p1 = [TC[0]+3.1*math.cos(a1), TC[1]+3.1*math.sin(a1)]
        p2 = [TC[0]+3.1*math.cos(a2), TC[1]+3.1*math.sin(a2)]
        q1 = [TC[0]+1.8*math.cos(a1), TC[1]+1.8*math.sin(a1)]
        q2 = [TC[0]+1.8*math.cos(a2), TC[1]+1.8*math.sin(a2)]
        B.roof_quad("roof", (p1,3.62), (p2,3.62), (q2,4.3), (q1,4.3))
    # turned posts + balustrade (rails + balusters) S/E/curved
    def post(x, y):
        B.column(x, y, 0.78, 3.62, r=0.09, mat="trim")
        B.box("trim", x-0.16, x+0.16, y-0.16, y+0.16, 3.3, 3.62)  # paired-bracket block
    def rail(p1, p2):
        B.wall(p1, p2, 1.62, "trim", 1.5, 0); B.wall(p1, p2, 0.92, "trim", 0.82, 0)
        L = math.hypot(p2[0]-p1[0], p2[1]-p1[1]); n = max(2, int(L/0.22))
        for i in range(n+1):
            x = p1[0]+(p2[0]-p1[0])*i/n; y = p1[1]+(p2[1]-p1[1])*i/n
            B.box("trim", x-0.035, x+0.035, y-0.035, y+0.035, 0.92, 1.5)
        B.wall(p1, p2, 3.62, "trim", 3.38, 0)  # spindle frieze band
    for x in (-0.45, 0.9, 2.3, 3.85): post(x, -7.9)
    for y in (-4.4, -2.6, -0.8, 0.55): post(5.6, y)
    for i in range(5):
        a = math.radians(-90+22.5*i); post(TC[0]+2.7*math.cos(a), TC[1]+2.7*math.sin(a))
    rail([-0.45,-7.9],[3.85,-7.9]); rail([5.6,-4.4],[5.6,0.55])
    for i in range(4):
        a1 = math.radians(-90+22.5*i); a2 = math.radians(-90+22.5*(i+1))
        rail([TC[0]+2.7*math.cos(a1), TC[1]+2.7*math.sin(a1)],
             [TC[0]+2.7*math.cos(a2), TC[1]+2.7*math.sin(a2)])
    B.steps(south[0], south[1], 0.62, w=1.7, top=0.78, n=3)  # porch steps approx south
    # bay windows: south under gable (clipped corners), east side
    def bay_south(cu):
        B.box("wall", cu-1.25, cu+1.25, -6.95, -6.15, 0.55, 3.3)
        seg = ([cu-1.25,-6.95],[cu+1.25,-6.95])
        B.rect(seg[0], seg[1], 0.5, 1.5, 1.15, 3.05, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.5, 2.65, 3.05, mat="trim", trim=False, mullions=2)  # stained transom
        for sgn in (-1, 1):
            d = ([cu+sgn*1.25,-6.95],[cu+sgn*1.55,-6.2])
            B.wall(d[0], d[1], 3.3, "wall", 0.55, 0); B.rect(d[0], d[1], 0.5, 0.55, 1.15, 3.05, mullions=0)
        B.hip(cu-1.45, cu+1.45, -7.1, -6.05, 3.3, 3.85, inset=0.55, over=0.12)
    def bay_east(cv):
        B.box("wall", 3.75, 4.55, cv-1.25, cv+1.25, 0.55, 3.3)
        seg = ([4.55,cv-1.25],[4.55,cv+1.25])
        B.rect(seg[0], seg[1], 0.5, 1.5, 1.15, 3.05, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.5, 2.65, 3.05, mat="trim", trim=False, mullions=2)
        B.hip(3.65, 4.7, cv-1.45, cv+1.45, 3.3, 3.85, inset=0.55, over=0.12)
    bay_south(-2.2); bay_east(2.8)
    # windows: south/east upper+ground, door under porch east of bay
    for t in (0.12, 0.82):
        B.rect(south[0], south[1], t, 0.95, 4.2, 6.0, mullions=0)
    B.rect(south[0], south[1], 0.12, 0.95, 1.15, 3.1, mullions=0)
    B.door(south[0], south[1], 0.68, w=1.05, h0=0.78, h1=3.05, transom=True)
    for t in (0.25, 0.78):
        B.rect(east[0], east[1], t, 0.95, 4.2, 6.0, mullions=0)
    for t in (0.2, 0.55, 0.85):
        B.rect(east2[0], east2[1], t, 0.95, 4.2, 6.0, mullions=0)
        if t != 0.55: B.rect(east2[0], east2[1], t, 0.95, 1.15, 3.1, mullions=0)
    # west oriel (1971) + west/north windows
    B.box("wall", -5.75, -5.05, 1.2, 3.4, 3.6, 6.0)
    B.hip(-5.9, -4.95, 1.05, 3.55, 6.0, 6.5, inset=0.4, over=0.1)
    oriel = ([-5.75,1.2],[-5.75,3.4]); B.rect(oriel[0], oriel[1], 0.5, 1.5, 4.0, 5.7, mullions=2)
    for t in (0.15, 0.55, 0.88):
        B.rect(west[0], west[1], t, 0.95, 4.2, 6.0, mullions=0)
        B.rect(west[0], west[1], t, 0.95, 1.15, 3.1, mullions=0)
    for t in (0.25, 0.75):
        B.rect(north[0], north[1], t, 0.95, 4.2, 6.0, mullions=0)
    # NE small hip porch
    B.box("trim", 3.8, 5.5, 5.6, 7.3, 0.5, 0.72)
    for (x, y) in ((5.35,5.75),(5.35,7.15)): B.column(x, y, 0.72, 3.3, r=0.09, mat="trim")
    B.hip(3.7, 5.65, 5.45, 7.45, 3.3, 4.05, inset=0.8, over=0.15)
    rail([5.35,5.75],[5.35,7.15])
    B.door(east2[0], east2[1], 0.92, w=0.95, h0=0.72, h1=2.95, transom=False)
    # rear 1-story hip addition u -2..2, v 7..10.9
    add = [([-2,7],[2,7]), ([2,7],[2,10.9]), ([2,10.9],[-2,10.9]), ([-2,10.9],[-2,7])]
    for seg in add[1:]:
        B.wall(seg[0], seg[1], 3.1, "wall"); B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)
    B.hip(-2, 2, 7, 10.9, 3.1, 4.6, inset=1.7, over=0.3)
    B.rect(add[2][0], add[2][1], 0.5, 0.95, 1.1, 2.6, mullions=0)
    B.rect(add[1][0], add[1][1], 0.5, 0.95, 1.1, 2.6, mullions=0)
    B.rect(add[3][0], add[3][1], 0.5, 0.95, 1.1, 2.6, mullions=0)
    # three short brick chimneys (roof-dark boxes + caps)
    for (x, y) in ((-3.6,2.5),(1.8,-1.5),(-0.8,5.8)):
        B.box("roof", x-0.3, x+0.3, y-0.3, y+0.3, 7.6, 9.35)
        B.box("trim", x-0.4, x+0.4, y-0.4, y+0.4, 9.28, 9.42)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Herzog, J. M., House", GERS, B,
        [0.88,0.84,0.75,1], [0.30,0.28,0.27,1], [0.16,0.21,0.26,1], EAVE, 11.65,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed (carport not modeled). 2-story bevel-sided "
        "Queen Anne, octagonal SE turret w/ bell roof+finial+stained upper sashes, hip roof w/ "
        "intersecting south+east projecting gables (imbricated ends), two bay windows w/ stained "
        "transoms, wraparound balustrated SE porch curved around turret, NE hip porch, west oriel, "
        "rear 1-story hip addition, 3 chimneys. Eave 6.2m ridge 9.3m finial 11.65m by photo; "
        "Overture ML 5.34m is roof-mean not eave. OSM footprint 10.9x19m used as envelope incl porch. "
        "No generator, no photo textures.",
        texture="clapboard")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10/model.gltf",
        _here.parent / "models-by-gers/9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10.gltf",
        _repo / "public/models/montana/85002164.gltf",
        _here / "model.gltf",
        _here / "85002164.gltf",
        _here / "9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 85002164 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 85002164 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
