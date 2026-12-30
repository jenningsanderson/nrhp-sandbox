#!/usr/bin/env python3
"""MANUAL Harrington House 3709 East Side Hwy Stevensville 1918 Craftsman. Section7+Photos viewed (trio + S/W elevations). Side-gable wood shingle, front gable porch, shed dormer over porch 4 single-light, enclosed porch gable narrow window, massive round cobble pillars on low cobble wall + half-pillars flanking steps, centre entry flanked 12/24 cottage windows, battered trim, open rafters, shingle lower/clapboard upper, rear enclosed porch N. Modern address 4045 in footprint Overture 2026-12-16.0 11.8x16.6m; westmost of trio. No generator."""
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
 {'gersId':'f1031b59-6cf6-41c3-8c7e-3c2e4edbf941','version':2,
  'outline':[[-114.0842664,46.5130353],[-114.0843515,46.5130383],[-114.084356,46.5129766],[-114.0843147,46.5129752],[-114.0843208,46.512892],[-114.0842116,46.5128882],[-114.0842027,46.5130094],[-114.0842681,46.5130116],[-114.0842664,46.5130353]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000745","f1031b59-6cf6-41c3-8c7e-3c2e4edbf941"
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
    pts=[[0.6,7.9],[-5.9,8.2],[-6.3,1.4],[-3.1,1.3],[-3.6,-7.9],[4.8,-8.3],[5.5,5.1],[0.5,5.3]]
    B=Builder(pts)
    block(B,-5.6,5.2,-6.4,5.0,3.3)
    B.gable(-5.6,5.2,-6.4,5.0,3.3,6.1,axis="x",over=0.55)
    block(B,-5.2,4.8,5.0,8.0,2.9)                     # rear enclosed porch N
    B.box("roof",-5.5,5.1,4.8,8.3,2.9,3.35)
    # shingle lower band S/W/E
    B.c=(0,-0.7)
    for a,b in [([-5.6,-6.4],[5.2,-6.4]),([5.2,-6.4],[5.2,5.0]),([-5.6,5.0],[-5.6,-6.4])]:
        B.strip(a,b,0,1.05,"accent",0.06)
    # shed dormer S centred over porch, 4 windows
    # JUDGE FIX: dormer face south + windows raised clear of porch/main roofs
    block(B,-2.7,2.7,-5.6,-2.8,5.55,h0=3.3)
    B.roof_quad("roof",([-3.0,-5.9],5.5),([3.0,-5.9],5.5),([3.0,-2.6],5.85),([-3.0,-2.6],5.85))
    B.c=(0,-4.2); fd=[[-2.7,-5.6],[2.7,-5.6]]
    for t in (0.14,0.38,0.62,0.86): B.rect(fd[0],fd[1],t,0.75,4.05,5.35,mullions=0)
    # front gable porch S centre: cobble pillars/wall, steps
    block(B,-2.3,2.3,-8.3,-6.4,0.85,mat="accent")     # low cobble wall/deck base
    for x in (-2.0,2.0):
        B.column(x,-8.0,0.85,3.05,r=0.42,mat="accent") # massive round cobble pillars
        B.column(x*0.45,-8.25,0.0,1.15,r=0.34,mat="accent") # half-pillars flanking steps
    B.gable(-2.8,2.8,-8.7,-6.1,3.15,4.45,axis="y",over=0.3)
    B.c=(0,-7.4); fp=[[-2.3,-8.3],[2.3,-8.3]]
    B.rect(fp[0],fp[1],0.5,0.35,3.45,4.15,mullions=0) # narrow porch-gable window (approx on front)
    B.c=(0,-0.7); fs=[[-5.6,-6.4],[5.2,-6.4]]
    B.door(fs[0],fs[1],0.5,w=1.0,h0=0.85,h1=3.0,transom=False)
    for t in (0.20,0.80): B.rect(fs[0],fs[1],t,1.55,1.15,2.95,mullions=3) # 12/24 cottage
    B.steps([-2.3,-8.3],[2.3,-8.3],0.5,w=1.6,top=0.85,n=4) # steps between half-pillars at porch front
    # W/E elevations per text
    fw=[[-5.6,5.0],[-5.6,-6.4]]
    B.rect(fw[0],fw[1],0.5,1.3,3.7,4.9,mullions=1)
    B.rect(fw[0],fw[1],0.82,1.4,1.15,2.9,mullions=3)
    B.rect(fw[0],fw[1],0.38,1.4,1.15,2.9,mullions=0)
    fe=[[5.2,-6.4],[5.2,5.0]]
    B.rect(fe[0],fe[1],0.5,1.3,3.7,4.9,mullions=1)
    B.rect(fe[0],fe[1],0.18,1.4,1.15,2.9,mullions=3)
    B.rect(fe[0],fe[1],0.75,0.9,1.3,2.8,mullions=1)
    B.chimney(1.8,0.5,5.2,6.9,w=0.65,mat="accent")
    return B
if __name__=="__main__":
    finish(build(),"Harrington, Rose, House",[0.42,0.32,0.24,1],[0.30,0.26,0.22,1],[0.42,0.36,0.30,1],3.3,6.9,"clapboard","Manual bespoke Craftsman, cobble porch pillars/wall, shed dormer 4 lights, 12/24 cottage windows, shingle/clapboard bands; footprint Overture 2026-12-16.0, 4045 address in footprint. No generator.")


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
