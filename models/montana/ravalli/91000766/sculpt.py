#!/usr/bin/env python3
"""MANUAL Williams House 500 Fifth St Stevensville 1903 Queen Anne cottage 1st. Section7+Photo S viewed. Irregular plan combination hip/gable composition roof, clapboard rubble stone foundation, S facade gabled wing W half pent roof cottage window centre, open porch E half chamfered 4x4 posts 1/1 window entrance side of porch, W half-hexagonal gable bay pair+singles 1/1 cut-out brackets, NE frame addition hip clapboard, vergeboards. 500 address inside this footprint Overture 2026-12-16.0 12.8x16.7m; queue nearest ceff rejected = twin Stone House 416 (416 address inside ceff). No generator."""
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
 {'gersId':'1243891e-7abe-4e1c-bf01-352e31fa5a0b','version':2,
  'outline':[[-114.0870929,46.5066106],[-114.0870962,46.5064907],[-114.0869638,46.5064889],[-114.0869618,46.5065627],[-114.0869323,46.5065623],[-114.0869303,46.5066384],[-114.0870402,46.5066398],[-114.0870411,46.5066099],[-114.0870929,46.5066106]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000766","1243891e-7abe-4e1c-bf01-352e31fa5a0b"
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
    pts=[[-5.9,5.1],[-6.2,-8.1],[4.0,-8.3],[4.2,-0.1],[6.5,-0.2],[6.6,8.2],[-1.9,8.4],[-1.9,5.1]]
    B=Builder(pts)
    block(B,-5.2,3.9,-6.2,3.4,3.25)                   # main core
    B.hip(-5.2,3.9,-6.2,3.4,3.25,4.95,inset=3.0,over=0.45) # JUDGE FIX: 1-story cottage pitch per photo
    block(B,-5.2,-0.6,-8.2,-6.2,3.25)                 # W gabled wing S
    B.gable(-5.2,-0.6,-8.2,-5.4,3.25,4.65,axis="y",over=0.35)
    B.box("roof",-0.75,-0.35,-8.3,-6.1,2.95,3.25)     # pent roof separator
    block(B,3.9,6.4,0.2,8.2,2.95)                     # NE addition
    B.hip(3.9,6.4,0.2,8.2,2.95,4.0,inset=1.7,over=0.35)
    # stone foundation band
    B.c=(-0.6,-1.4)
    for a,b in [([-5.2,-6.2],[3.9,-6.2]),([-5.2,-8.2],[-0.6,-8.2])]:
        B.strip(a,b,0,0.55,"accent",0.07)
    # open porch E half of S facade
    block(B,-0.6,3.9,-8.2,-6.2,0.55,mat="trim")
    for x in (-0.3,1.7,3.6): B.column(x,-7.95,0.55,2.85,r=0.09,square=True) # chamfered 4x4
    B.box("roof",-0.85,4.15,-8.45,-6.0,2.85,3.05)      # porch roof
    B.c=(-0.6,-1.4); fs=[[-5.2,-6.2],[3.9,-6.2]]
    B.rect(fs[0],fs[1],0.72,0.95,1.15,2.75,mullions=1)
    B.door(fs[0],fs[1],0.52,w=0.95,h0=0.55,h1=2.65,transom=False)
    B.c=(-2.9,-7.2); fw_=[[-5.2,-8.2],[-0.6,-8.2]]
    B.rect(fw_[0],fw_[1],0.5,1.25,1.05,2.7,mullions=1) # cottage window wing centre
        # W half-hexagonal bay
    block(B,-6.2,-5.2,-3.4,0.6,2.9)
    B.gable(-6.4,-4.9,-3.6,0.8,2.9,3.8,axis="x",over=0.25)
    B.c=(-5.7,-1.4); fb=[[-6.2,0.6],[-6.2,-3.4]]
    for t in (0.38,0.62): B.rect(fb[0],fb[1],t,0.8,1.1,2.65,mullions=1)
    # JUDGE FIX: no chimney in text/photo - removed invented chimney
    return B
if __name__=="__main__":
    finish(build(),"Williams House",[0.82,0.78,0.68,1],[0.36,0.33,0.30,1],[0.45,0.40,0.35,1],3.25,4.95,"clapboard","Manual bespoke Queen Anne cottage, W gable wing+pent roof, E open porch, W half-hex bay, NE hip addition; 500 in footprint Overture 2026-12-16.0, twin 416 rejected. No generator.")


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
