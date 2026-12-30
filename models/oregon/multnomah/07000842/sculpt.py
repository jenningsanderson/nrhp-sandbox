#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000842 Costanzo Family House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/07000842-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st American Foursquare Craftsman, SE front two-tier full porch wrap NE, hip wide eaves hip dormers, concrete basement, hillside double garage NE contributing, oven/terrace; photos distant/garage wall
# Match: Old 6bc212f2 contains 811 SW Broadway Dr, articulated 157m2 vs house ~89m2+garage; delineated SW house lobe + NE garage low concrete, neighbours 801/815 rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'6bc212f2-e10b-46c6-8999-618f1735a1f5','version':1,
  'outline':[[-122.6858388,45.5044321],[-122.6859007,45.5044847],[-122.6859021,45.5044857],[-122.6859402,45.5044624],[-122.6859474,45.5044691],[-122.6859978,45.5044408],[-122.6859892,45.5044331],[-122.6860055,45.504423],[-122.6859407,45.5043684],[-122.6859462,45.5043654],[-122.6859088,45.5043338],[-122.6858979,45.5043399],[-122.6858864,45.5043303],[-122.6857924,45.5043859],[-122.685804,45.5043965],[-122.6857944,45.5044016],[-122.6858333,45.5044351],[-122.6858388,45.5044321]]},
]
footprints.use(FOOTPRINTS, name='Costanzo Family House')
REF='07000842'; EAVE=7.0; TOTAL=9.6; AZ=135
b=B(REF,wall=(0.82,0.76,0.66),roof=(0.38,0.35,0.32),trim=(0.92,0.89,0.82),accent=(0.40,0.35,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=-2,0,10.4,8.5,0.7
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'S',3,0.9+f*2.9,2.5+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'E',3,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.95,2.9,2.0,5)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.95,5.6,1.8,5)
dormer_rect(b,cx,cy,yaw,'S',0,EAVE)
b.box('stone',6.5,3.5,0,2.9,5.5,4.5,yaw=yaw); b.box('stone',6.5,3.5,2.9,3.25,6,5,yaw=yaw)  # hillside garage/terrace NE
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    dormer_rect(b,cx,cy,yaw,'E',0,EAVE,w=1.7)  # JUDGE r1: hip dormers only one face vs text
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
