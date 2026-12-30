#!/usr/bin/env python3
"""MANUAL bespoke: Edwards & McLellan Block (100007498), 101 S 1st St E
Malta, listed 2022-03-17. NPS PDFs Unknown Asset. Evidence: Historic
Montana item 3411 sign text + nomination photos viewed (1910 Enterprise
photo; Sep 2021 north+west elevations view SE, cornice detail, interior).
Evidence: 1910, Western Commercial, architect J.M. Montgomery, cream/buff
brick, 2-story corner block, retail + 10 second-story offices, 43ft plate
glass display windows, Chicago windows upper, flat arches, second-story
pilasters, recessed panels, green pressed-metal cornice, parapet panels
above, corner recessed entry with column, storefront wrapping NW corner,
west elevation long with 4-5 upper windows and mostly blank ground floor
with small doors at south end. FOOTPRINT FLAG MAJOR: Overture polygon
27x98m merged block extending south; model anchored at NW corner
(-9.7,50.6), 19m E-W x 22.5m N-S (south wall at polygon step y=28.1),
width estimated from photo/43ft glass. Heights: cornice 7.6 parapet 8.6
by photo; ML height 5.43 rejected for 2 tall stories. East/south unseen."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'771b3d57-9745-4aeb-9939-12f4f086179c','version':2,
  'outline':[[-107.872006,48.359366],[-107.872063,48.359366],[-107.872066,48.358679],[-107.871699,48.358678],[-107.871694,48.359569],[-107.872006,48.35957],[-107.872006,48.359366]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100007498", "771b3d57-9745-4aeb-9939-12f4f086179c"
X0,X1,Y0,Y1=-9.7,9.3,28.1,50.6   # west,east,south,north
CORNICE,PARAPET=7.6,8.6
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g; B.c=((X0+X1)/2,(Y0+Y1)/2)
    faces={"north":([X0,Y1],[X1,Y1]),"east":([X1,Y1],[X1,Y0]),
           "south":([X1,Y0],[X0,Y0]),"west":([X0,Y0],[X0,Y1])}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],PARAPET)
        B.strip(seg[0],seg[1],0,0.55,"trim",0.06)
        B.strip(seg[0],seg[1],CORNICE-0.55,CORNICE,"accent",0.22)   # green metal cornice
        B.strip(seg[0],seg[1],CORNICE,CORNICE+0.18,"accent",0.1)
    g.quad("roof",P([X0,Y0],8.35),P([X1,Y0],8.35),P([X1,Y1],8.35),P([X0,Y1],8.35),u=6,v=6,normal=[0,1,0])
    # parapet recessed panels (north + west, photo)
    for name,nb in [("north",4),("west",5)]:
        seg=faces[name]; L=19.0 if name=="north" else 22.5
        for i in range(nb):
            t=(i+0.5)/nb
            B.poly(seg[0],seg[1],t,L/nb-0.9,[(-.5,7.85),(.5,7.85),(.5,8.4),(-.5,8.4)],"wall",0.05)
    def chicago(seg,t,w=2.7):
        B.rect(seg[0],seg[1],t,w,4.55,6.75,mullions=2)
        B.poly(seg[0],seg[1],t,w+0.3,[(-.5,6.82),(.5,6.82),(.5,7.02),(-.5,7.02)],"trim",0.08)  # flat arch
        B.poly(seg[0],seg[1],t,w+0.3,[(-.5,4.32),(.5,4.32),(.5,4.5),(-.5,4.5)],"trim",0.08)    # sill
    n=faces["north"]; w=faces["west"]
    # north upper: 2 Chicago windows; pilasters
    for x in (-4.6,3.4): chicago(n,(x-X0)/19.0)
    for x in (-8.9,-0.6,7.6,8.9):
        B.poly(n[0],n[1],(x-X0)/19.0,0.6,[(-.5,0.55),(.5,0.55),(.5,7.05),(-.5,7.05)],"wall",0.09)
    # north storefront: plate glass bays + transom + green bulkhead; corner entry west end
    for x,ww in [(-1.2,6.4),(5.6,5.2)]:
        t=(x-X0)/19.0
        B.rect(n[0],n[1],t,ww,0.75,3.15,mullions=3)
        B.rect(n[0],n[1],t,ww,3.25,3.95,mullions=4)
        B.poly(n[0],n[1],t,ww,[(-.5,0.1),(.5,0.1),(.5,0.7),(-.5,0.7)],"accent",0.08)
    B.poly(n[0],n[1],( -6.9-X0)/19.0,3.6,[(-.5,3.25),(.5,3.25),(.5,3.95),(-.5,3.95)],"accent",0.07)
    # west upper: corner Chicago + 4 windows southward
    chicago(w,(46.8-Y0)/22.5,2.5)
    for y in (42.5,38.6,34.7,31.2):
        B.rect(w[0],w[1],(y-Y0)/22.5,1.5,4.6,6.7,mullions=1)
        B.poly(w[0],w[1],(y-Y0)/22.5,1.8,[(-.5,6.78),(.5,6.78),(.5,6.98),(-.5,6.98)],"trim",0.08)
    for y in (49.9,44.6,40.5,36.6,32.8,29.0):
        B.poly(w[0],w[1],(y-Y0)/22.5,0.6,[(-.5,0.55),(.5,0.55),(.5,7.05),(-.5,7.05)],"wall",0.09)
    # west storefront corner bay + recessed ground panels + south doors
    t=(47.6-Y0)/22.5
    B.rect(w[0],w[1],t,4.6,0.75,3.15,mullions=2)
    B.rect(w[0],w[1],t,4.6,3.25,3.95,mullions=3)
    B.poly(w[0],w[1],t,4.6,[(-.5,0.1),(.5,0.1),(.5,0.7),(-.5,0.7)],"accent",0.08)
    for y in (42.5,38.6,34.7):
        B.poly(w[0],w[1],(y-Y0)/22.5,2.9,[(-.5,0.8),(.5,0.8),(.5,3.6),(-.5,3.6)],"wall",0.045)
    for y in (30.6,29.3):
        B.door(w[0],w[1],(y-Y0)/22.5,w=0.95,h0=0.1,h1=2.5,transom=False)
    # corner recessed entry: diagonal door plane + column at NW corner
    B.door([X0+2.6,Y1],[X0,Y1-2.6],0.5,w=1.5,h0=0.1,h1=2.9,double=False,transom=True)
    B.column(X0+0.25,Y1-0.25,0.1,4.05,r=0.14,mat="accent")
    # east + south: plain, sparse windows inferred
    e=faces["east"]; s=faces["south"]
    for t in (0.25,0.5,0.75):
        B.rect(e[0],e[1],t,1.3,4.6,6.6,mullions=1)
        B.rect(s[0],s[1],t,1.3,4.6,6.6,mullions=1)
    B.door(s[0],s[1],0.5,w=1.2,h0=0.1,h1=2.6,transom=False)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Edwards & McLellan Block",GERS,B,
      [0.84,0.78,0.66,1],[0.36,0.34,0.32,1],[0.15,0.24,0.20,1],CORNICE,PARAPET,
      "Manual bespoke. NPS PDFs Unknown Asset; Historic Montana sign + nomination photos (1910 + 2021 N/W elevations) viewed. Cream brick 2-story corner block, Chicago windows, plate-glass corner storefront, green metal cornice 7.6m parapet 8.6m by photo (ML 5.43 rejected). Footprint 98m merged block - NW 19x22.5m modeled flagged. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/771b3d57-9745-4aeb-9939-12f4f086179c/model.gltf",
        _here.parent / "models-by-gers/771b3d57-9745-4aeb-9939-12f4f086179c.gltf",
        _repo / "public/models/montana/100007498.gltf",
        _here / "model.gltf",
        _here / "100007498.gltf",
        _here / "771b3d57-9745-4aeb-9939-12f4f086179c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 100007498 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 100007498 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
