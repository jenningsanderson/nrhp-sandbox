#!/usr/bin/env python3
"""MANUAL Cochran House 3713 East Side Hwy Stevensville 1913 Craftsman. Section7+Photo W/S viewed. 1.5st side-gable parallel street, low wide shed dormer, full-width engaged porch S solid shingle balustrade square 6x6 posts brackets, exposed rafters, shingle to sill/clapboard above, symmetrical S centre door flanked pairs 9/1, exterior brick chimney W with 9-light windows, N addition shed dormer interior chimney. Modern 4051 in footprint Overture 2026-12-16.0 11x14.5m; middle of trio, queue nearest rejected (Harrington). No generator."""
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
 {'gersId':'01ef1858-dbab-456a-8fe1-f565f2a90584','version':2,
  'outline':[[-114.0839417,46.5130215],[-114.0840532,46.5130242],[-114.0840547,46.5129941],[-114.0840834,46.5129948],[-114.0840852,46.5129592],[-114.0840634,46.5129587],[-114.0840666,46.5128957],[-114.0839483,46.5128928],[-114.0839417,46.5130215]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000732","01ef1858-dbab-456a-8fe1-f565f2a90584"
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
    pts=[[5.0,6.9],[-3.6,7.2],[-3.7,3.9],[-5.9,4.0],[-6.0,0.0],[-4.4,0.0],[-4.6,-7.0],[4.5,-7.3]]
    B=Builder(pts)
    block(B,-5.4,4.8,-5.2,3.6,3.3)
    B.gable(-5.4,4.8,-5.2,3.6,3.3,6.2,axis="x",over=0.6,gable_mat="accent") # dark shingle gables per photo
    block(B,-4.2,4.4,3.6,7.0,3.0)                     # north addition
    B.gable(-4.2,4.4,3.6,7.0,3.0,5.0,axis="x",over=0.45)
    B.c=(0,-0.8)
    for a,b in [([-5.4,-5.2],[4.8,-5.2]),([4.8,-5.2],[4.8,3.6]),([-5.4,3.6],[-5.4,-5.2])]:
        B.strip(a,b,0,1.05,"accent",0.06)
    # wide shed dormer S
    # JUDGE FIX: low shed dormer, windows clear of its roof (were clipped by flat slab)
    block(B,-3.0,3.0,-4.6,-2.2,4.95,h0=3.3)
    B.roof_quad("roof",([-3.4,-4.9],5.0),([3.4,-4.9],5.0),([3.4,-2.0],5.35),([-3.4,-2.0],5.35))
    B.c=(0,-3.4); fd=[[-3.0,-4.6],[3.0,-4.6]]
    for t in (0.16,0.38,0.62,0.84): B.rect(fd[0],fd[1],t,0.8,3.9,4.85,mullions=2)
    # full-width engaged porch S
    block(B,-5.4,4.8,-7.3,-5.2,0.8,mat="accent")      # solid shingle balustrade base
    B.roof_quad("roof",([-5.9,-7.7],2.92),([5.3,-7.7],2.92),([5.3,-4.9],3.42),([-5.9,-4.9],3.42)) # sloped engaged porch roof (was flat slab hiding facade)
    B.box("accent",-5.4,4.8,-7.3,-5.2,0.78,0.86)        # porch deck cap
    for x in (-5.1,-1.8,1.8,4.5):
        B.column(x,-7.05,0.8,3.05,r=0.15,square=True)  # 6x6 posts
        B.box("trim",x-0.35,x+0.35,-7.25,-6.85,2.75,3.05) # brackets
    B.c=(0,-0.8); fs=[[-5.4,-5.2],[4.8,-5.2]]
    B.door(fs[0],fs[1],0.5,w=1.0,h0=0.8,h1=2.95,transom=False)
    for t in (0.14,0.27,0.73,0.86): B.rect(fs[0],fs[1],t,0.85,1.2,2.9,mullions=2) # pairs 9/1
    B.steps([-5.4,-7.3],[4.8,-7.3],0.5,w=1.7,top=0.8,n=4) # steps at porch front, not through deck
    # west exterior brick chimney + 9-light windows
    B.box("accent",-6.15,-5.35,-1.25,-0.35,0,6.9)
    fw=[[-5.4,3.6],[-5.4,-5.2]]
    for t in (0.30,0.72):
        B.rect(fw[0],fw[1],t,0.8,1.25,2.75,mullions=2)
        B.rect(fw[0],fw[1],t,0.7,3.8,4.9,mullions=2)
    fe=[[4.8,-5.2],[4.8,3.6]]
    B.rect(fe[0],fe[1],0.5,0.85,3.8,5.0,mullions=2)
    B.rect(fe[0],fe[1],0.35,1.5,1.25,2.8,mullions=0)  # picture window
    B.chimney(2.2,5.2,4.2,5.9,w=0.6,mat="accent")
    return B
if __name__=="__main__":
    finish(build(),"Cochran, William, House",[0.72,0.64,0.52,1],[0.32,0.28,0.24,1],[0.40,0.28,0.22,1],3.3,6.9,"clapboard","Manual bespoke Craftsman full-width engaged porch, shed dormer, pairs 9/1, W brick chimney; footprint Overture 2026-12-16.0, 4051 in footprint, queue nearest rejected as Harrington. No generator.")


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
