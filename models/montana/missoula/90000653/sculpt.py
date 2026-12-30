#!/usr/bin/env python3
"""MANUAL bespoke: Gleim Building (90000653), Missoula, 265 W Front St.
Read S7 + Photos pp.1,3. 1893 two-story stretcher-bond brick vernacular
Romanesque, two bays, flat roof behind stepped parapet, plain sheet-metal
cornice w/ checkerboard headers, brick pilasters w/ capitals defining bays
+ corners, heavy Romanesque arches w/ raised headers, corbelled belt course
at arch bases, 1-ft checkerboard belt course between floors, oak 1/1
windows, fanlight bisected by vertical mullion, rusticated granite sills,
west ground bay arched window, recessed double-oak-door entry divided by
brick column w/ transoms + granite '1893/1988' plaque, blank stretcher-bond
sides, rear concrete-block addition + 2-story wood deck (photo p.3).
Footprint rotated rectangle 18.4x8.1m: facade = NE short side (8.1m, photo
proportion), depth incl. rear addition/deck. Model main 8.1x12 + rear
addition/deck to ~18 depth. Height 9.0 manifest class-default kept
(parapet 8.6, stepped center 9.0). Local x along facade, y to front;
rotated -47.5deg in plan so front faces NE to W Front St.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa','version':1,
  'outline':[[-113.9979696,46.8712888],[-113.9977952,46.8714057],[-113.997874,46.8714559],[-113.9980414,46.8713453],[-113.9979696,46.8712888]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "90000653", "eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa"
EAVE, TOP = 8.6, 9.0

def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    def walls(x0,x1,y0,y1,h0,h1,mat="wall"):
        ref=[(x0+x1)/2,(y0+y1)/2]
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h1,mat,h0,0.0,ref)
        return ref
    # main block x[-4.05,4.05] y[-3,9] (front y=9), concrete foundation
    walls(-4.05,4.05,-3,9,0,0.5,"trim")
    refM=walls(-4.05,4.05,-3,9,0.5,EAVE)
    front=([-4.05,9],[4.05,9])
    # parapet: front stepped (raised center), sides/back plain; flat roof
    B.strip(front[0],front[1],EAVE,TOP-0.25,"wall",0.02,refM)
    B.strip([-1.6,9],[1.6,9],TOP-0.25,TOP,"wall",0.05,refM)
    for a,b in [([4.05,9],[4.05,-3]),([4.05,-3],[-4.05,-3]),([-4.05,-3],[-4.05,9])]:
        B.strip(a,b,EAVE,TOP-0.25,"wall",0.02,refM)
    B.roof_slab([[-3.9,-2.85],[3.9,-2.85],[3.9,8.85],[-3.9,8.85]],EAVE-0.15)
    # sheet-metal cornice + checkerboard header band under it (front)
    B.strip(front[0],front[1],8.28,8.6,"trim",0.18,refM)
    for i in range(26):
        if i%2==0:
            B.rect(front[0],front[1],(i+0.5)/26,0.3,7.92,8.24,"accent",0.1,refM)
    # pilasters: corners + center, capitals dividing stories
    for t in (0.045,0.5,0.955):
        B.pilaster(front[0],front[1],t,0.62,0.5,4.35,"wall",0.16,refM)
        B.pilaster(front[0],front[1],t,0.62,4.35,8.28,"wall",0.16,refM)
    # checkerboard belt course between floors (1 ft) + corbelled arch-base course
    B.strip(front[0],front[1],4.18,4.5,"trim",0.1,refM)
    for i in range(26):
        if i%2==1:
            B.rect(front[0],front[1],(i+0.5)/26,0.3,4.2,4.48,"accent",0.14,refM)
        # upper Romanesque arches both bays, fanlight mullion, granite sills
    for t in (0.2725,0.7275):
        B.arch(front[0],front[1],t,2.25,4.62,7.85,ref=refM,mullion=True)
        B.rect(front[0],front[1],t,2.25,6.55,6.68,"trim",0.11,refM)  # fanlight bar
        B.rect(front[0],front[1],t,2.6,4.42,4.62,"trim",0.16,refM)   # rusticated sill
    # ground east bay (photo right) arched window
    B.arch(front[0],front[1],0.2725,2.25,1.05,3.95,ref=refM,mullion=True)
    B.rect(front[0],front[1],0.2725,2.25,2.95,3.08,"trim",0.11,refM)
    B.rect(front[0],front[1],0.2725,2.6,0.85,1.05,"trim",0.16,refM)
    # ground west bay: recessed double doors divided by brick column
    B.rect(front[0],front[1],0.7275,2.5,0.5,4.05,"accent",0.06,refM)  # recess shadow
    for t in (0.64,0.815):
        B.door(front[0],front[1],t,w=1.0,h0=0.5,h1=3.15,ref=refM,transom_h=0.55)
    B.pilaster(front[0],front[1],0.7275,0.34,0.5,4.05,"wall",0.14,refM,capital=False)
    B.rect(front[0],front[1],0.7275,1.15,4.55,4.85,"trim",0.12,refM)  # granite plaque 1893/1988
    # blank sides (text): only belt/cornice returns
    for a,b in [([4.05,9],[4.05,-3]),([-4.05,-3],[-4.05,9])]:
        B.strip(a,b,8.28,8.6,"trim",0.12,refM)
        B.strip(a,b,4.18,4.5,"trim",0.07,refM)
    # rear: large oak double doors both stories (text)
    rear=([-4.05,-3],[4.05,-3])
    B.door(rear[0],rear[1],0.68,w=1.7,h0=0.5,h1=3.1,ref=refM,transom_h=0.4)
    B.door(rear[0],rear[1],0.68,w=1.7,h0=4.6,h1=7.2,ref=refM,transom_h=0.4)
    B.window(rear[0],rear[1],0.25,1.1,5.0,7.0,ref=refM)
    # rear concrete-block addition (west half) + 2-story wood deck (p.3)
    refA=walls(-4.05,-0.6,-7.2,-3,0,5.6,"trim")
    B.roof_slab([[-3.95,-7.1],[-0.7,-7.1],[-0.7,-3.1],[-3.95,-3.1]],5.62)
    B.window([-4.05,-7.2],[-0.6,-7.2],0.5,1.3,3.6,5.0,ref=refA)
    B.door([-0.6,-7.2],[-0.6,-3],0.35,w=0.95,h0=0.4,h1=2.6,ref=refA)
    # deck east half behind main: posts, floors, railings, lattice skirt
    for x in (0.2,2.0,3.8):
        for y in (-6.9,-3.4):
            B.box_at([x,y],(0.18,7.6,0.18),3.8,"trim")
    for hh in (3.55,7.35):
        B.box_at([2.0,-5.15],(4.1,0.18,3.9),hh,"roof")
        # railing: top rail + balusters on rear/east edges
        B.strip([0.0,-7.05],[4.0,-7.05],hh+0.95,hh+1.08,"trim",0.0,[2,-5])
        B.strip([4.0,-7.05],[4.0,-3.3],hh+0.95,hh+1.08,"trim",0.0,[2,-5])
        for i in range(15):
            B.box_at([0.1+i*0.27,-7.05],(0.05,0.95,0.05),hh+0.55,"trim")
        for i in range(13):
            B.box_at([4.0,-6.95+i*0.29],(0.05,0.95,0.05),hh+0.55,"trim")
    for i in range(14):  # lattice skirt slats ground level rear
        B.box_at([0.15+i*0.28,-7.05],(0.07,3.3,0.07),1.75,"trim")
    # exterior stair to addition roof/deck (p.3 right)
    for i in range(8):
        B.box_at([-0.25,-7.6+i*0.42],(0.95,0.16,0.44),0.45+i*0.42,"trim")
    # rotate -47.5deg plan: front (+y local) faces NE
    th=math.radians(-47.5); c,s=math.cos(th),math.sin(th)
    for bucket in g.materials.values():
        for key in ("positions","normals"):
            v=bucket[key]
            for i in range(0,len(v),3):
                X,Z=v[i],v[i+2]
                v[i]=X*c+Z*s; v[i+2]=-X*s+Z*c
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Gleim Building","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.52,0.30,0.24,1],"roofColor":[0.30,0.29,0.28,1],"accentColor":[0.14,0.16,0.19,1],
      "eaveHeightM":EAVE,"totalHeightM":TOP,
      "heightNote":"Manual from S7+photos pp.1,3; parapet 8.6/stepped 9.0 (manifest class-default 9.0 kept). Footprint depth incl rear addition/deck; facade 8.1m NE short side."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()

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
        _repo / "models/montana/by-gers/eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa/model.gltf",
        _here.parent / "models-by-gers/eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa.gltf",
        _repo / "public/models/montana/90000653.gltf",
        _here / "model.gltf",
        _here / "90000653.gltf",
        _here / "eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000653 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000653 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
