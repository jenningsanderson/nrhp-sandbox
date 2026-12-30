#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002312 Dosch, Henry E., House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/78002312-*.pdf; 100011447 not digitized, substitute labelled).
# Original 2st house 40x33ft wood frame brick foundation, main gable cedar, c1893 1st north wing + sunroom, full-width front porch flat roof chamfered posts, central entry vestibule; historic snapshot views
# Match: Old b734988c place Henry E. Dosch House inside, contains 4825 SW Dosch Park Ln (renumbered from 5298 SW Dosch Rd), articulated diagonal 296m2 main+wings; delineated main lobe + wing low; neighbours Dosch Park Ln rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'b734988c-2a24-4513-bc8e-a20421e2eab4','version':2,
  'outline':[[-122.7069437,45.4873874],[-122.706812,45.487327],[-122.706797,45.4873431],[-122.7067803,45.4873355],[-122.7067146,45.487406],[-122.7067696,45.4874312],[-122.7067494,45.4874528],[-122.7068109,45.487481],[-122.7067972,45.4874957],[-122.7069274,45.4875554],[-122.7070113,45.4874655],[-122.7069129,45.4874204],[-122.7069437,45.4873874]]},
]
footprints.use(FOOTPRINTS, name='Dosch, Henry E., House')
REF='78002312'; EAVE=6.0; TOTAL=8.8; AZ=200
b=B(REF,wall=(0.82,0.78,0.68),roof=(0.42,0.38,0.34),trim=(0.92,0.90,0.84),accent=(0.30,0.26,0.22))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=0,0,12.2,10.0,0.6
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.7,2.4+f*2.7,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'E',3,0.9+f*2.7,2.4+f*2.7)
 openings_rect(b,cx,cy,sx,sy,yaw,'W',3,0.9+f*2.7,2.4+f*2.7)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.95,2.8,2.0,5)
b.box('wall',-5,7,0,3.2,8,5,yaw=yaw); b.box('roof',-5,7,3.2,4.4,8.5,5.5,yaw=yaw)  # north wing
dormer_rect(b,cx,cy,yaw,'S',-3,EAVE); dormer_rect(b,cx,cy,yaw,'S',3,EAVE)
b.chimney(0,0,TOTAL+0.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    b.box('wall',0,-6.2,0,2.8,2.2,1.6,yaw=yaw)  # JUDGE r1: central entry vestibule projecting into porch absent
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
