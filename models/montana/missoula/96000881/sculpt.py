#!/usr/bin/env python3
"""MANUAL bespoke: Bluebird Building (96000881), Missoula, 220-224 N Higgins.
Sculpted from nomination S7 (.cache-nrhp-text/96000881.txt) + Photos PDF
pp.1,3,5,7,9,11 viewed (captions 2,4,6,8,10,12; interiors 13-19),
cache-first, no NPS fetch. NOT generic generator, no photo textures.
Evidence: 2-story brick+wood-frame commercial, flat roof, symmetrical
ornamented facade, rectangular E/W plan between similar buildings N+S,
two entrance doors centered in recessed alcove, 2nd-floor entrance
offset north, full-height display windows flanking to 2nd-floor height,
decorative tin facade 1898 from 2nd level: bracketed cornice at parapet,
raised relief panels between windows, two pairs 2nd-floor 1/1 windows
symmetrical; 1992 restoration: wood display windows transom above,
recessed wood panels below, wood full-lite doors, tin repaired, facade
painted. North 30ft of lots 11-14 Block B Higgins Addition.
Photos: p.11 straight front (4 windows 2 pairs, relief panels, bracket
cornice, recessed double-door alcove, angled displays, sign band);
p.7/p.9 obliques; p.5 street; p.1/p.3 are the NEIGHBORING Higgins Block
(3-story, corner turret+dome, spire) -- NOT Bluebird, not modeled.
FOOTPRINT MISMATCH SEVERE, FLAGGED: matched OSM polygon 35.8x30m is the
whole Higgins Block + Bluebird frontage; Overture height 11.26m is the
3-story neighbor. Bluebird proper is the NW 30ft (9.14m) strip of that
frontage, ~7.85m parapet by photo. Model sculpts ONLY that strip,
rooted at polygon NW front corner; rest of polygon left empty.
Local x=SE along Higgins front (0..9.14), y=NE depth (0..27.5)."""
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'9fca79ca-0bf4-4724-b1a9-11816fd9715c','version':2,
  'outline':[[-113.9942175,46.8714677],[-113.9943739,46.8712184],[-113.9939434,46.8710878],[-113.9937859,46.8713431],[-113.9942175,46.8714677]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model
REF, GERS = "96000881", "9fca79ca-0bf4-4724-b1a9-11816fd9715c"
THETA = math.radians(-23.8)
ORIGIN = (-22.41,-6.69)      # polygon NW front corner (plan m, centroid origin)
W,D,PARAPET = 9.14,27.5,7.85
def place(B):
    c,s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        pos,nor = bucket["positions"],bucket["normals"]
        for i in range(0,len(pos),3):
            px,py = pos[i],-pos[i+2]
            pos[i] = px*c-py*s+ORIGIN[0]; pos[i+2] = -(px*s+py*c+ORIGIN[1])
            px,py = nor[i],-nor[i+2]
            nor[i],nor[i+2] = px*c-py*s,-(px*s+py*c)
def build():
    pts,_ = footprint(GERS)
    B = Builder([[0,0],[W,0],[W,D],[0,D]]); g=B.g
    def box(mat,x0,x1,y0,y1,h0,h1):
        g.box(mat,[(x0+x1)/2,(h0+h1)/2,-(y0+y1)/2],[abs(x1-x0),h1-h0,abs(y1-y0)])
    F=([0,0],[W,0]); R=([W,D],[0,D]); NW=([0,D],[0,0]); SE=([W,0],[W,D])
    # party/side + rear brick walls (plain, between neighbors), flat roof
    for a,b in (NW,SE,R):
        B.wall(a,b,7.45,"wall",0,0)
        B.strip(a,b,7.45,7.70,"wall",0.08)
    box("roof",0,W,0,D,7.30,7.48)
    # front wall above storefront: painted tin facade from 2nd level
    B.wall(F[0],F[1],7.35,"wall",4.28,0)
    B.strip(F[0],F[1],4.28,4.78,"trim",0.10)            # sign/frieze band
    B.strip(F[0],F[1],4.78,4.95,"wall",0.06)
    # bracketed cornice at parapet
    B.strip(F[0],F[1],7.02,7.30,"trim",0.16)
    B.strip(F[0],F[1],7.30,PARAPET,"trim",0.24)
    for i in range(12):
        B.rect(F[0],F[1],(i+0.5)/12,0.18,6.80,7.04,"trim",0.20)  # brackets
    # pilasters + raised relief panels between/around window pairs
    for x in (0.28,4.57,W-0.28):
        B.pilaster(F[0],F[1],x/W,0.42,4.95,7.02,mat="wall",off=0.13)
    for x in (1.05,4.57,8.09):
        B.rect(F[0],F[1],x/W,0.95,5.05,6.85,"wall",0.05)
        B.rect(F[0],F[1],x/W,0.68,5.28,6.62,"trim",0.08)
    # two pairs of 1/1 second-floor windows, symmetrical
    for cx in (2.28,6.86):
        for dx in (-0.52,0.52):
            B.window(F[0],F[1],(cx+dx)/W,0.78,5.18,6.88)
    # ---- storefront (1992 restoration of 1898): piers, displays, alcove ----
    for x0,x1 in ((0,0.62),(W-0.62,W)):
        box("trim",x0,x1,-0.06,0.10,0,4.28)             # end piers
    box("trim",0,W,-0.05,0.08,4.05,4.28)                # storefront head
    # display windows flanking, bulkhead recessed wood panels below, transom
    for x0,x1 in ((0.62,3.30),(5.84,8.52)):
        cx=(x0+x1)/2
        B.rect(F[0],F[1],cx/W,x1-x0,0.72,3.52,"accent",0.05)
        for t in (x0+0.45,x0+1.35,x0+2.25):
            if t<x1-0.2: B.rect(F[0],F[1],t/W,0.09,0.72,3.52,"trim",0.08)
        B.rect(F[0],F[1],cx/W,x1-x0,3.60,4.02,"accent",0.05)   # transom
        B.rect(F[0],F[1],cx/W,x1-x0,3.52,3.62,"trim",0.08)
        B.rect(F[0],F[1],cx/W,x1-x0-0.25,0.10,0.62,"wall",0.07) # bulkhead panel
        B.rect(F[0],F[1],cx/W,x1-x0,0,0.10,"trim",0.08)
    # recessed central alcove: angled display cheeks + paired full-lite doors
    alc=1.15
    for a,b in [([3.30,0],[3.95,alc]),([5.19,alc],[5.84,0])]:
        B.wall(a,b,4.05,"trim",0,0,ref=[4.57,10])
        B.rect(a,b,0.5,0.85,0.75,3.45,"accent",0.06,ref=[4.57,10])
    B.wall([3.95,alc],[5.19,alc],4.05,"trim",0,0,ref=[4.57,10])
    B.door([3.95,alc],[5.19,alc],0.5,w=1.15,h0=0.05,h1=2.75,ref=[4.57,10])
    B.rect([3.95,alc],[5.19,alc],0.5,1.15,2.85,3.55,"accent",0.06,ref=[4.57,10])  # alcove transom
    box("trim",3.30,5.84,0,alc,3.95,4.10)               # alcove soffit
    # 2nd-floor entrance offset north (NW end, x small): narrow door in pier
    B.door(F[0],F[1],0.31/W,w=0.48,h0=0.05,h1=2.55)
    B.rect(F[0],F[1],0.5,3.4,4.42,4.66,"accent",0.13)  # sign band (lettering not modeled)
    # rear + side small windows (unseen elevations, labeled inference)
    for t in (0.25,0.5,0.75):
        B.window(R[0],R[1],t,0.95,5.0,6.7); B.window(R[0],R[1],t,0.95,1.2,3.0)
    B.door(R[0],R[1],0.88,w=0.95,h0=0.1,h1=2.5)
    for a,b in (NW,SE):
        for t in (0.72,0.88): B.window(a,b,t,0.9,5.0,6.6)
    place(B); return B
if __name__=="__main__":
    write_model(REF,"Bluebird Building",GERS,build(),
      [0.62,0.52,0.44,1],[0.32,0.30,0.29,1],[0.15,0.19,0.23,1],7.35,PARAPET,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. 2-story tin-facade commercial: bracketed cornice, relief panels, 2 pairs 2nd-floor windows, recessed alcove paired doors, display windows+transoms. FOOTPRINT MISMATCH SEVERE: matched polygon is whole Higgins Block+Bluebird (35.8m frontage, 11.26m neighbor height); model is only NW 30ft/9.14m Bluebird strip, parapet 7.85m. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/9fca79ca-0bf4-4724-b1a9-11816fd9715c/model.gltf",
        _here.parent / "models-by-gers/9fca79ca-0bf4-4724-b1a9-11816fd9715c.gltf",
        _repo / "public/models/montana/96000881.gltf",
        _here / "model.gltf",
        _here / "96000881.gltf",
        _here / "9fca79ca-0bf4-4724-b1a9-11816fd9715c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96000881 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96000881 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
