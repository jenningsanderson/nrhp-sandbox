#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 94000140 Wellman Block, White Sulphur Springs -- MANUAL bespoke.
# Evidence: Section 7 + photos. 2-story red brick false front north, recessed
# storefront display+amethyst transoms, 4 upper 1/1 segmental arches, ornate
# metal cornice semi-elliptical pediment + ball finials, gable roof behind,
# stucco west, south rear stair/chimney. Footprint 30538335 28x9.7, north=edge0.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'30538335-d35f-4914-a73b-45f4a9df0277','version':1,
  'outline':[[-110.9006742,46.5480696],[-110.9008002,46.5480722],[-110.9008112,46.5478187],[-110.9006852,46.5478161],[-110.9006742,46.5480696]]},
]
footprints.use(FOOTPRINTS, name='Wellman Block')
from _big_horn_helpers import band,panels,win
from _oregon_tranche1_helpers import gable_prism
REF='94000140'; GERS='30538335-d35f-4914-a73b-45f4a9df0277'
b=B(REF,wall=(0.52,0.30,0.22),roof=(0.46,0.44,0.42),trim=(0.78,0.72,0.64),accent=(0.40,0.23,0.17))
b.colors['glass']=(0.30,0.34,0.42)  # judge: desaturate storefront glass (amethyst transom only in text); b.colors['stone']=(0.62,0.58,0.52); b.colors['door']=(0.28,0.20,0.14); b.colors['brick']=(0.52,0.30,0.22)
EAVE=7.0; b.walls(EAVE); band(b,3.65,3.88,'trim',0.10)
gable_prism(b,-1.5,-4.2,9.4,25.5,6.55,8.35,axis='y',over=0.3)  # render2: gable set back behind false front  # gable behind false front
# false front north parapet + cornice + pediment + finials
a,c=b.edges()[0]; fx,fy=(a[0]+c[0])/2,(a[1]+c[1])/2; yaw=math.atan2(c[1]-a[1],c[0]-a[0]); nn,L=b.outward(a,c)
b.box('wall',fx+nn[0]*0.1,fy+nn[1]*0.1,EAVE,7.85,10.1,0.55,yaw=yaw)
b.box('trim',fx+nn[0]*0.22,fy+nn[1]*0.22,7.85,8.12,10.45,0.75,yaw=yaw)
# semi-elliptical pediment: stacked shrinking boxes
for i,w in enumerate((4.6,3.9,3.0,2.0)):
 b.box('trim',fx+nn[0]*0.22,fy+nn[1]*0.22,8.12+i*0.34,8.46+i*0.34,w,0.7,yaw=yaw)
for s in (-1,1):
 x=fx+math.cos(yaw)*4.85*s+nn[0]*0.22; y=fy+math.sin(yaw)*4.85*s+nn[1]*0.22
 b.box('trim',x,y,8.12,8.55,0.55,0.7,yaw=yaw); b.box('trim',x,y,8.55,8.95,0.42,0.42)
# storefront: recessed centre door, display windows, transoms
panels(b,0,3,0.55,3.05,w=2.55,door_at=1)
panels(b,0,3,3.12,3.62,w=2.55)
# upper 4 windows outer narrower: manual positions along north edge
for t,w in [(0.14,0.8),(0.38,1.0),(0.62,1.0),(0.86,0.8)]:
 x=a[0]+(c[0]-a[0])*t+nn[0]*0.16; y=a[1]+(c[1]-a[1])*t+nn[1]*0.16
 win(b,x,y,4.45,6.45,w=w,yaw=yaw)
 b.box('stone',x,y,6.45,6.68,w+0.35,0.3,yaw=yaw)
# west stucco wall windows, south rear openings + stair + chimney
panels(b,1,3,4.4,6.2,w=0.9); panels(b,1,2,1.0,2.8,w=0.9)
panels(b,2,3,4.4,6.2,w=0.9,door_at=1); panels(b,2,3,0.7,3.0,w=1.5,door_at=1)
a,c=b.edges()[2]; sx,sy=(a[0]+c[0])/2,(a[1]+c[1])/2; nn2,L=b.outward(a,c)
for i in range(6):
 b.box('trim',sx+nn2[0]*(0.7+i*0.42),sy+nn2[1]*(0.7+i*0.42),0.35+i*0.62,0.55+i*0.62,1.5,0.5)
b.box('brick',sx+2.6,sy+nn2[1]*0.35,3.5,8.9,0.75,0.75)
finish(b,ROOT/f'models/montana/meagher/models-by-gers/{GERS}.gltf')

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
        _repo / "models/montana/by-gers/30538335-d35f-4914-a73b-45f4a9df0277/model.gltf",
        _here.parent / "models-by-gers/30538335-d35f-4914-a73b-45f4a9df0277.gltf",
        _repo / "public/models/montana/94000140.gltf",
        _here / "model.gltf",
        _here / "94000140.gltf",
        _here / "30538335-d35f-4914-a73b-45f4a9df0277.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 94000140 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 94000140 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
