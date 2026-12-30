#!/usr/bin/env python3
"""MANUAL bespoke: Detention Hospital (79001410), 325 E Gallatin, Livingston c.1900.
Read S7 (short) + Photo p.1 (caption p.2 'Elevation looking northwest', mostly
tree-obscured: gable end with upper window(s) over picket fence/retaining wall).
Evidence: 2-story brick, fat T-shaped plan, gable at each end, double-wythe
common running bond headers every 8th course, concrete foundations, 1-story
porch wood frame with concrete+window infill projects at front from short arm
of T, balcony originally on porch roof (balustrade removed, pieces preserved),
door opens onto it from upper room, 1-over-1 windows in brick flat-arch
openings, thick simply-molded raking cornices.
Footprint Esri hexagon 11.6x12.9m diagonal (provisional, low confidence):
model is the T in a rotated local frame (u=NE along main bar, v=NW rear;
front stem+porch toward SE/camera of photo) sized to footprint bbox - exact
polygon/T orientation inferred, flagged. Eave 5.85m Overture, ridge 7.46m
manifest total. Brick colour not stated; photo tone mid-dark -> red-brown."""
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
 {'gersId':'a9ba494a-7b85-498a-aae6-19277b2b126a','version':5,
  'outline':[[-110.5614304,45.6671139],[-110.5613244,45.6671649],[-110.5613894,45.6672309],[-110.5614624,45.6671959],[-110.5614404,45.6671729],[-110.5614734,45.6671569],[-110.5614304,45.6671139]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="79001410","a9ba494a-7b85-498a-aae6-19277b2b126a"
EAVE,RIDGE=5.85,7.46
EU=(0.83,0.56); EV=(-0.56,0.83)   # u NE, v NW
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g; B.c=(0,0)
    def walls(u0,u1,v0,v1,h,mat="wall",h0=0.0):
        for a,b in [(T(u0,v0),T(u1,v0)),(T(u1,v0),T(u1,v1)),(T(u1,v1),T(u0,v1)),(T(u0,v1),T(u0,v0))]:
            B.wall(a,b,h,mat,h0,0.0)
    def gable_u(u0,u1,v0,v1,eave,top,over=0.35):  # ridge along u
        vm=(v0+v1)/2
        g.quad("roof",P(T(u0-over,v0-over),eave),P(T(u1+over,v0-over),eave),P(T(u1+over,vm),top),P(T(u0-over,vm),top),u=4,v=2)
        g.quad("roof",P(T(u1+over,v1+over),eave),P(T(u0-over,v1+over),eave),P(T(u0-over,vm),top),P(T(u1+over,vm),top),u=4,v=2)
        for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,vm),top))
    def gable_v(u0,u1,v0,v1,eave,top,over=0.35):  # ridge along v, front gable at v0
        um=(u0+u1)/2
        g.quad("roof",P(T(u1+over,v0-over),eave),P(T(u1+over,v1+over),eave),P(T(um,v1+over),top),P(T(um,v0-over),top),u=3,v=2)
        g.quad("roof",P(T(u0-over,v1+over),eave),P(T(u0-over,v0-over),eave),P(T(um,v0-over),top),P(T(um,v1+over),top),u=3,v=2)
        for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(um,v),top))
    # main bar of T (rear, NW) + front stem (SE short arm)
    walls(-5.6,5.6,-0.6,3.9,0.6,"trim")
    walls(-5.6,5.6,-0.6,3.9,EAVE,"wall",0.6)
    gable_u(-5.6,5.6,-0.6,3.9,EAVE,RIDGE)
    walls(-2.3,2.3,-4.4,-0.6,0.6,"trim")
    walls(-2.3,2.3,-4.4,-0.6,EAVE,"wall",0.6)
    gable_v(-2.3,2.3,-4.4,1.6,EAVE,RIDGE)
    # raking cornice strips at eaves (front stem + main bar front)
    B.strip(T(-2.3,-4.4),T(2.3,-4.4),EAVE-0.3,EAVE,"trim",0.14)
    B.strip(T(-5.6,-0.6),T(-2.3,-0.6),EAVE-0.3,EAVE,"trim",0.14)
    B.strip(T(2.3,-0.6),T(5.6,-0.6),EAVE-0.3,EAVE,"trim",0.14)
    # 1-story enclosed front porch (concrete+window infill = trim walls, window bands)
    walls(-2.35,2.35,-6.0,-4.4,2.85,"trim")
    # porch roof = former balcony floor slab, no balustrade (removed)
    g.quad("roof",P(T(-2.6,-6.25),2.95),P(T(2.6,-6.25),2.95),P(T(2.6,-4.25),3.15),P(T(-2.6,-4.25),3.15),u=3,v=1)
    for t in (0.18,0.5,0.82):
        if t!=0.5: B.rect(T(-2.35,-6.0),T(2.35,-6.0),t,0.95,0.9,2.4,mullions=1)
    B.door(T(-2.35,-6.0),T(2.35,-6.0),0.5,w=1.05,h0=0.15,h1=2.45,transom=False)
    for s in (-1,1):
        B.rect(T(s*2.35,-6.0),T(s*2.35,-4.4),0.5,0.85,0.9,2.4,mullions=1)
    # upper door onto balcony + gable window (photo) on front stem
    B.door(T(-2.3,-4.4),T(2.3,-4.4),0.5,w=1.0,h0=3.15,h1=5.35,transom=False)
    B.rect(T(-2.3,-4.4),T(2.3,-4.4),0.5,0.85,6.15,7.0,mullions=0)
    for t in (0.18,0.82):
        B.rect(T(-2.3,-4.4),T(2.3,-4.4),t,0.85,3.6,5.3,mullions=0)
    # flat-arch 1/1 windows: main bar front wings, ends, rear (inferred regular)
    def win(a,b,t,h0=1.15,h1=2.75):
        B.rect(a,b,t,0.78,h0,h1,mullions=0)
        B.rect(a,b,t,0.98,h1+0.03,h1+0.22,mat="wall",trim=False,mullions=0)  # brick flat arch
    for seg in [(T(-5.6,-0.6),T(-2.3,-0.6)),(T(2.3,-0.6),T(5.6,-0.6))]:
        for t in (0.3,0.72):
            win(seg[0],seg[1],t); win(seg[0],seg[1],t,3.7,5.3)
    for seg in [(T(5.6,-0.6),T(5.6,3.9)),(T(-5.6,3.9),T(-5.6,-0.6))]:
        win(seg[0],seg[1],0.5); win(seg[0],seg[1],0.5,3.7,5.3)
        B.rect(seg[0],seg[1],0.5,0.8,6.1,6.95,mullions=0)  # gable window
    for t in (0.14,0.36,0.64,0.86):
        win(T(5.6,3.9),T(-5.6,3.9),t); win(T(5.6,3.9),T(-5.6,3.9),t,3.7,5.3)
    for s in (-1,1):  # stem side windows
        seg=(T(s*2.3,-4.4),T(s*2.3,-0.6))
        win(seg[0],seg[1],0.5); win(seg[0],seg[1],0.5,3.7,5.3)
    # chimney on main ridge (inferred; stoves in text) 
    c=T(3.4,1.65); yaw=math.atan2(-EU[1],EU[0])
    g.box("wall",[c[0],7.7,-c[1]],[0.7,1.5,0.7],yaw=yaw)
    g.box("trim",[c[0],8.42,-c[1]],[0.86,0.14,0.86],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Detention Hospital",GERS,B,[0.56,0.43,0.36,1],[0.32,0.30,0.29,1],
      [0.17,0.21,0.26,1],EAVE,8.49,
      "Manual bespoke from S7+Photo p.1 viewed (tree-obscured, looking northwest). 2-story brick fat-T, gable each end + front stem gable, enclosed 1-story front porch with balcony slab above (balustrade removed), upper balcony door, flat-arch 1/1 windows, eave 5.85 Overture ridge 7.46. Rotated T sized to provisional diagonal footprint (flagged). No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/a9ba494a-7b85-498a-aae6-19277b2b126a/model.gltf",
        _here.parent / "models-by-gers/a9ba494a-7b85-498a-aae6-19277b2b126a.gltf",
        _repo / "public/models/montana/79001410.gltf",
        _here / "model.gltf",
        _here / "79001410.gltf",
        _here / "a9ba494a-7b85-498a-aae6-19277b2b126a.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001410 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001410 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
