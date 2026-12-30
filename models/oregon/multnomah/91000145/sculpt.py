#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000145 Murphy, Paul C., House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/91000145-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st Arts&Crafts stucco 50x26ft long front north, steep multi-gable jerkinhead, small gabled dormers, multi-light casements, glassed east porch, rear terrace; photo front camera south
# Match: Old c2fd9152 contains 3574 E Burnside, rotated 27.7x19m/279m2 vs 15.2x7.9m house; delineated central main lobe along polygon long axis, east glass porch + west/terrace extra mass low; neighbours 3608/35 Laurelhurst rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7','version':2,
  'outline':[[-122.6259538,45.5228059],[-122.6259586,45.5228181],[-122.6256944,45.5228692],[-122.6257313,45.5229628],[-122.6260068,45.5229095],[-122.625992,45.5228721],[-122.6260493,45.522861],[-122.6260223,45.5227926],[-122.6259538,45.5228059]]},
]
footprints.use(FOOTPRINTS, name='Murphy, Paul C., House')
REF='91000145'; EAVE=6.8; TOTAL=11.2; AZ=145
b=B(REF,wall=(0.86,0.82,0.74),roof=(0.33,0.31,0.29),trim=(0.92,0.89,0.85),accent=(0.25,0.28,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=-1,0,15.2,7.9,0.28
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'N',6,0.9+f*2.9,2.5+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',5,0.9+f*2.9,2.5+f*2.9)
for dx in (-4,0,4): dormer_rect(b,cx,cy,yaw,'N',dx,EAVE)
b.box('glass',7.5,2.2,0,3.0,3.6,5.5,yaw=yaw)  # east glassed porch
b.box('roof',7.5,2.2,3.0,3.35,4.0,5.9,yaw=yaw)
b.chimney(2,1,TOTAL+0.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    roof_prism(b,cx,cy,sx*0.55,sy,EAVE+0.4,TOTAL+0.3,yaw=yaw)  # JUDGE r1: multi-gable/jerkinhead read as single gable
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
