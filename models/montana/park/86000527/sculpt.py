#!/usr/bin/env python3
"""MANUAL bespoke model: Cooke City Store (86000527), 1886/enlarged 1907.
Read Section 7 (.cache-nrhp-text/86000527.txt) + viewed Photos PDF pp.1,3,5,
7,9 (exteriors; 11,13,15 interiors). NOT generic generator; no photo textures.
Evidence: 2-story rectangular wood frame, stone foundation, unembossed +
ashlar-patterned metal; originally ~50ft, 1907 enlarged ~twice length;
front perpendicular Main St (north end): central recessed entrance flanked
six-light fixed windows w/ painted transoms, small wooden cornice above
transoms, wooden panels below to sidewalk, vertical-board vestibule covering
recess to top of 1st floor, 2nd-story front unpatterned metal (photo: dark),
plastic/metal sign hanging between floors (photo: projecting perpendicular
sign center); west elevation ashlar metal front half both stories, rear half
wide horizontal metal panels, no 1st-floor windows, 2nd story five 2/2
double-hung two paired (photo p.3 shows 4 openings single/pair/pair/single
= 6 lights - FLAGGED text-vs-photo count disagreement, sculpted per photo),
wooden 'Cooke City Store' sign top near front; east plain metal, storefront
wraps NE corner one window width, two 2/2 paired centered 1st floor, two rear
entrances w/ transoms (one flanked 2/2, basement access), 2nd story three
2/2 front half + two 3-light fixed rear; south rear rolled tar paper, two
single-light fixed under slightly-overhanging bracketed roof (photo: false
front, roof slopes down to rear, bracketed cornice).
Footprint Overture/OSM parallelogram 9.96 x 30.5m (~100ft, matches 1907
doubling) rotated NW-SE; local u=west(-)..east(+), v=front/north(-15.25)..
rear/south(+15.25). Height: no Overture height (generic 9.0 rejected);
front parapet 7.9/rear eave 6.9 by photo ratio vs 9.96m front width.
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
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_common import Builder, footprint, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bd149156-e84d-4699-a41f-644ca9c92ccd','version':1,
  'outline':[[-109.9345959,45.0193703],[-109.934682,45.0193514],[-109.9345661,45.0190879],[-109.9344452,45.0191145],[-109.9345611,45.019378],[-109.9345959,45.0193703]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "86000527", "bd149156-e84d-4699-a41f-644ca9c92ccd"
pts, _ = footprint(GERS); B = Builder(pts)
E = (0.956, 0.295); S = (0.299, -0.954)   # local east / south axes in plan
def T(u, v): return [u*E[0]+v*S[0], u*E[1]+v*S[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=4, v=2)
FRONT_H, REAR_H = 7.9, 6.9
def top_at(v): return FRONT_H + (REAR_H-FRONT_H)*(v+15.25)/30.5
class F:
    """Facade in local coords: a,b are (u,v); s measured along a->b in metres."""
    def __init__(self, a, b, ref_uv):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.95, h0=4.7, h1=6.75, mullions=0, glass="accent"):
        # white-painted frame (photo) + glass
        B.rect(self.a, self.b, s/self.L, w+0.20, h0-0.07, h1+0.07, "trim", 0.055, self.ref)
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat=glass, trim=False, mullions=mullions, ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w, (h0+h1)/2-0.04, (h0+h1)/2+0.04, "trim", 0.095, self.ref)  # 2/2 meeting rail
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def door(self, s, w=1.0, h0=0.35, h1=2.6):
        B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, ref=self.ref, transom_h=0.45)
def build():
    # walls: front/rear rectangles, sides with sloping top (false front)
    B.wall(T(-4.98,-15.25), T(4.98,-15.25), FRONT_H, "wall", 0, 0, (0,0))
    B.wall(T(4.98,15.25), T(-4.98,15.25), REAR_H, "wall", 0, 0, (0,0))
    quad("wall", [(-4.98,-15.25,0),(-4.98,15.25,0),(-4.98,15.25,REAR_H),(-4.98,-15.25,FRONT_H)])  # west
    quad("wall", [(4.98,15.25,0),(4.98,-15.25,0),(4.98,-15.25,FRONT_H),(4.98,15.25,REAR_H)])      # east
    quad("roof", [(-5.15,-15.05,FRONT_H-0.38),(5.15,-15.05,FRONT_H-0.38),(5.15,15.5,REAR_H-0.12),(-5.15,15.5,REAR_H-0.12)])
    # bracketed cornice: front band + brackets, sloping side bands
    front = F((-4.98,-15.25),(4.98,-15.25),(0,-8))
    front.strip(FRONT_H-0.42, FRONT_H, "trim", 0.22); front.strip(0, 0.4, "trim", 0.06)
    for i in range(9): front.rect(0.7+i*1.08, 0.18, FRONT_H-0.78, FRONT_H-0.42, "trim", 0.20)
    for u in (-4.98, 4.98):
        quad("trim", [(u,-15.35,FRONT_H-0.34),(u,15.35,REAR_H-0.34),(u,15.35,REAR_H),(u,-15.35,FRONT_H)])
    # FRONT: dark unpatterned-metal upper, 3 tall 2/2 (photo p.1)
    front.rect(4.98, 9.96, 4.05, FRONT_H-0.42, "accent", 0.045)
    for s in (2.15, 4.98, 7.81): front.win(s, 0.95, 4.6, 7.15, glass="roof")
    # storefront: display windows, painted transoms, wood cornice, panels
    for s in (2.35, 7.61):
        front.rect(s, 3.3, 3.18, 3.92, "accent", 0.06)                    # painted transom
        front.win(s, 3.15, 1.02, 3.12, mullions=2, glass="roof")          # six-light fixed
        front.rect(s, 3.3, 0.40, 0.92, "trim", 0.07)                      # wooden panel below
    front.strip(3.92, 4.08, "trim", 0.14)                                 # small wooden cornice
    # recessed central entry + vertical-board vestibule
    front.rect(4.98, 1.7, 0.35, 3.92, "roof", 0.05)
    for i in range(5): front.rect(4.35+i*0.32, 0.07, 0.35, 3.92, "accent", 0.075)
    front.door(4.98, w=1.05, h0=0.35, h1=2.7)
    # projecting perpendicular sign between floors (photo), board only
    quad("trim", [(0.55,-15.35,3.55),(0.55,-17.15,3.55),(0.55,-17.15,4.95),(0.55,-15.35,4.95)])
    quad("accent", [(0.60,-15.45,3.75),(0.60,-17.05,3.75),(0.60,-17.05,4.75),(0.60,-15.45,4.75)])
    # raised boardwalk/platform + step
    quad("roof", [(-5.1,-16.85,0.36),(5.1,-16.85,0.36),(5.1,-15.2,0.36),(-5.1,-15.2,0.36)])
    B.wall(T(-5.1,-16.85), T(5.1,-16.85), 0.36, "trim", 0, 0, T(0,-8))
    # WEST (s from front): ashlar front half is wall texture; rear horizontal panels
    west = F((-4.98,-15.25),(-4.98,15.25),(0,0))
    west.rect(22.9, 15.2, 0.4, REAR_H-0.35, "wall", 0.04)                 # rear-half panels (darker)
    for i in range(6): west.rect(22.9, 15.2, 1.1+i*0.95, 1.18+i*0.95, "accent", 0.06)
    west.strip(0, 0.4, "trim", 0.06)
    west.rect(2.5, 3.6, 6.72, 7.42, "trim", 0.09)                         # 'Cooke City Store' sign board
    # upper windows per photo p.3: single, pair, pair, single; none on 1st floor
    west.win(5.3, 0.9, 4.85, 6.8)
    west.win(9.3, 0.82, 4.8, 6.7); west.win(10.5, 0.82, 4.8, 6.7)
    west.win(13.3, 0.82, 4.65, 6.5); west.win(14.5, 0.82, 4.65, 6.5)
    west.win(18.4, 0.9, 4.5, 6.3)
    # EAST (s from rear so ref/outward correct; s = 30.5 - dist-from-front)
    east = F((4.98,15.25),(4.98,-15.25),(0,0))
    east.strip(0, 0.4, "trim", 0.06)
    east.rect(15.25, 30.5, 0.4, 7.5, "wall", 0.03)                        # plain metal (smooth overlay)
    def ew(dist_front, *a, **k): east.win(30.5-dist_front, *a, **k)
    ew(1.1, 1.9, 1.02, 3.12, mullions=1, glass="roof")                    # storefront wrap at NE corner
    ew(14.6, 0.9, 1.35, 3.0); ew(15.65, 0.9, 1.35, 3.0)                   # paired centered 1st floor
    for d in (4.6, 8.2, 11.8): ew(d, 0.95, 4.85, 6.8)                     # three 2/2 front half upper
    for d in (22.5, 26.5): ew(d, 1.15, 5.15, 6.15, mullions=2)            # two 3-light fixed rear
    east.door(30.5-24.8, w=1.0); east.door(30.5-28.6, w=1.0)              # two rear entrances + transoms
    ew(23.55, 0.85, 1.35, 2.9); ew(26.05, 0.85, 1.35, 2.9)                # flanking basement-access door
    # REAR south: rolled tar paper, 2 single-light fixed under bracketed roof
    rear = F((4.98,15.25),(-4.98,15.25),(0,8))
    rear.rect(4.98, 9.96, 0.4, REAR_H-0.3, "accent", 0.045)
    rear.strip(REAR_H-0.34, REAR_H, "trim", 0.20); rear.strip(0, 0.4, "trim", 0.06)
    for i in range(8): rear.rect(0.8+i*1.2, 0.16, REAR_H-0.68, REAR_H-0.34, "trim", 0.18)
    rear.win(3.1, 0.85, 5.35, 6.25, glass="roof"); rear.win(6.86, 0.85, 5.35, 6.25, glass="roof")
    rear.door(8.6, w=0.95)                                                # rear door (photo p.5)
    # stovepipe near rear roof (photo p.3)
    p = T(-1.5, 10.5); B.g.cylinder("trim", [p[0], top_at(10.5)-0.1, -p[1]], 0.13, 1.0, segments=10)
    return B
def main():
    model = {"slug": REF, "name": "Cooke City Store", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.58,0.53,0.47,1], "roofColor": [0.36,0.34,0.32,1], "accentColor": [0.20,0.18,0.16,1],
             "eaveHeightM": REAR_H, "totalHeightM": FRONT_H,
             "heightNote": "Manual model from nomination Section 7 + Photos pp.1,3,5,7,9 viewed; false-front parapet 7.9m/rear eave 6.9m by photo ratio (no Overture height, generic 9.0 rejected); footprint 9.96x30.5m parallelogram. West upper windows sculpted per photo (6 lights/4 openings) vs text five - flagged."}
    bm.facade_texture = plain_texture("ashlar"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()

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
        _repo / "models/montana/by-gers/bd149156-e84d-4699-a41f-644ca9c92ccd/model.gltf",
        _here.parent / "models-by-gers/bd149156-e84d-4699-a41f-644ca9c92ccd.gltf",
        _repo / "public/models/montana/86000527.gltf",
        _here / "model.gltf",
        _here / "86000527.gltf",
        _here / "bd149156-e84d-4699-a41f-644ca9c92ccd.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 86000527 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 86000527 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
