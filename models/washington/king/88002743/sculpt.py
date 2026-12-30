#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88002743 Boeing House MANUAL bespoke 2026-12-28.
# Read S7 + Photos 1 (S facade),2 (portico),3 (French doors),7 garage,9
# gatehouse (garage/gatehouse not in footprint, not modelled). Mediterranean
# Revival 1914, main facade >160ft S, rectangular + servants wing offset NE,
# white stucco, red flat clay tile hip roof, 6 stucco chimneys, small hip
# dormers, copper cornice, central recessed entry columned portico +
# balustrade, projecting end bays plate glass, upper 6/6 sash, lower French
# windows. Footprint 45.7x22.4. Eave8.7 ridge11.9 (Overture h7.0 ML low).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'6e278c58-bf12-4854-8b40-97a236286b39','version':2,
  'outline':[[-122.3726577,47.7471386],[-122.3729357,47.7471278],[-122.3729308,47.7470703],[-122.3730591,47.7470654],[-122.3730602,47.7470779],[-122.3731805,47.7470733],[-122.3731792,47.7470589],[-122.3732594,47.7470558],[-122.3732492,47.7469363],[-122.3728749,47.7469508],[-122.3728778,47.746984],[-122.3727815,47.7469877],[-122.3727858,47.7470381],[-122.3726495,47.7470434],[-122.3726577,47.7471386]]},
]
footprints.use(FOOTPRINTS, name='Boeing, William E., House')
REF='88002743'; EAVE=8.7
b=B(REF,wall=(0.93,0.90,0.83),roof=(0.58,0.30,0.22),trim=(0.95,0.93,0.88),accent=(0.20,0.28,0.32))
b.walls(EAVE)
roof_prism(b,-5.5,-4.9,35.0,15.2,EAVE,11.9,yaw=0,hip=True,over=0.55)
roof_prism(b,11.2,1.4,21.4,16.7,EAVE,11.6,yaw=0,hip=True,over=0.55)
# S facade e8 French windows + upper sash; W e7, wing S e12, E e13, N e2/e4/e0
b.face_openings(8,9,0.5,3.9,w=1.7); b.face_openings(8,9,5.2,7.9,w=1.25)
for e,c in [(7,3),(12,3),(13,3),(0,6),(2,3),(4,3)]:
    b.face_openings(e,c,0.7,3.7,w=1.5); b.face_openings(e,c,5.2,7.9,w=1.2)
# portico S centre: slab + entablature + balustrade + 4 columns
px,py=-8.9,-13.6
b.box("trim",px,py,4.55,5.05,7.6,2.6); b.box("trim",px,py,5.05,5.65,7.0,2.2)
for dx in (-3.2,-1.1,1.1,3.2): b.box("trim",px+dx,py-0.95,0,4.55,0.42,0.42)
b.face_openings(8,1,0.1,4.2,w=1.9,door_at=0)
# chimneys x6 + dormers S
for x,y in [(-19,-6),(-11,-3),(-3,-6),(4,-2),(10,3),(18,4)]:
    b.box("wall",x,y,10.2,13.0,1.0,1.0); b.box("trim",x,y,12.75,13.0,1.2,1.2)
for dx in (-14,-6,2): dormer_rect(b,-5.5,-4.9,0,'S',dx,EAVE,w=1.5,dist=6.4)
# JUDGE render1 fixes (iter2):
# copper cornice strip, projecting end bays plate glass, portico steps
for a,bb in b.edges():
    nn,L=b.outward(a,bb)
    if L<3: continue
    b.quad("trim",b.P([a[0]+nn[0]*.16,a[1]+nn[1]*.16],8.25),b.P([bb[0]+nn[0]*.16,bb[1]+nn[1]*.16],8.25),b.P([bb[0]+nn[0]*.16,bb[1]+nn[1]*.16],8.7),b.P([a[0]+nn[0]*.16,a[1]+nn[1]*.16],8.7))
b.box("accent",-21.5,-11.9,0.6,4.1,3.6,0.5); b.box("accent",3.4,-11.2,0.6,4.1,3.6,0.5)
b.box("stone",px,py-1.9,0,0.35,8.2,1.2)
# JUDGE render2 fixes (iter3):
b.box("accent",px,py,4.35,4.58,7.7,2.7)  # portico shadow band
b.box("trim",px,py-1.25,0,4.55,0.5,0.5)
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
