#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00000801 Oregon State Bank Building -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/00000801-*.pdf; 100011447 not digitized, substitute labelled).
# 1927 1st Renaissance Revival modified-wedge flat roof ~28ft, brick/terra cotta, east facade 83'2 south 50' west 50'11 NW 59'6, round-arched windows terra cotta pilasters, chamfered entrance; photo street elevations looking SE
# Match: Old 49367861 triangle 1635m2 contains 4200 NE Sandy + 4218/1815 43rd merged adjoining; delineated SW wedge lobe by nomination facade dims along diagonal Sandy frontage, NE mass excluded
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'49367861-e9e4-472c-944b-db85bd119aaf','version':1,
  'outline':[[-122.6190441,45.5363915],[-122.6198168,45.5360386],[-122.6198205,45.5359025],[-122.619345,45.5358961],[-122.6193438,45.5359402],[-122.6192668,45.5359392],[-122.6192644,45.5361188],[-122.6192626,45.5361365],[-122.619045,45.5361361],[-122.6190441,45.5363915]]},
]
footprints.use(FOOTPRINTS, name='Oregon State Bank Building')
REF='00000801'; EAVE=8.4; TOTAL=9.2; AZ=315
b=B(REF,wall=(0.80,0.66,0.48),roof=(0.42,0.40,0.38),trim=(0.92,0.87,0.74),accent=(0.55,0.38,0.26))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
wedge=[(-31.5,-21.1),(-16,-21.4),(-16,3.0),(-31.2,-6.0)]
volume(b,wedge,EAVE); flat_slab(b,wedge,EAVE)
# arched openings: west + south faces, diagonal NW face boxes
openings_rect(b,-23.7,-13.5,15.5,15,0,'W',4,1.2,6.8,w=1.6,arch=True)
openings_rect(b,-23.7,-13.5,15.5,15,0,'S',3,1.2,6.8,w=1.6,arch=True)
for t in (0.2,0.4,0.6,0.8):
 x=-31.5+15.2*t; y=-5.7+9*t
 b.box('trim',x,y,1.1,7.0,1.9,0.25,yaw=0.53); b.box('glass',x,y,1.2,6.8,1.6,0.3,yaw=0.53)
b.box('accent',-16.2,2.6,0,7.6,2.2,2.2,yaw=0.53)  # chamfered entrance approx
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    b.box('trim',-23.7,-21.6,7.4,8.4,15.5,0.35)  # JUDGE r1: terra cotta parapet band absent south
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
