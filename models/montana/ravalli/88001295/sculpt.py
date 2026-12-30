#!/usr/bin/env python3
"""MANUAL Pine Apartments 804 S 4th Hamilton 1938 Art Moderne. Text+Photo p1 viewed looking SE. Stucco, concrete foundation/basement wells, symmetrical centre-entry, 1st floor horizontal, 2nd set back centre projection, flat roof coping, recessed entry 3-riser steps iron rail strap-hinge door 3 stepped lights, multi-lite fixed front windows, upper 3/1 pairs + centre single, two chimneys, side entry canopy. 804A-E address points inside footprint Overture 2026-12-16.0 13.9x13.8m. Garage rear not in footprint, not modeled. No generator."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, shutil
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'d9a37d6b-1d29-4fb6-8140-3fe023f004c1','version':2,
  'outline':[[-114.158699,46.2390298],[-114.1588246,46.2390222],[-114.1588099,46.2389046],[-114.1586437,46.2389146],[-114.1586497,46.2389625],[-114.1586758,46.238961],[-114.1586786,46.2389838],[-114.1586521,46.2389854],[-114.1586563,46.2390191],[-114.1586973,46.2390166],[-114.158699,46.2390298]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="88001295","d9a37d6b-1d29-4fb6-8140-3fe023f004c1"
def block(B,x0,x1,y0,y1,h,mat="wall",h0=0):
    B.c=((x0+x1)/2,(y0+y1)/2); c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
    for i in range(4): B.wall(c[i],c[(i+1)%4],h,mat,h0)
    return c
def finish(B,name,wall,roof,accent,eave,total,texture,note):
    (_REPO/"public/models/montana").mkdir(parents=True,exist_ok=True)
    r=write_model(REF,name,GERS,B,wall=wall,roof=roof,accent=accent,eave=eave,total=total,texture=texture,note=note)
    src=_REPO/"public/models/montana"/(REF+".gltf")
    dst=_REPO/"models/montana/ravalli/models-by-gers"/(GERS+".gltf")
    dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dst); src.unlink()
    print("published",dst)

def build():
    pts=[[3.0,7.0],[-6.7,6.1],[-5.5,-6.9],[7.3,-5.8],[6.8,-0.5],[4.8,-0.6],[4.6,1.9],[6.6,2.1],[6.3,5.8],[3.1,5.5]]
    B=Builder(pts)
    block(B,-5.8,6.4,-6.2,6.2,3.5)                    # 1st floor horizontal block
    B.box("trim",-6.0,6.6,-6.4,6.4,3.5,3.75)          # coping band
    block(B,-4.6,5.8,-4.9,4.9,5.95)                    # set-back 2nd floor
    B.box("roof",-4.85,6.05,-5.15,5.15,5.95,6.12)          # flat roof
    # JUDGE FIX: centre projection runs both floors (photo/text); entry was buried behind it
    block(B,-6.6,-4.6,-1.7,1.7,5.95)                   # centre projection W, both floors
    B.box("roof",-6.85,-4.4,-1.95,1.95,5.95,6.12)
    B.c=(0,0); fw=[[-5.8,-6.2],[-5.8,6.2]]            # west front t S->N
    for t in (0.18,0.82): B.rect(fw[0],fw[1],t,2.2,1.3,2.9,mullions=3) # multi-lite fixed
    pf=[[-6.6,-1.7],[-6.6,1.7]]
    B.door(pf[0],pf[1],0.5,w=1.05,h0=0.55,h1=2.75,transom=False)
    B.rect(pf[0],pf[1],0.5,1.3,3.05,3.35,mullions=2)  # PINE APTS plaque band
    B.steps(pf[0],pf[1],0.5,w=1.7,top=0.55,n=3)
    for s in (-1,1): B.column(-6.9,s*0.95,0.55,1.45,r=0.035,mat="accent") # iron rail posts
    B.c=(0.6,0); uw=[[-4.6,-4.9],[-4.6,4.9]]
    for t in (0.14,0.27,0.73,0.86): B.rect(uw[0],uw[1],t,0.8,4.3,5.8,mullions=2) # 3/1 pairs
    B.c=(-5.6,0); B.rect(pf[0],pf[1],0.5,0.8,4.3,5.8,mullions=2)    # centre single on projection
    for y in (-3.2,3.2): B.chimney(2.2,y,5.95,7.1,w=0.7,mat="wall") # two chimneys
    # side windows + basement wells + side canopy S
    B.c=(0,0); fs=[[-5.8,-6.2],[6.4,-6.2]]
    for t in (0.3,0.6,0.85): B.rect(fs[0],fs[1],t,1.0,1.3,2.8,mullions=2)
    for t in (0.25,0.75): B.rect(fs[0],fs[1],t,0.9,0.15,0.7,mullions=1)
    B.door(fs[0],fs[1],0.45,w=0.9,h0=0.3,h1=2.4,transom=False)
    B.box("accent",-0.6,1.4,-6.9,-6.1,2.55,2.7)       # tiny canopy
    fn=[[6.4,6.2],[-5.8,6.2]]
    for t in (0.3,0.6,0.85): B.rect(fn[0],fn[1],t,1.0,1.3,2.8,mullions=2)
    return B
if __name__=="__main__":
    finish(build(),"Pine Apartments",[0.84,0.80,0.72,1],[0.62,0.60,0.55,1],[0.25,0.24,0.23,1],3.5,7.5,"stucco","Manual bespoke Art Moderne stucco, symmetrical W front, setback 2nd floor, flat roof, 804A-E in footprint Overture 2026-12-16.0. Garage not in footprint. No generator.")


# --- county_package candidate ---
# Legacy sculpt.py writes its model to by-gers/ or county models-by-gers/,
# which pipeline.county_package does not reliably locate (it checks
# candidate.gltf first, then public/, then an unkeyed models-by-gers glob
# that can pick another building's model). Copy THIS building's model
# (keyed by its GERS id from README.md) to candidate.gltf so the package
# contains the correct geometry. Quality/held status unchanged.
if __name__ == "__main__":
    import re as _re
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _readme = (_here / "README.md").read_text(errors="ignore") if (_here / "README.md").exists() else ""
    _m = _re.search(r"gers_id:\s*'?([0-9a-f-]{36})", _readme)
    _gers = _m.group(1) if _m else None
    _srcs = []
    if _gers:
        _srcs += [_repo / "models/montana/by-gers" / _gers / "model.gltf",
                  _here.parent / "models-by-gers" / f"{_gers}.gltf"]
    _srcs.append(_repo / f"public/models/montana/{_here.name}.gltf")
    _cand = _here / "candidate.gltf"
    if _cand.exists():
        _cand.unlink()
    for _s in _srcs:
        if _s.exists():
            _cand.write_bytes(_s.read_bytes())
            break
