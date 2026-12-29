#!/usr/bin/env python3
"""MANUAL bespoke: Headquarters Building and Daily Company Annex (96000547), Missoula.
Read S7 + Photos pp.1,3,5,7,9,11 viewed (captions 2,4,6,8,10,12).
Two adjoining 2-story brick buildings on W Front St, north facades:
east = 1888 Headquarters (Italianate): 4 upper double-hung windows w/
triangular pediment hoods + stained-glass edging, pilasters enframing
windows capped by ornamental blocks, semicircular pediment at center of
cornice, arcaded/bracketed cornice, storefront w/ recessed center
entrance, large windows w/ glass-block transoms, fluted square cast-iron
columns, bracketed secondary cornice between stories, offset upper-level
doorway. West = 1916-17 Daily Annex: brick pilasters sides+center,
bipartite symmetrical facade, banded window groups (1/1 double-hung
flanking large fixed center) each half, storefront glass + glass-block
transoms, plain parapet w/ paired vertical brick string courses, low
pilaster caps. Rear (south): planar walls, segmental windows, basement
loading doors, rubblestone foundation. East wall blank brick, roofline
steps down to rear. Footprint: Overture polygon 33m NE frontage x ~33m
deep square mass (text: 'basic square mass') used as-is, split at front
midpoint annex(west)/Headquarters(east); SW notch retained.
Parapet 9.0m (class default in manifest, photo-consistent), pediment 10.1m.
No generator, no photo textures."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual'))); sys.path.insert(0,str((_REPO / 'pipeline')))
from manual_lib import footprint, write_model, P
from manual_common import Builder, render
ROOT=_REPO
REF,GERS="96000547","12997ca3-ef53-4205-bf25-2a5b5f2b6c16"
PARAPET=9.0
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    # pts order: S corner, SE front, NW front, W, notch, notch
    S,SE,NW,W,N1,N2=[list(p) for p in pts]
    M=[(SE[0]+NW[0])/2,(SE[1]+NW[1])/2]
    front_hq=(M,SE); front_an=(NW,M)
    # main mass walls (front split handled below for ornament heights)
    for a,b in [(SE,S),(S,N2),(N2,N1),(N1,W),(W,NW)]:
        B.wall(a,b,8.55,"wall",0,0)
        B.strip(a,b,0,0.8,"trim",0.07)       # stone/rubble base
        B.strip(a,b,8.25,8.55,"wall",0.16)   # plain cornice
    for a,b in [front_hq,front_an]:
        B.wall(a,b,PARAPET,"wall",0,0); B.strip(a,b,0,0.55,"trim",0.07)
    B.roof_slab(pts,7.95,"roof",inset=0.03)
    def tri_pediment(a,b,t,w,h):
        n,L=B.outward(a,b); d=[(b[0]-a[0])/L,(b[1]-a[1])/L]
        cx=a[0]+(b[0]-a[0])*t+n[0]*0.16; cy=a[1]+(b[1]-a[1])*t+n[1]*0.16
        p1=[cx-d[0]*w/2,cy-d[1]*w/2]; p2=[cx+d[0]*w/2,cy+d[1]*w/2]
        g.triangle("trim",P(p1,h),P(p2,h),P([cx,cy],h+0.42))
        B.rect(a,b,t,w, h-0.14,h,"trim",0.16)
    # --- Headquarters (east half of front)
    a,b=front_hq
    for t in (0.04,0.27,0.5,0.73,0.96):      # pilasters enframing windows
        B.pilaster(a,b,t,0.55,4.35,8.35,"wall",0.15)
        B.rect(a,b,t,0.7,8.35,8.72,"trim",0.20)  # ornamental block caps
    for t in (0.155,0.385,0.615,0.845):
        B.arch(a,b,t,1.15,5.15,7.55,ref=None)    # tall upper windows
        tri_pediment(a,b,t,1.65,7.72)            # triangular pediment hood
        B.disc(a,b,t,0.95,8.22,"accent",0.14)    # semicircular attic light (photo)
    # arcaded cornice + central semicircular pediment
    B.strip(a,b,8.55,8.78,"trim",0.24); B.dentils(a,b,8.30,spacing=0.55)
    B.strip(a,b,8.78,PARAPET,"wall",0.16)
    B.disc(a,b,0.5,2.3,PARAPET+0.15,"wall",0.18,seg=18)
    B.disc(a,b,0.5,1.7,PARAPET+0.15,"trim",0.22,seg=18)
    B.rect(a,b,0.5,2.5,PARAPET-0.25,PARAPET+0.18,"wall",0.20)
    # storefront: cast-iron columns, glass, transoms, secondary cornice
    B.strip(a,b,4.05,4.35,"trim",0.30); B.dentils(a,b,3.82,spacing=0.5)
    for t in (0.06,0.30,0.70,0.94):
        n,L=B.outward(a,b); cx=a[0]+(b[0]-a[0])*t+n[0]*0.22; cy=a[1]+(b[1]-a[1])*t+n[1]*0.22
        B.column([cx,cy],0.13,0.35,4.05,"accent",seg=10)
    for t in (0.18,0.82):
        B.window(a,b,t,3.4,0.65,3.15,mullions=2)
        B.rect(a,b,t,3.4,3.25,3.78,"trim",0.09)  # glass-block transom
    B.door(a,b,0.5,w=1.7,h0=0.25,h1=3.15,transom_h=0.6)
    B.door(a,b,0.965,w=0.85,h0=0.25,h1=2.9)      # offset upper-level doorway (east end)
    B.steps(a,b,0.5,w=2.2,top=0.25,nsteps=2)
    # --- Daily Annex (west half)
    a,b=front_an
    for t in (0.03,0.97):
        B.pilaster(a,b,t,0.7,0.55,8.55,"wall",0.16)
    B.pilaster(a,b,0.5,0.7,4.3,8.55,"wall",0.16)  # centre pilaster above entry
    for t in (0.03,0.5,0.97):
        B.rect(a,b,t,0.95,8.55,8.85,"trim",0.20) # low pilaster caps
    B.strip(a,b,8.55,8.85,"wall",0.12)
    for t in (0.25,0.75):  # bipartite banded window groups + string courses
        B.window(a,b,t,3.6,5.3,7.35,mullions=2)
        B.rect(a,b,t-0.085,0.22,7.55,8.5,"wall",0.14)
        B.rect(a,b,t+0.085,0.22,7.55,8.5,"wall",0.14)
        B.window(a,b,t,4.6,0.65,3.15,mullions=3)
        B.rect(a,b,t,4.6,3.25,3.78,"trim",0.09)
    B.strip(a,b,4.0,4.3,"wall",0.20)
    B.door(a,b,0.5,w=1.5,h0=0.25,h1=3.15,transom_h=0.6)
    B.steps(a,b,0.5,w=2.0,top=0.25,nsteps=2)
    # --- rear (south) elevations: segmental windows, loading doors, rubble base
    rear=[(S,N2),(N2,N1)]
    for a,b in rear:
        for t in (0.2,0.45,0.7,0.9):
            B.arch(a,b,t,1.05,5.5,7.4); B.arch(a,b,t,1.05,2.6,4.4)
        B.door(a,b,0.32,w=2.4,h0=0.1,h1=2.3)
        B.door(a,b,0.78,w=1.2,h0=0.1,h1=2.3)
    # west wall few windows; east wall blank per text
    for t in (0.3,0.6):
        B.arch(W,NW,t,1.0,5.5,7.3)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Headquarters Building and Daily Company Annex",GERS,B,
      [0.52,0.34,0.27,1],[0.32,0.30,0.28,1],[0.14,0.17,0.19,1],PARAPET,10.15,
      "Manual bespoke from S7 + Photos pp.1,3,5,7,9,11. East Headquarters: pilasters, pediment-hooded upper windows, semicircular attic lights + central semicircular cornice pediment, cast-iron storefront columns, glass-block transoms, bracketed secondary cornice. West Daily Annex: bipartite pilaster facade, banded window groups, plain parapet string courses. Rear segmental windows/loading doors/rubble base; east wall blank. Overture square-mass footprint used, front split at midpoint. Parapet 9.0m, pediment 10.15m. No generator, no photo textures.",
      texture="brick")
    import os
    if os.environ.get("RENDER"):
        n=os.environ["RENDER"]; d=ROOT/"public/data/nrhp-enrich/manual-review"
        cols={"wall":(0.52,0.34,0.27),"roof":(0.32,0.30,0.28),"trim":(0.85,0.80,0.70),"accent":(0.14,0.17,0.19)}
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}.png",-58,12,72,(0,4,0),cols)
        render(ROOT/f"public/models/montana/{REF}.gltf",d/f"{REF}-render{n}-rear.png",125,13,72,(0,4,0),cols)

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
        _repo / "models/montana/by-gers/12997ca3-ef53-4205-bf25-2a5b5f2b6c16/model.gltf",
        _here.parent / "models-by-gers/12997ca3-ef53-4205-bf25-2a5b5f2b6c16.gltf",
        _repo / "public/models/montana/96000547.gltf",
        _here / "model.gltf",
        _here / "96000547.gltf",
        _here / "12997ca3-ef53-4205-bf25-2a5b5f2b6c16.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96000547 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96000547 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
