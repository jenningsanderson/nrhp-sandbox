#!/usr/bin/env python3
"""MANUAL Harry May House 526 Third St Stevensville Prairie/Craftsman 1.5st. Section7+Photos S/E,S/W,carriage viewed (carriage not modeled). Rectangular steep hip roof heavy overhang, hipped dormers, red brick lower, clapboard dormers/enclosed NE porch, full-width S porch under roof Tuscan columns battered piers turned balustrade, entry E of centre projecting bay leaded wreath window, panelled bay cottage window, S dormer 2/2+sidelights, E panelled bay, N oversized dormer 5x1/1, W 5-sided bay, brick+block chimneys. 526 address inside footprint Overture 2026-12-16.0 9.8x21.2m rectangle. No generator."""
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
 {'gersId':'93110b1b-7f37-4ffc-95d4-4ad934a78867','version':2,
  'outline':[[-114.0852749,46.5093213],[-114.0851476,46.509321],[-114.0851468,46.5094558],[-114.0851481,46.5094558],[-114.0851478,46.509513],[-114.0852739,46.5095133],[-114.0852749,46.5093213]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000752","93110b1b-7f37-4ffc-95d4-4ad934a78867"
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
    pts=[[-4.9,-10.6],[4.9,-10.6],[4.9,10.6],[-4.9,10.6]]
    B=Builder(pts)
    block(B,-4.9,4.9,-8.6,8.8,3.7)                    # brick lower body
    block(B,0.8,4.9,8.8,10.6,3.2,mat="trim")          # NE enclosed porch (clapboard approx)
    B.hip(-4.9,4.9,-8.6,8.8,3.7,8.2,inset=3.4,over=0.65) # JUDGE FIX: ridge lowered toward photo
    # full-width S porch under roof
    block(B,-4.9,4.9,-10.6,-8.6,0.8,mat="accent")
    for x in (-4.4,-1.5,1.5,4.4):
        B.box("accent",x-0.42,x+0.42,-10.55,-9.75,0.8,1.55) # battered piers
        B.column(x,-10.15,1.55,3.65,r=0.17)            # Tuscan columns
    B.box("trim",-4.9,4.9,-10.45,-10.25,1.45,1.58)    # balustrade rail
    for i in range(24): B.column(-4.7+9.4*i/23,-10.35,0.8,1.45,r=0.03)
    B.c=(0,0); fs=[[-4.9,-8.6],[4.9,-8.6]]
    B.door(fs[0],fs[1],0.58,w=1.05,h0=0.8,h1=3.0,transom=False)
    B.disc(fs[0],fs[1],0.72,0.65,2.35,mat="accent",ring=True) # leaded wreath window
    B.rect(fs[0],fs[1],0.24,1.7,1.25,2.95,mullions=2) # cottage window panelled bay
    B.steps(fs[0],fs[1],0.58,w=1.8,top=0.8,n=4)
    # dormers: S hip dormer, E/W hip dormers, N oversized 5-window
    def dormer(cx,cy,front,nw):
        block(B,cx-1.7,cx+1.7,cy-1.1,cy+1.1,6.15,h0=3.7,mat="trim")
        B.hip(cx-1.7,cx+1.7,cy-1.1,cy+1.1,6.15,7.35,inset=1.15,over=0.3)
        B.c=(cx,cy)
        if front=="S": f=[[cx-1.7,cy-1.1],[cx+1.7,cy-1.1]]
        elif front=="N": f=[[cx+1.7,cy+1.1],[cx-1.7,cy+1.1]]
        elif front=="E": f=[[cx+1.7,cy-1.1],[cx+1.7,cy+1.1]]
        else: f=[[cx-1.7,cy+1.1],[cx-1.7,cy-1.1]]
        for i in range(nw):
            t=(i+0.5)/nw; B.rect(f[0],f[1],t,0.75,4.5,6.0,mullions=1)
    dormer(0,-7.3,"S",2) # S dormer 2/2 pair, face clear of hip slope; dormer(3.1,0.5,"E",1); dormer(-3.4,0.5,"W",2)
    block(B,-3.4,3.4,6.9,9.3,6.3,h0=3.7,mat="trim"); B.hip(-3.4,3.4,6.9,9.3,6.3,7.6,inset=1.8,over=0.3)
    B.c=(0,8.1); fn=[[3.4,9.3],[-3.4,9.3]]
    for i in range(5): B.rect(fn[0],fn[1],(i+0.5)/5,0.85,4.4,6.0,mullions=1)
    # E panelled bay + W five-sided bay (approx boxes) + side windows
    block(B,4.2,4.9,-3.2,0.2,3.3,mat="trim"); B.c=(4.55,-1.5); fe=[[4.9,-3.2],[4.9,0.2]] # bay inside footprint
    for t in (0.22,0.5,0.78): B.rect(fe[0],fe[1],t,0.7,1.3,2.9,mullions=1)
    block(B,-4.9,-4.1,2.2,6.2,3.3); B.c=(-4.5,4.2); fw=[[-4.9,6.2],[-4.9,2.2]] # five-sided bay inside footprint
    B.rect(fw[0],fw[1],0.5,1.0,1.5,2.9,mullions=2)
    B.c=(0,0); fe2=[[4.9,-8.6],[4.9,8.8]]
    for t in (0.68,0.82,0.94): B.rect(fe2[0],fe2[1],t,0.85,1.3,2.9,mullions=1)
    B.chimney(0,1.5,7.4,9.2,w=0.75,mat="accent")
    B.box("accent",4.5,4.95,-6.25,-5.75,0,7.6)          # E block chimney
    B.box("accent",-4.95,-4.5,-6.25,-5.75,0,7.6)        # W block chimney
    return B
if __name__=="__main__":
    finish(build(),"May, Harry, House",[0.52,0.28,0.22,1],[0.34,0.31,0.28,1],[0.55,0.50,0.44,1],3.7,9.2,"brick","Manual bespoke Prairie/Craftsman brick, steep hip, hipped dormers incl N 5-window, S porch Tuscan columns/piers, wreath window; 526 in footprint Overture 2026-12-16.0. No generator.")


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
