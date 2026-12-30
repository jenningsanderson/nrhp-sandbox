#!/usr/bin/env python3
"""MANUAL bespoke: Knowles Building (87000608), Missoula, east 1905 /
west 1909-12, A.J. Gibson. Read S7 + Photos pp.1,3,5,7,9 (front SE view,
western/eastern facades, rear east/west portions; interiors 11,13 skipped
for massing, skylight p.13 noted). Evidence: pair of 2-storey masonry
Commercial Italianate buildings, party wall, 3 bays each, front facades to
S. 3rd St lot line (south), rear north to Clark Fork; corner/sidewall
piers, decorative corbeled cornice + sandstone coping encircling, narrow
sandstone stringcourse at 2nd-storey sill level; central apartment
entrances project slightly and break cornice line, small transoms,
Romanesque arched windows with hood molds above entries; 2 commercial
storefronts per building, recessed entrances, plate glass, amethyst
transoms, pressed-metal belt course (west); polygonal oriel windows front
AND rear lighting 8 apartments; tall 1/1 jack-arch sidewall windows; rear
east small 2nd-storey balcony + stairs; skylight over each central
stairwell; 12x16ft 1-storey masonry addition east building set back ~15ft
(pre-1929); multi-bay wooden garage perpendicular rear (post-1929).
FOOTPRINT: main pair + east addition fit polygon south portion; northern
protrusion (x[-4.6,5.5] to y18.7) is the post-1929 rear garage - NOT
modeled, flagged. Parapet 7.9 / entrance piers 8.5 by photo proportion;
Overture ML height 6.07 rejected (too low for storefront+apartment floor).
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
 {'gersId':'8012a548-711b-42e5-b324-cde3d0b3ebaf','version':2,
  'outline':[[-113.999505,46.86727],[-113.999507,46.867072],[-113.999106,46.86707],[-113.999105,46.867127],[-113.999067,46.867127],[-113.9990651,46.867236],[-113.999065,46.867244],[-113.999226,46.867245],[-113.999225,46.867355],[-113.999357,46.867355],[-113.999358,46.867269],[-113.999505,46.86727]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87000608", "8012a548-711b-42e5-b324-cde3d0b3ebaf"
PARAPET = 7.9
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (-0.6, -3.0)
    # main pair x[-15.9,14.6] y[-12.7,6.6], party wall x=-0.65
    faces = {"south": ([-15.9,-12.7],[14.6,-12.7]), "east": ([14.6,-12.7],[14.6,6.6]),
             "north": ([14.6,6.6],[-15.9,6.6]), "west": ([-15.9,6.6],[-15.9,-12.7])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.06)          # base
        B.strip(seg[0], seg[1], 4.18, 4.38, "trim", 0.1)        # sandstone stringcourse
        B.strip(seg[0], seg[1], 7.25, 7.55, "wall", 0.18)       # corbelled cornice steps
        B.strip(seg[0], seg[1], 7.55, 7.78, "wall", 0.3)
        B.strip(seg[0], seg[1], 7.78, PARAPET, "trim", 0.22)    # sandstone coping
    # corbel dentils front + sides
    for name in ("south","east","west"):
        a, bb = faces[name]; L = abs(bb[0]-a[0])+abs(bb[1]-a[1]); n = int(L/0.55)
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.24, 7.3, 7.52, mat="wall", trim=False, mullions=0)
    # flat roof + skylights over central stairwells
    g.quad("roof", P([-15.7,-12.5],7.6), P([14.4,-12.5],7.6), P([14.4,6.4],7.6), P([-15.7,6.4],7.6),
           u=8, v=5, normal=[0,1,0])
    for cx in (-8.3, 7.0):
        B.box("accent", cx-1.1, cx+1.1, -4.6, -1.4, 7.6, 7.95)
        B.hip(cx-1.1, cx+1.1, -4.6, -1.4, 7.95, 8.35, 0.8, mat="accent", over=0.05)
    # corner + party-wall piers (front)
    s = faces["south"]
    for x in (-15.55, -0.65, 14.25):
        B.rect(s[0], s[1], (x+15.9)/30.5, 0.8, 0.45, 7.25, mat="wall", trim=False, mullions=0)
    def oriel(cx, yface, dirn):
        # polygonal oriel: box bay + angled cheeks approximated, cap + corbel base
        y0, y1 = (yface, yface+0.62*dirn) if dirn > 0 else (yface+0.62*dirn, yface)
        B.box("wall", cx-1.35, cx+1.35, y0, y1, 4.35, 6.95)
        B.box("trim", cx-1.5, cx+1.5, y0-0.06, y1+0.06, 6.95, 7.08)   # cap
        B.hip(cx-1.45, cx+1.45, y0-0.02, y1+0.02, 7.08, 7.42, 0.55, mat="roof", over=0.04)
        B.box("trim", cx-1.05, cx+1.05, y0, y1, 4.05, 4.35)           # corbel base
        seg = ([cx-1.35, yface+0.62*dirn], [cx+1.35, yface+0.62*dirn])
        if dirn < 0: seg = (seg[1], seg[0])
        for t in (0.24, 0.5, 0.76):
            B.rect(seg[0], seg[1], t, 0.62, 4.6, 6.75, mullions=0)
        for sx in (cx-1.35, cx+1.35):  # side lights
            side = ([sx, yface], [sx, yface+0.62*dirn])
            B.rect(side[0], side[1], 0.5, 0.4, 4.6, 6.75, mullions=0)
    # each building: centre, storefront centres
    for centre, west in ((-8.3, True), (7.0, False)):
        # raised entrance pier breaking cornice
        B.box("wall", centre-1.15, centre+1.15, -13.05, -12.55, 0, 8.5)
        B.box("trim", centre-1.3, centre+1.3, -13.12, -12.5, 8.5, 8.66)
        seg = ([centre-1.15,-13.05],[centre+1.15,-13.05])
        B.door(seg[0], seg[1], 0.5, w=1.25, h0=0.12, h1=2.95, transom=True)
        B.arch(seg[0], seg[1], 0.5, 1.15, 4.75, 7.15, keystone=True)  # Romanesque + hood mold
        B.disc(seg[0], seg[1], 0.5, 0.42, 7.85, "trim", 0.09, ring=False, seg=10)
        for dx in (-4.7, 4.7):
            cx = centre + dx
            # storefront plate glass + recessed entry + amethyst transom + awning (photo)
            B.rect(s[0], s[1], (cx+15.9)/30.5, 5.4, 0.45, 3.05, mullions=3)
            B.rect(s[0], s[1], (cx+15.9)/30.5, 5.4, 3.15, 3.72, mat="accent", trim=False, mullions=4)
            if west:
                B.strip([cx-2.9,-12.7], [cx+2.9,-12.7], 3.78, 3.98, "trim", 0.12)  # pressed-metal belt
            # sloped awning slab
            g.quad("accent", P([cx-2.85,-12.78],3.62), P([cx+2.85,-12.78],3.62),
                   P([cx+2.85,-14.05],3.05), P([cx-2.85,-14.05],3.05), u=3, v=1)
            oriel(cx, -12.7, -1)
            oriel(cx, 6.6, +1)  # rear oriels (text + rear photos)
    # side walls: tall jack-arch windows upper, plainer ground
    e = faces["east"]; w = faces["west"]; n = faces["north"]
    for t in (0.14, 0.32, 0.5, 0.68, 0.86):
        B.arch(e[0], e[1], t, 1.05, 4.65, 7.0)
    for t in (0.2, 0.45, 0.7, 0.9):
        B.arch(w[0], w[1], t, 1.05, 4.65, 7.0)
        B.arch(w[0], w[1], t, 1.05, 0.9, 3.3)
    for t in (0.12, 0.88):
        B.arch(e[0], e[1], t, 1.05, 0.9, 3.3)
    # rear: arched windows between oriels, doors, balcony+stair east portion
    for x in (-12.5, -4.0, 3.0, 11.5):
        B.arch(n[0], n[1], (14.6-x)/30.5, 1.05, 4.65, 7.0)
    for x in (-12.5, -4.0, 11.5):
        B.door(n[0], n[1], (14.6-x)/30.5, w=1.05, h0=0.12, h1=2.7, transom=False)
    # rear balcony (east building centre x=7) + external stair descending west
    B.box("accent", 5.6, 8.4, 6.6, 7.7, 4.35, 4.5)
    B.box("accent", 5.6, 8.4, 7.58, 7.7, 5.3, 5.42)
    for i in range(9):
        B.box("accent", 5.2-i*0.44, 5.72-i*0.44, 6.75, 7.72, 3.95-i*0.46, 4.12-i*0.46)
    B.box("accent", 1.5, 5.7, 7.6, 7.72, 2.2, 2.32)  # stair handrail approx
    B.door(n[0], n[1], (14.6-7.0)/30.5, w=1.1, h0=4.5, h1=6.9, transom=False)
    # chimneys rear (rear photos)
    B.chimney(-13.5, 5.2, 7.4, 9.0, 0.8); B.chimney(12.8, 5.2, 7.4, 9.0, 0.8)
    B.chimney(-1.8, 5.4, 7.4, 8.8, 0.7)
    # 1-storey masonry addition, east side set back from front (footprint step)
    af = {"ae": ([17.6,-6.5],[17.6,6.5]), "as": ([14.6,-6.5],[17.6,-6.5]), "an": ([17.6,6.5],[14.6,6.5])}
    for seg in af.values():
        B.wall(seg[0], seg[1], 3.7, "wall")
        B.strip(seg[0], seg[1], 3.35, 3.7, "wall", 0.16)
        B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.06)
    g.quad("roof", P([14.6,-6.5],3.62), P([17.6,-6.5],3.62), P([17.6,6.5],3.62), P([14.6,6.5],3.62),
           u=2, v=4, normal=[0,1,0])
    for t in (0.25, 0.55, 0.85):
        B.rect(af["ae"][0], af["ae"][1], t, 1.5, 0.8, 2.9, mullions=1)
    B.door(af["as"][0], af["as"][1], 0.5, w=1.1, h0=0.12, h1=2.6, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Knowles Building", GERS, B,
      [0.48,0.33,0.26,1], [0.34,0.32,0.30,1], [0.20,0.24,0.28,1], PARAPET, 8.66,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Pair of 2-storey Commercial Italianate masonry buildings: corbeled cornice+sandstone coping/stringcourse, central entrance piers breaking cornice with Romanesque arched windows, storefronts with amethyst transoms+awnings, polygonal oriels front+rear, skylights, rear balcony/stair, 1-storey east masonry addition. Parapet 7.9/piers 8.66 by photo proportion; ML 6.07 rejected. Footprint northern protrusion is post-1929 rear garage, not modeled (flagged). No generator, no photo textures.",
      texture="brick")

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
        _repo / "models/montana/by-gers/8012a548-711b-42e5-b324-cde3d0b3ebaf/model.gltf",
        _here.parent / "models-by-gers/8012a548-711b-42e5-b324-cde3d0b3ebaf.gltf",
        _repo / "public/models/montana/87000608.gltf",
        _here / "model.gltf",
        _here / "87000608.gltf",
        _here / "8012a548-711b-42e5-b324-cde3d0b3ebaf.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 87000608 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 87000608 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
