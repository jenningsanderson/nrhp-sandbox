#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001312 Young, John Eben, House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/88001312-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st Colonial Revival stuccoed brick 40x34ft, intersecting hip, 4 dormers (west gambrel dormer), 2 corbelled chimneys, patterned frieze, rear east deck; photo west facade
# Match: Old 4d44339d contains 916 SW King Ave but rectangle 17.3x10.8m/184m2 vs 12.2x10.4m house; delineated WEST lobe 12.2m deep, east 5m = rear deck/extra mass not modelled as house volume; 4b6c1ee0 840 King rejected neighbour
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'4d44339d-72c1-456f-9e03-01c4980e1864','version':1,
  'outline':[[-122.6950532,45.5216868],[-122.6950537,45.5217822],[-122.6952735,45.5217825],[-122.6952743,45.521686],[-122.6950532,45.5216868]]},
]
footprints.use(FOOTPRINTS, name='Young, John Eben, House')
REF='88001312'; EAVE=7.0; TOTAL=11.0; AZ=270
b=B(REF,wall=(0.85,0.82,0.75),roof=(0.34,0.32,0.30),trim=(0.93,0.91,0.86),accent=(0.25,0.28,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=-2.5,0,12.2,10.7,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'W',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',4,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'W',0.4,2.8,1.8,4)
dormer_rect(b,cx,cy,yaw,'W',0,EAVE,w=2.0)
for dx in (-3,3): dormer_rect(b,cx,cy,yaw,'S',dx,EAVE)
b.chimney(-2.5,-1.5,TOTAL+0.7); b.chimney(-2.5,1.5,TOTAL+0.7)
b.box('stone',6.2,0,0,0.35,4.6,9.5)  # east rear deck, low
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    dormer_rect(b,cx,cy,yaw,'W',0,EAVE-0.3,w=2.4)  # JUDGE r1: west gambrel dormer buried/small vs photo
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
