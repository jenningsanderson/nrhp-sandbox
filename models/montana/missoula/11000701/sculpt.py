#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11000701 Carlton Community Church, Florence -- MANUAL bespoke.
# Evidence: Section 7 + Text-PDF photos pp23-24 (Photos PDF not digitized).
# 52x24ft white clapboard, steep east front gable green shingles, east vestibule
# double doors+stained gothic arch, cupola+bell+cross east ridge, 3 lancets/side,
# brick chimney west ridge. Footprint fb6fbb0b rotated ENE rectangle 20.7x4.7m
# (ML narrow vs 7.3m nominal - labelled gap).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d','version':4,
  'outline':[[-114.0799419,46.6807374],[-114.0799165,46.6806984],[-114.0796685,46.6807746],[-114.0796939,46.6808135],[-114.0799419,46.6807374]]},
]
footprints.use(FOOTPRINTS, name='Carlton Community Church')
from _big_horn_helpers import band,panels,win
from _oregon_tranche1_helpers import gable_prism
REF='11000701'; GERS='fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d'
b=B(REF,wall=(0.94,0.93,0.89),roof=(0.22,0.32,0.26),trim=(0.97,0.96,0.92),accent=(0.35,0.25,0.18))
b.colors['glass']=(0.45,0.55,0.60); b.colors['brick']=(0.55,0.30,0.22); b.colors['stone']=(0.60,0.58,0.54); b.colors['door']=(0.32,0.22,0.14)
EAVE=3.4; b.walls(EAVE); band(b,0,0.55,'stone',0.08)
b.gable_roof(EAVE,6.9)
# 3 lancet windows each long side (edges 1 south, 3 north), arched
for e in (1,3): b.face_openings(e,3,1.0,2.9,w=0.85,arch=True)
# east vestibule: east edge pts[2]-pts[3] midpoint, axis yaw from long edge
ex,ey=(b.pts[2][0]+b.pts[3][0])/2,(b.pts[2][1]+b.pts[3][1])/2
yaw=math.atan2(b.pts[2][1]-b.pts[1][1],b.pts[2][0]-b.pts[1][0])
vx,vy=ex+math.cos(yaw)*1.1,ey+math.sin(yaw)*1.1
b.box('wall',vx,vy,0,2.9,2.6,3.4,yaw=yaw)
gable_prism(b,vx,vy,2.9,3.7,2.9,4.6,axis='x',over=0.2,yaw=yaw)
# double doors + stained arch on vestibule east face
dx,dy=vx+math.cos(yaw)*1.45,vy+math.sin(yaw)*1.45
win(b,dx,dy,0.05,2.2,w=1.5,yaw=yaw+math.pi/2,mat='door')
win(b,dx,dy,2.35,3.15,w=1.1,yaw=yaw+math.pi/2,mat='glass')
b.box('stone',dx+math.cos(yaw)*0.7,dy+math.sin(yaw)*0.7,0,0.3,1.0,1.9,yaw=yaw)
# cupola east ridge + cross; brick chimney west ridge
cx,cy=ex-math.cos(yaw)*3.2,ey-math.sin(yaw)*3.2
b.box('trim',cx,cy,6.1,7.75,1.5,1.5,yaw=yaw)  # judge render3: cupola enlarged
b.box('glass',cx,cy,6.55,7.25,1.35,1.35,yaw=yaw)
gable_prism(b,cx,cy,1.9,1.9,7.75,8.7,axis='x',over=0.12,yaw=yaw)
b.box('trim',cx+math.cos(yaw)*0.75,cy+math.sin(yaw)*0.75,8.1,9.0,0.09,0.09)
b.box('trim',cx+math.cos(yaw)*0.75,cy+math.sin(yaw)*0.75,8.62,8.72,0.09,0.55,yaw=yaw)
wx,wy=b.pts[0][0]+math.cos(yaw)*1.6,b.pts[0][1]+math.sin(yaw)*1.6+1.2
b.box('brick',wx,wy,5.6,7.15,0.55,0.55,yaw=yaw)
# render2 judge: removed centred south door overlapping lancet; side door west end
a,c=b.edges()[1]; nn,L=b.outward(a,c); win(b,a[0]+(c[0]-a[0])*0.12+nn[0]*0.12,a[1]+(c[1]-a[1])*0.12+nn[1]*0.12,0.05,2.25,w=0.95,yaw=yaw,mat='door')
finish(b,ROOT/f'models/montana/missoula/models-by-gers/{GERS}.gltf')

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
        _repo / "models/montana/by-gers/fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d/model.gltf",
        _here.parent / "models-by-gers/fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d.gltf",
        _repo / "public/models/montana/11000701.gltf",
        _here / "model.gltf",
        _here / "11000701.gltf",
        _here / "fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 11000701 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 11000701 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
