#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000137 Giesy--Failing House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/91000137-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st English Cottage brick 1st/stucco 2nd, double bellcast gable intersecting east front gable, shed dormers casements, hooded stained-glass entrance east, balconies, south brick terrace; photo east front; no plan dims in nomination
# Match: Old 6869fe23 contains 1965 SW Montgomery Pl but sprawling 400m2/25.8x27.7m irregular incl terraces/decks/garage; no delineated main-block lobe articulates (east protrusion + south terrace + west mass merge), neighbours addressed 1987/1993 rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'6869fe23-6b15-4d1e-b305-364c193cc6f4','version':2,
  'outline':[[-122.6993063,45.5136476],[-122.6993025,45.5136649],[-122.6994515,45.5137137],[-122.6994916,45.5136565],[-122.6995658,45.5136739],[-122.6995754,45.5136346],[-122.6996047,45.5136418],[-122.6996196,45.5136243],[-122.6996083,45.5136198],[-122.6996317,45.5135928],[-122.6996341,45.5135394],[-122.6995959,45.5135308],[-122.6996001,45.5135229],[-122.6994941,45.513492],[-122.6995092,45.5134776],[-122.6994507,45.5134646],[-122.6994381,45.5134821],[-122.6994134,45.5135358],[-122.6993886,45.5135285],[-122.6993657,45.5135712],[-122.6993884,45.5135817],[-122.6993751,45.5135836],[-122.6993757,45.5135977],[-122.6993466,45.5135935],[-122.6993261,45.5136409],[-122.6993441,45.5136453],[-122.6993355,45.5136533],[-122.6993063,45.5136476]]},
]
footprints.use(FOOTPRINTS, name='Giesy--Failing House')
REF='91000137'; EAVE=6.6; TOTAL=9.8; AZ=90
b=B(REF,wall=(0.84,0.80,0.72),roof=(0.33,0.31,0.29),trim=(0.90,0.87,0.80),accent=(0.25,0.28,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
volume(b,b.pts,3.3,mat='brick'); volume(b,b.pts,EAVE,mat='wall',h0=3.3)
roof_prism(b,0,0,22,17,EAVE,TOTAL,yaw=0.25)
roof_prism(b,8,2,9,8,EAVE,TOTAL-0.6,yaw=1.35)
for f in (0,1):
 openings_rect(b,0,0,22,17,0.25,'E',4,0.9+f*2.9,2.5+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,0,0,22,17,0.25,'S',5,0.9+f*2.9,2.5+f*2.9)
b.box('accent',11.5,2,0,2.9,1.2,2.2,yaw=0.25)  # hooded entrance
b.chimney(-2,2,TOTAL+0.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    b.box('brick',4,-10.5,0,0.5,10,4,yaw=0.25)  # JUDGE r1: south terrace absent; still held, lobe not delineated
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
