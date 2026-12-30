#!/usr/bin/env python3
"""MANUAL Cook House 3717 East Side Hwy Stevensville Craftsman 1.5st. Section7+Photo S viewed (barn photo not modeled). Side gable asphalt, brackets, shingle to sill/clapboard upper contrasting bands, symmetrical S large front-gable shingle porch centre 6x6 posts curved rails, 21-pane door flanked 9/1, 15/1 each side porch, W/E gable 1/1, N enclosed porch addition, E concrete-block chimney. Modern 4057 in footprint Overture 2026-12-16.0 13.9x18.5m; eastmost trio, queue nearest rejected (Cochran). No generator."""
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
 {'gersId':'8f83a4ff-0692-4d7e-a812-2674c50b4f5b','version':2,
  'outline':[[-114.0835486,46.5130536],[-114.0836689,46.5130551],[-114.0836702,46.5130047],[-114.0837193,46.5130053],[-114.0837218,46.512911],[-114.0836777,46.5129104],[-114.0836782,46.5128892],[-114.0835867,46.5128881],[-114.0835861,46.5129093],[-114.0835434,46.5129087],[-114.0835409,46.5130056],[-114.0835498,46.5130057],[-114.0835486,46.5130536]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000733","8f83a4ff-0692-4d7e-a812-2674c50b4f5b"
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
    pts=[[6.0,9.2],[-3.3,9.4],[-3.4,3.8],[-7.2,3.9],[-7.4,-6.5],[-4.0,-6.6],[-4.0,-8.9],[3.0,-9.1],[3.1,-6.7],[6.4,-6.8],[6.6,3.9],[5.9,3.9]]
    B=Builder(pts)
    block(B,-6.8,6.2,-6.6,3.8,3.35)
    B.gable(-6.8,6.2,-6.6,3.8,3.35,5.5,axis="x",over=0.42) # JUDGE FIX: lower pitch per photo
    block(B,-3.2,5.9,3.8,9.2,2.95)                    # N enclosed porch addition
    B.box("roof",-3.5,6.2,3.6,9.5,2.95,3.4)
    B.c=(0,-1.4)
    for a,b in [([-6.8,-6.6],[6.2,-6.6]),([6.2,-6.6],[6.2,3.8]),([-6.8,3.8],[-6.8,-6.6])]:
        B.strip(a,b,0,1.05,"accent",0.06)              # shingle band
        B.strip(a,b,2.95,3.35,"accent",0.06)           # shingle above lintels
    # centre front-gable porch S
    block(B,-2.9,2.3,-9.0,-6.6,0.75,mat="trim")
    for x in (-2.6,2.0): B.column(x,-8.7,0.75,2.95,r=0.15,square=True)
    for x in (-2.6,2.0): B.box("trim",x-0.08,x+0.08,-8.7,-6.7,1.55,1.68) # curved-rail approx side rails
    B.gable(-3.2,2.6,-9.2,-6.3,2.95,4.35,axis="y",over=0.3,gable_mat="wall") # narrower/lower porch gable
    B.c=(0,-1.4); fs=[[-6.8,-6.6],[6.2,-6.6]]
    B.door(fs[0],fs[1],0.48,w=1.05,h0=0.75,h1=2.9,transom=False) # 21-pane door
    for t in (0.34,0.62): B.rect(fs[0],fs[1],t,0.9,1.2,2.9,mullions=2) # 9/1 flanking
    for t in (0.12,0.86): B.rect(fs[0],fs[1],t,1.05,1.2,2.9,mullions=3) # 15/1
    B.steps([-2.9,-9.0],[2.3,-9.0],0.46,w=1.7,top=0.75,n=4) # steps at porch front
    fw=[[-6.8,3.8],[-6.8,-6.6]]; fe=[[6.2,-6.6],[6.2,3.8]]
    for f in (fw,fe):
        B.rect(f[0],f[1],0.5,0.85,3.8,5.0,mullions=1)
        B.rect(f[0],f[1],0.22,0.8,1.3,2.8,mullions=1)
        B.rect(f[0],f[1],0.78,0.8,1.3,2.8,mullions=1)
    B.box("accent",6.2,6.95,-3.4,-2.5,0,5.9)          # E concrete block chimney
    return B
if __name__=="__main__":
    finish(build(),"Cook, Wilbur, House",[0.68,0.60,0.48,1],[0.30,0.27,0.24,1],[0.38,0.30,0.24,1],3.35,6.6,"clapboard","Manual bespoke Craftsman centre gable porch, contrasting shingle/clapboard bands, 9/1+15/1, E block chimney; footprint Overture 2026-12-16.0, 4057 in footprint, queue nearest rejected as Cochran. No generator.")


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
