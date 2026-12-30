#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100011447 Burkes-Belluschi House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/100011447-*.pdf; 100011447 not digitized, substitute labelled).
# SUBSTITUTE (nomination not digitized, NPS returns PNG placeholder): Belluschi 1944-48 1st 2500sqft flat roof deep eaves ribbon windows east cedar/timber stone fireplace trellis entry
# Match: Old b9a50f00 contains 700 NW Rapidan Ter, cross/T 422m2 vs original 232m2 + later addition/teahouse; substitute evidence cannot delineate original vs addition lobe confidently in latest polygon (unchanged)
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'b9a50f00-ad46-475e-9f42-c19e96bc0dc5','version':1,
  'outline':[[-122.7091979,45.5280681],[-122.7091807,45.5282349],[-122.7092323,45.5282378],[-122.7092265,45.5283035],[-122.709327,45.5283084],[-122.7093338,45.5282319],[-122.7094929,45.5282396],[-122.7095,45.528171],[-122.7093673,45.5281637],[-122.7093796,45.528048],[-122.7092721,45.5280422],[-122.709269,45.5280716],[-122.7091979,45.5280681]]},
]
footprints.use(FOOTPRINTS, name='Burkes-Belluschi House')
REF='100011447'; EAVE=3.5; TOTAL=5.2; AZ=60
b=B(REF,wall=(0.62,0.48,0.34),roof=(0.34,0.32,0.30),trim=(0.82,0.74,0.62),accent=(0.42,0.38,0.34))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
volume(b,rect_pts(-2,3,20,8),3.35,mat='wall'); flat_slab(b,rect_pts(-2,3,21,9),3.5)
volume(b,rect_pts(0,-7,8,13),3.0); flat_slab(b,rect_pts(0,-7,9,14),3.15)
openings_rect(b,-2,3,20,8,0,'S',6,0.8,2.9,w=2.4)
openings_rect(b,0,-7,8,13,0,'E',4,0.8,2.7,w=2.2)
b.box('stone',2,3,3.5,5.2,1.5,1.1)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    openings_rect(b,-2,3,20,8,0,'N',5,0.8,2.9,w=2.2)  # JUDGE r1: ribbon windows one face only; still held
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
