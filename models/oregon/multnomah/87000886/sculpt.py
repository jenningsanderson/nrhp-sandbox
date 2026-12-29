#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000886 Dosch, Henry E., Investment Property -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/87000886-*.pdf; 100011447 not digitized, substitute labelled).
# Elliston Apartments: joined structures 35x70ft, 2st Italianate wood front east with polygonal bays/porch + 3st rear, low-pitch hip, bracketed cornices; photo east elevation
# Match: REASSIGNED a1acc8e4 named The Elliston contains 425 NW 18th Ave, 340.8m2/26.9x14.4m east bays articulate; old 598ada01 contains 325 NW 18th (wrong block south of Flanders) rejected; claimed Wickersham 410 excluded
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
REF='87000886'; EAVE=6.6; TOTAL=9.2; AZ=90
b=B(REF,wall=(0.72,0.66,0.58),roof=(0.45,0.40,0.34),trim=(0.94,0.92,0.86),accent=(0.30,0.26,0.22))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
# east front section lower, west rear section taller (joined structures)
volume(b,rect_pts(7,0,13,11.5),6.6); roof_prism(b,7,0,13,11.5,6.6,8.4,hip=True)
volume(b,rect_pts(-6.5,0,14,12.5),9.0); roof_prism(b,-6.5,0,14,12.5,9.0,10.2,hip=True)
for f in (0,1):
 openings_rect(b,7,0,13,11.5,0,'E',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None,arch=True)
 openings_rect(b,0,0,26,12,0,'S',8,0.9+f*2.9,2.6+f*2.9,arch=True)
 openings_rect(b,0,0,26,12,0,'N',8,0.9+f*2.9,2.6+f*2.9,arch=True)
openings_rect(b,-6.5,0,14,12.5,0,'S',5,6.7,8.4,arch=True)
for dy in (-3.6,3.6): b.box('wall',13.8,dy,0,6.6,1.4,2.6)  # polygonal bays east
porch_rect(b,7,0,13,11.5,0,'E',0.35,3.0,1.8,4)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    for dy in (-3.6,3.6): b.box('glass',14.6,dy,0.9,5.8,0.3,1.8)  # JUDGE r1: east bay glazing absent vs photo
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf",f'{REF}-render{n}.png',az=AZ)
