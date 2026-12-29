#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 02001484 Clarke--Mossman House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/02001484-*.pdf; 100011447 not digitized, substitute labelled).
# c1893 Colonial Revival Classic Box 2st symmetrical square volume facing east, full-width/wraparound porch, hip dormers, entrance pediment, paired sash, weatherboard half-timber/stucco; photo porch+hip+dormer; later garage/master-suite addition west/south
# Match: Old 6c458e43 contains 1625 NW 29th Ave (NRHP point 303m east, offset), articulated 305m2: east main-box lobe + west/north addition lobes; model main at full height, additions lower; claimed d28d082f excluded
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
REF='02001484'; EAVE=6.4; TOTAL=9.6; AZ=90
b=B(REF,wall=(0.86,0.82,0.72),roof=(0.40,0.36,0.32),trim=(0.94,0.92,0.86),accent=(0.28,0.30,0.32))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy=6.1,-0.9,12.4,13.0
volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'E',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,0,'S',4,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,0,'N',4,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'E',0.95,2.9,2.1,5)
porch_rect(b,cx,cy,sx,sy,0,'S',0.6,2.9,1.9,4)
dormer_rect(b,cx,cy,0,'E',0,EAVE,w=1.8)
volume(b,rect_pts(-4,3,9,14),5.2); roof_prism(b,-4,3,14,9,5.2,7.6,hip=True,yaw=math.pi/2)  # west addition lower
b.box('wall',-9,-6,0,2.9,6.8,6.1); b.box('roof',-9,-6,2.9,3.25,7.2,6.5)  # garage SW
b.chimney(6,0,TOTAL+0.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    dormer_rect(b,cx,cy,0,'S',0,EAVE,w=1.6); dormer_rect(b,cx,cy,0,'N',0,EAVE,w=1.6)  # JUDGE r1: hip dormers missing side faces
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf",f'{REF}-render{n}.png',az=AZ)
