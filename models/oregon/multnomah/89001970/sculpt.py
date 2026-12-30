#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89001970 Gedamke, William, House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/89001970-*.pdf; 100011447 not digitized, substitute labelled).
# 2st Queen Anne cottage tri-gabled ell 25x40ft L-plan, patterned shingles 2nd, beveled bays jetties brackets, porch in ell angle, central brick chimney octagonal window east; photo view south front on Powell
# Match: Old 9477ef93 rectangle 704m2/21.3x34.8m contains Gresham Family Medicine place, exact 1304 E Powell point 56m SW outside polygon; no house-scale lobe, neighbours commercial 1294/1312 Powell - identity/siting not converged, house may be replaced
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'9477ef93-4cd7-4efb-9fa3-c39ba3b24705','version':1,
  'outline':[[-122.4179012,45.4977583],[-122.4179004,45.4978344],[-122.4181731,45.4978358],[-122.4181763,45.4975225],[-122.4179299,45.4975212],[-122.4179291,45.4976016],[-122.4179167,45.4976016],[-122.4179151,45.4977583],[-122.4179012,45.4977583]]},
]
footprints.use(FOOTPRINTS, name='Gedamke, William, House')
REF='89001970'; EAVE=6.4; TOTAL=11.0; AZ=145
b=B(REF,wall=(0.76,0.66,0.52),roof=(0.40,0.36,0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
# held form sculpt only, sited on SW lobe of merged polygon - NOT publishable siting
cx,cy,sx,sy=-3,-9,7.6,12.2
volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,yaw=math.pi/2)
volume(b,rect_pts(cx+4,cy-3,6,7),5.6); roof_prism(b,cx+4,cy-3,6,7,5.6,8.8)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'N',2,0.9+f*2.9,2.5+f*2.9,door_at=0 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,0,'E',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'N',0.6,2.8,1.8,3)
b.chimney(cx,cy,TOTAL+0.7)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    b.box('glass',cx+sx/2+0.1,cy+2,4.2,5.2,0.25,0.9)  # JUDGE r1: octagonal east window absent; still held identity
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
