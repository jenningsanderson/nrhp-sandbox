#!/usr/bin/env python3
"""MANUAL Foye Rental Houses 819+821 N 4th Hamilton c1894. Text+Photos pp1-2 viewed (819,821). 819: 1.5st wood frame steep gable, drop-lap siding, shed S, lean-tos rear, 2/2 windows, doors on sidewalk. 821: 2st rectilinear gable, large shed N, low shed W, square gable windows, corbeled brick chimney centre, board siding, lean-to porch rear turned columns. Footprint Overture 2026-12-16.0 10.5x20.9m merged pair (both houses one polygon), E front to 4th St, 801 address S confirms sequence; assumptive flagged. No generator/textures."""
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
 {'gersId':'7b37e808-4f4a-4416-925e-cd92d183feb8','version':2,
  'outline':[[-114.1617314,46.2545283],[-114.1618521,46.2545234],[-114.1618413,46.2543978],[-114.1617817,46.2544003],[-114.1617764,46.2543389],[-114.1617153,46.2543414],[-114.1617314,46.2545283]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="88001292","7b37e808-4f4a-4416-925e-cd92d183feb8"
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
    pts=[[3.7,9.2],[-5.6,8.7],[-4.8,-5.2],[-0.2,-4.9],[0.2,-11.7],[4.9,-11.4]]
    B=Builder(pts)
    # 821 north 2-story gable-front (ridge E-W), 819 south 1.5-story
    # JUDGE FIX: separate the two houses with a gap (were abutting), steepen both gables to photo pitch
    block(B,-4.6,3.8,0.6,8.9,5.4)
    B.gable(-4.6,3.8,0.6,8.9,5.4,9.0,axis="x",over=0.35)
    block(B,-4.4,4.2,-10.8,-0.6,3.8)
    B.gable(-4.4,4.2,-10.8,-0.6,3.8,7.6,axis="x",over=0.35)
    # sheds: 821 north shed + west low shed; 819 south projecting shed + rear lean-tos
    block(B,-4.6,1.5,8.9,9.6,3.0); B.box("roof",-4.8,1.7,8.7,9.8,3.0,3.35)
    block(B,-5.6,-4.6,1.0,7.5,2.6); B.box("roof",-5.8,-4.4,0.8,7.7,2.6,2.95)
    block(B,-3.0,2.0,-11.7,-10.8,2.5); B.box("roof",-3.2,2.2,-11.9,-10.6,2.5,2.85)
    block(B,-5.4,-4.4,-9.5,-2.0,2.7); B.box("roof",-5.6,-4.2,-9.7,-1.8,2.7,3.05)
    # east fronts (x=const, t south->north within each house)
    B.c=(0,4.5); f821=[[3.8,0.6],[3.8,8.9]]
    B.rect(f821[0],f821[1],0.5,0.7,6.2,7.0,mullions=0)   # square gable window
    B.door(f821[0],f821[1],0.32,w=0.95,h0=0.25,h1=2.35,transom=False)
    B.rect(f821[0],f821[1],0.68,0.85,1.2,2.7,mullions=1) # 2/2
    B.rect(f821[0],f821[1],0.68,0.85,3.6,5.0,mullions=1)
    B.c=(0,-5.7); f819=[[4.2,-10.8],[4.2,-0.6]]
    B.rect(f819[0],f819[1],0.5,0.65,4.7,5.5,mullions=0)
    B.door(f819[0],f819[1],0.38,w=0.9,h0=0.2,h1=2.3,transom=False)
    B.door(f819[0],f819[1],0.55,w=0.65,h0=0.2,h1=2.3,transom=False) # narrow 2nd-floor door
    B.rect(f819[0],f819[1],0.78,0.9,1.1,2.6,mullions=1)
    B.rect(f819[0],f819[1],0.16,0.9,1.1,2.6,mullions=2)  # multi-pane fixed
    # side windows south 821 / north+south 819
    B.c=(0,4.5); s821=[[-4.6,0.6],[3.8,0.6]]
    for t in (0.35,0.7): B.rect(s821[0],s821[1],t,0.85,1.2,2.7,mullions=1)
    B.c=(0,-5.7); s819=[[-4.4,-10.8],[4.2,-10.8]]
    B.rect(s819[0],s819[1],0.55,0.85,1.1,2.6,mullions=1)
    B.chimney(-0.4,4.5,7.6,9.3,w=0.65,mat="accent")  # corbeled brick, 821 centre
    B.box("accent",-0.85,0.05,4.05,4.95,8.75,9.0)
    return B
if __name__=="__main__":
    finish(build(),"Foye Rental Houses",[0.92,0.90,0.84,1],[0.32,0.30,0.28,1],[0.45,0.30,0.24,1],5.6,9.3,"clapboard","Manual bespoke pair in merged Overture footprint 2026-12-16.0; 821 2st N + 819 1.5st S, gable-front E, sheds/lean-tos, chimney. Assumptive match flagged. No generator.")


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
