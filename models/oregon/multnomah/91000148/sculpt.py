#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000148 Grant, Henry M., House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/91000148-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st Queen Anne wood shingle/weatherboard, main mass 32ft E-W x46ft N-S, irregular roof, corbelled chimney, wrap porch/veranda north front semicircular NE swell, bracketed eaves; historic distant photos + text
# Match: Old cb1eef5a contains 3114 NW Thurman, 13.3x21.6m/259m2 vs 9.8x14m main; north pts articulate porch swell, delineated main lobe + north porch, south extra mass excluded; claimed 2d887407 3115 Thurman excluded, neighbours rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'cb1eef5a-dfbe-4f86-b45c-9e6c8a980525','version':1,
  'outline':[[-122.7139812,45.5354259],[-122.7139907,45.5355628],[-122.713984,45.5355688],[-122.7139801,45.5355767],[-122.7139821,45.5355924],[-122.7139938,45.5356049],[-122.7140178,45.5356152],[-122.7141361,45.5356119],[-122.7141355,45.5355962],[-122.7141466,45.535596],[-122.7141438,45.5355589],[-122.7141508,45.5355587],[-122.7141467,45.5354893],[-122.7141411,45.5354894],[-122.7141356,45.535421],[-122.7139812,45.5354259]]},
]
footprints.use(FOOTPRINTS, name='Grant, Henry M., House')
REF='91000148'; EAVE=7.0; TOTAL=10.4; AZ=145
b=B(REF,wall=(0.78,0.70,0.58),roof=(0.34,0.32,0.30),trim=(0.92,0.89,0.82),accent=(0.25,0.28,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=0,-1,9.8,14.0,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,yaw=math.pi/2)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'N',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'E',5,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,yaw,'W',5,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'N',0.95,3.0,2.2,5)
b.box('trim',4.2,7.8,0,3.0,2.6,2.6)  # NE semicircular swell approx
b.chimney(0,-3,TOTAL+0.8)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    porch_rect(b,cx,cy,sx,sy,yaw,'E',0.45,3.0,2.0,4)  # JUDGE r1: wrap porch only on north vs text
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
