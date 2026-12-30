#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000839 Ducey, Elizabeth, House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/90000839-*.pdf; 100011447 not digitized, substitute labelled).
# English Cottage stucco 28x42ft, steep hip to 1st ceiling, large front gable, garage notch low hip, brick chimney, small dormers, rear octagonal towers; photo west
# Match: Old 2a876780 contains 2773 NW Westover, articulated 193m2 vs 109m2 house+garage/towers; delineated main rotated lobe + SE garage low, neighbours 2763/2785 Westover rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'2a876780-ead0-4dd1-a0f3-55f22163b447','version':1,
  'outline':[[-122.7075493,45.5308262],[-122.7075534,45.5308329],[-122.7075712,45.5308447],[-122.7075997,45.5308374],[-122.7076032,45.5308292],[-122.707613,45.5308344],[-122.7076479,45.5307946],[-122.7076596,45.5307998],[-122.7077036,45.5307464],[-122.7075731,45.5306976],[-122.7075639,45.5307072],[-122.7075252,45.5306985],[-122.7075106,45.530719],[-122.7075027,45.5307138],[-122.7074992,45.530722],[-122.7074953,45.5307207],[-122.7074553,45.5307768],[-122.7074614,45.5307847],[-122.7074639,45.5308009],[-122.7074817,45.530814],[-122.7075026,45.5308096],[-122.7075493,45.5308262]]},
]
footprints.use(FOOTPRINTS, name='Ducey, Elizabeth, House')
REF='90000839'; EAVE=5.6; TOTAL=9.0; AZ=270
b=B(REF,wall=(0.88,0.84,0.76),roof=(0.36,0.32,0.28),trim=(0.70,0.62,0.52),accent=(0.40,0.34,0.28))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=-1,0,12.8,8.5,-0.65
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'W',2,0.9+f*2.6,2.4+f*2.6,door_at=0 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.6,2.4+f*2.6)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',4,0.9+f*2.6,2.4+f*2.6)
roof_prism(b,-6.5,3.5,5,6,EAVE-0.4,TOTAL-0.8,yaw=yaw+1.57)  # front gable
b.box('wall',5.5,-4.5,0,2.8,5.5,5,yaw=yaw); b.box('roof',5.5,-4.5,2.8,3.2,6,5.5,yaw=yaw)  # garage notch
b.chimney(-3,2,TOTAL+0.7)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    dormer_rect(b,cx,cy,yaw,'S',-3,EAVE-0.5,w=1.6); dormer_rect(b,cx,cy,yaw,'S',3,EAVE-0.5,w=1.6)  # JUDGE r1: dormers missing in steep hip
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
