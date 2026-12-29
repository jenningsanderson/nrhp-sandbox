#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000450 Malarkey, Daniel J., House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/93000450-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st rough-cast stucco Arts&Crafts/Georgian, 71.5x28ft, side-gable comp shingle, 4 gabled dormers, 2 chimneys, servants volume west, enclosed porch east, Doric entry porch south; photo south front
# Match: REASSIGNED 1de3cd1f contains 2141 SW Hillcrest Pl, articulated E-W 25.4x13.6m/272m2, h7.9/2fl; old 2fc3f5b6 rectangle 116m2 h4.7/1fl rejected (place point inside but address 9.4m outside, fragment/garage-scale); a4d04f7a 320m2 no address rejected neighbour
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
REF='93000450'; EAVE=6.4; TOTAL=9.2; AZ=35
b=B(REF,wall=(0.82,0.78,0.68),roof=(0.38,0.34,0.30),trim=(0.93,0.90,0.84),accent=(0.25,0.28,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=0,0.3,23.5,10.5,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'S',6,0.9+f*2.9,2.4+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',5,0.9+f*2.9,2.4+f*2.9)
openings_rect(b,cx,cy,sx,sy,yaw,'E',2,0.9,2.4,arch=True)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.28,2.9,1.9,4)
for dx in (-7,0,7): dormer_rect(b,cx,cy,yaw,'S',dx,EAVE)
b.chimney(-4,0.3,TOTAL+0.7); b.chimney(5,0.3,TOTAL+0.7)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    dormer_rect(b,cx,cy,yaw,'S',-3.5,EAVE,w=1.8); porch_rect(b,cx,cy,sx,sy,yaw,'S',0.34,3.1,2.2,4)  # JUDGE r1: south dormer rhythm + Doric porch too small vs photo
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf",f'{REF}-render{n}.png',az=AZ)
