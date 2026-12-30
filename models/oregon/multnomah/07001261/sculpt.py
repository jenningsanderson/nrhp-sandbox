#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07001261 Pearson Mortuary -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/07001261-*.pdf; 100011447 not digitized, substitute labelled).
# 1st/1.5st Neoclassical red brick white quoining, low hip symmetrical massed plan, Tuscan porch columns + balustrade railing south entrance, west weatherboard addition, detached hip garage NE; photo south facade
# Match: Old e870f667 named Knott Street Dermatology contains 301 NE Knott, stepped 608m2: main south block 22.7x22.5m + north garage lobe + SW addition lobe articulate separately - model each at own height, not uniform volume
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'e870f667-9fbe-4f41-822a-970ec7e1b3b9','version':2,
  'outline':[[-122.6627913,45.5419976],[-122.6627901,45.5422042],[-122.6628309,45.5422043],[-122.6628305,45.5422698],[-122.6629451,45.5422701],[-122.6629455,45.5422004],[-122.6630803,45.5422008],[-122.663081,45.5420901],[-122.6631554,45.5420903],[-122.6631557,45.5420364],[-122.6630617,45.5420361],[-122.6630619,45.5419984],[-122.6627913,45.5419976]]},
]
footprints.use(FOOTPRINTS, name='Pearson Mortuary')
REF='07001261'; EAVE=4.6; TOTAL=7.4; AZ=35
b=B(REF,wall=(0.58,0.34,0.28),roof=(0.34,0.32,0.30),trim=(0.92,0.90,0.85),accent=(0.25,0.28,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy=0.2,-1.6,22.7,22.5
volume(b,rect_pts(cx,cy,sx,sy),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True)
openings_rect(b,cx,cy,sx,sy,0,'S',7,1.0,3.4,w=1.2,door_at=3)
openings_rect(b,cx,cy,sx,sy,0,'E',5,1.0,3.4,w=1.2)
openings_rect(b,cx,cy,sx,sy,0,'W',4,1.0,3.4,w=1.2)
porch_rect(b,cx,cy,sx,sy,0,'S',0.55,3.4,2.6,6)
volume(b,rect_pts(4,13.5,8.9,7.8),3.6,mat='brick'); roof_prism(b,4,13.5,8.9,7.8,3.6,5.6,hip=True)  # NE garage
volume(b,rect_pts(-13.2,-5.7,7.4,6.0),3.4,mat='trim'); flat_slab(b,rect_pts(-13.2,-5.7,7.4,6.0),3.4)  # west addition
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    porch_rect(b,cx,cy,sx,sy,0,'S',0.62,3.7,3.0,8)  # JUDGE r1: Tuscan porch too shallow/narrow vs south photo
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
