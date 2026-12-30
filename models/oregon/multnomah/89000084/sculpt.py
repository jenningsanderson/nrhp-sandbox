#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000084 Krouse, Nettie, Fourplex -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/89000084-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st U-plan fourplex, low hip comp shingle, full-length front porch square columns, 2 corbelled brick chimneys, wings back with hip roofs, courtyard deck between wings, east garage; photo east/north looking SW
# Match: Old 7f050316 rectangle 12.6x18.2m/230m2 contains 2110/2112 SE Main (2106 address at NW corner); rectangle is U outer bounds filling courtyard - model U void, not solid; 390848e1 2118/2120 rejected neighbour
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'7f050316-3c3a-450f-801c-f079ca0af7ed','version':1,
  'outline':[[-122.6441646,45.5133206],[-122.6441635,45.5134845],[-122.6443253,45.513485],[-122.6443264,45.5133211],[-122.6441646,45.5133206]]},
]
footprints.use(FOOTPRINTS, name='Krouse, Nettie, Fourplex')
REF='89000084'; EAVE=6.6; TOTAL=9.2; AZ=145
b=B(REF,wall=(0.85,0.82,0.74),roof=(0.25,0.23,0.22),trim=(0.92,0.90,0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
# U: north front bar + two south legs, courtyard void centre-south
vols=[(0,6.4,12.6,5.4),(-4.4,-2.6,3.8,12.8),(4.4,-2.6,3.8,12.8)]
for cx,cy,sx,sy in vols:
 volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,hip=True,yaw=math.pi/2) if sy>sx else roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True)
for f in (0,1):
 openings_rect(b,0,6.4,12.6,5.4,0,'N',6,0.9+f*2.9,2.5+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,-4.4,-2.6,3.8,12.8,0,'W',4,0.9+f*2.9,2.5+f*2.9)
 openings_rect(b,4.4,-2.6,3.8,12.8,0,'E',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,0,6.4,12.6,5.4,0,'N',0.95,2.9,1.9,6)
b.chimney(-4.4,2,TOTAL+0.6); b.chimney(4.4,2,TOTAL+0.6)
b.box('stone',0,-3,0,0.3,5.0,10.0)  # courtyard deck
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    porch_rect(b,0,6.4,12.6,5.4,0,'N',0.98,3.1,2.2,7)  # JUDGE r1: full-length porch understated vs text/photo
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
