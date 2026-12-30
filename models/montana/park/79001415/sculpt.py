#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79001415 Krohne Island House, Livingston -- MANUAL bespoke.
# Evidence: description + photo55. 1.5-story ashlar stone, shingled hip roof
# flat deck balustrade, front gabled bay screened porch + round-head window,
# back shed porch, tall side windows. Footprint 137096e0 14.4x7.8 rotated.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'137096e0-c8a8-4493-913c-e715e3b14842','version':2,
  'outline':[[-110.542153,45.670723],[-110.541989,45.670784],[-110.542037,45.670846],[-110.542201,45.670785],[-110.542153,45.670723]]},
]
footprints.use(FOOTPRINTS, name='Krohne Island House')
from _big_horn_helpers import band,panels,win,screen_porch
from _oregon_tranche1_helpers import hip_prism,gable_prism
REF='79001415'; GERS='137096e0-c8a8-4493-913c-e715e3b14842'
b=B(REF,wall=(0.62,0.55,0.45),roof=(0.36,0.32,0.28),trim=(0.88,0.84,0.76),accent=(0.50,0.43,0.35))
b.colors['glass']=(0.20,0.27,0.32); b.colors['stone']=(0.58,0.52,0.44); b.colors['door']=(0.30,0.22,0.15); b.colors['brick']=(0.55,0.35,0.25)
EAVE=3.55; b.walls(EAVE)
for h in (0.85,1.7,2.55): band(b,h,h+0.14,'accent',0.05)  # coursed ashlar
yaw=math.atan2(b.pts[1][1]-b.pts[0][1],b.pts[1][0]-b.pts[0][0])
hip_prism(b,0.9,1.4,13.8,7.4,EAVE,5.95,over=0.35,yaw=yaw,ridge_frac=0.34)  # judge: roof shrunk
# flat deck + balustrade on ridge
b.box('accent',0.9,1.4,6.05,6.22,4.6,2.2,yaw=yaw)
for dx in (-2.1,-1.05,0,1.05,2.1):
 for dy in (-1.0,1.0):
  x=0.9+dx*math.cos(yaw)-dy*math.sin(yaw); y=1.4+dx*math.sin(yaw)+dy*math.cos(yaw)
  b.box('trim',x,y,6.22,6.85,0.11,0.11)
# render2: thin top rails only (solid slab removed)
for dy in (-1.05,1.05): b.box('trim',0.9-dy*math.sin(yaw),1.4+dy*math.cos(yaw),6.78,6.9,4.7,0.14,yaw=yaw)
# tall side windows long edges 0,2
panels(b,0,4,1.05,2.95,w=0.9); panels(b,2,4,1.05,2.95,w=0.9)
# front gabled bay + screened porch on SE short edge1
a,c=b.edges()[1]; fx,fy=(a[0]+c[0])/2,(a[1]+c[1])/2; nn,L=b.outward(a,c)
px,py=fx+nn[0]*1.15,fy+nn[1]*1.15
b.box('accent',px,py,0.85,2.65,4.4,2.3,yaw=yaw)  # judge: screen porch muted, not blue slab; b.box('wall',px,py,0,0.85,4.4,2.3,yaw=yaw); b.box('trim',px,py,2.65,2.88,4.7,2.6,yaw=yaw)  # screened porch volume aligned to footprint
b.box('wall',px-nn[0]*0.4,py-nn[1]*0.4,2.65,4.35,3.6,2.2,yaw=yaw)
gable_prism(b,px-nn[0]*0.4,py-nn[1]*0.4,3.9,2.5,4.35,5.55,axis='y',over=0.25,yaw=yaw)
b.face_openings(1,1,3.15,4.15,w=0.85,arch=True)  # round-headed window approx
# back shed porch NW edge3
a,c=b.edges()[3]; bx,by=(a[0]+c[0])/2,(a[1]+c[1])/2; nn,L=b.outward(a,c)
b.box('roof',bx+nn[0]*1.0,by+nn[1]*1.0,2.45,2.72,4.6,2.2,yaw=yaw)
for dx in (-1.9,1.9): b.box('trim',bx+nn[0]*1.9+dx*math.cos(yaw),by+nn[1]*1.9+dx*math.sin(yaw),0,2.45,0.17,0.17)
# chimney
b.box('brick',-2.5,0.2,4.6,6.6,0.65,0.65)
finish(b,ROOT/f'models/montana/park/models-by-gers/{GERS}.gltf')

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
        _repo / "models/montana/by-gers/137096e0-c8a8-4493-913c-e715e3b14842/model.gltf",
        _here.parent / "models-by-gers/137096e0-c8a8-4493-913c-e715e3b14842.gltf",
        _repo / "public/models/montana/79001415.gltf",
        _here / "model.gltf",
        _here / "79001415.gltf",
        _here / "137096e0-c8a8-4493-913c-e715e3b14842.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001415 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001415 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
