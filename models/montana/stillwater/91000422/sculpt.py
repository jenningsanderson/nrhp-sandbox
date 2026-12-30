#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000422 Stoltz House, Park City -- MANUAL bespoke.
# Evidence: Section 7 + photos. 1.5-story white siding, north full porch Doric
# columns hip roof, 3 steep gabled dormers, scalloped gable shingles, east
# polygonal bay, rear wing south, stone foundation. Footprint a43986e2 exact
# 405 1st SW, 14.5x11.2; north front=edge1, east=edge0.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a43986e2-217a-42a3-8436-6520972b5171','version':4,
  'outline':[[-108.9160382,45.6278804],[-108.9160641,45.6280102],[-108.9162062,45.6279964],[-108.9161803,45.6278665],[-108.9160382,45.6278804]]},
]
footprints.use(FOOTPRINTS, name='Stoltz House')
from _big_horn_helpers import band,panels,win,gable_dormer
from _oregon_tranche1_helpers import hip_prism,gable_prism
REF='91000422'; GERS='a43986e2-217a-42a3-8436-6520972b5171'
b=B(REF,wall=(0.93,0.91,0.86),roof=(0.34,0.30,0.27),trim=(0.97,0.95,0.91),accent=(0.78,0.74,0.68))
b.colors['glass']=(0.20,0.27,0.32); b.colors['stone']=(0.56,0.52,0.47); b.colors['door']=(0.30,0.22,0.15); b.colors['brick']=(0.55,0.33,0.24)
EAVE=3.35; b.walls(EAVE); band(b,0,0.55,'stone',0.09)
yaw=math.atan2(b.pts[1][1]-b.pts[0][1],b.pts[1][0]-b.pts[0][0])  # long axis ~N
# main gable ridge E-W (perpendicular long axis) over north block + rear wing gable N-S south
gable_prism(b,-0.3,3.4,12.6,9.6,EAVE,6.9,axis='x',over=0.35,yaw=-0.14)  # render2: ridge E-W parallel street
gable_prism(b,-0.3,-4.6,7.6,8.2,2.95,5.3,axis='y',over=0.3,yaw=-0.14)
# 3 steep gabled dormers north roof slope
a,c=b.edges()[1]; nn,L=b.outward(a,c)
for k in range(3):
 t=(k+1)/4; x=a[0]+(c[0]-a[0])*t-nn[0]*2.5; y=a[1]+(c[1]-a[1])*t-nn[1]*2.5
 gable_dormer(b,x,y+0.7,'N',2.4,3.35,5.95,depth=2.6,mat='wall',nwin=1)  # judge: dormers enlarged/north
# full front porch north: hip roof, Doric columns, balustrade, steps, central door
px,py=(a[0]+c[0])/2+nn[0]*1.25,(a[1]+c[1])/2+nn[1]*1.25
hip_prism(b,px,py,11.6,2.9,2.95,3.75,over=0.3,yaw=-0.14,ridge_frac=0.72)
for k in range(5):
 t=k/4; x=a[0]+(c[0]-a[0])*t+nn[0]*2.35; y=a[1]+(c[1]-a[1])*t+nn[1]*2.35
 b.box('trim',x,y,0.35,2.95,0.30,0.30)
b.box('trim',px+nn[0]*1.15,py+nn[1]*1.15,0.35,1.05,10.8,0.16,yaw=-0.14)
b.box('stone',px+nn[0]*2.0,py+nn[1]*2.0,0,0.35,1.3,2.0,yaw=-0.14)
panels(b,1,3,0.95,2.55,w=1.05,door_at=1)
panels(b,0,3,0.95,2.55,w=1.0); panels(b,2,3,0.95,2.55,w=1.0); panels(b,3,2,0.95,2.4,w=0.95,door_at=0)
# east polygonal bay
a,c=b.edges()[0]; bx,by=(a[0]+c[0])/2,(a[1]+c[1])/2; nn2,L=b.outward(a,c)
b.box('wall',bx+nn2[0]*0.75,by+nn2[1]*0.75,0.45,2.95,1.7,3.4,yaw=yaw)
hip_prism(b,bx+nn2[0]*0.75,by+nn2[1]*0.75,2.0,3.7,2.95,3.55,over=0.2,yaw=yaw)
b.box('brick',-3.6,2.2,5.2,7.15,0.6,0.6)
finish(b,ROOT/f'models/montana/stillwater/models-by-gers/{GERS}.gltf')

# 2026-12-29 county-package redo (91000422 — Stoltz House): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
