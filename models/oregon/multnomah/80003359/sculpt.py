#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003359 Buehner, Philip, House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/80003359-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st Colonial Revival wood 40x80ft west front 5 bays, 2st portico paired Corinthian columns deck balustrade, pedimented dormers round-arch, east pavilion + veranda, south pergola; photo west front; seminary buildings behind/north
# Match: Old 104a4567 contains 5511 SE Hawthorne, 802m2/40.2x21m merges seminary east; delineated WEST lobe 12.2m deep x21m (house 12.2x24.4, N-S short), 513c4c6a north seminary block rejected (no address, behind/north per text)
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'104a4567-1b14-4837-84b9-653088356322','version':1,
  'outline':[[-122.6056134,45.5118728],[-122.6056112,45.5120109],[-122.6056122,45.5120402],[-122.6061261,45.5120422],[-122.6061273,45.5118777],[-122.6060132,45.5118777],[-122.6060123,45.5118533],[-122.6057018,45.5118517],[-122.6057025,45.5118723],[-122.6056134,45.5118728]]},
]
footprints.use(FOOTPRINTS, name='Buehner, Philip, House')
REF='80003359'; EAVE=7.6; TOTAL=10.4; AZ=270
b=B(REF,wall=(0.90,0.87,0.80),roof=(0.42,0.39,0.36),trim=(0.96,0.94,0.90),accent=(0.25,0.30,0.28))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy=-14,0,12.2,21.0
volume(b,rect_pts(cx,cy,sx,sy),EAVE)
roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,yaw=math.pi/2,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'W',5,0.9+f*2.9,2.7+f*2.9,door_at=2 if f==0 else None,arch=f==1)
 openings_rect(b,cx,cy,sx,sy,0,'S',3,0.9+f*2.9,2.7+f*2.9)
 openings_rect(b,cx,cy,sx,sy,0,'N',3,0.9+f*2.9,2.7+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'W',0.42,5.8,2.6,4)  # 2st portico
for dy in (-7,0,7): dormer_rect(b,cx,cy,0,'W',dy,EAVE,w=1.6,dist=4.6)
b.box('wall',-6.5,0,0,6.4,3.6,9)  # east pavilion
b.chimney(-10,-6,TOTAL+0.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    porch_rect(b,cx,cy,sx,sy,0,'W',0.5,6.2,3.0,6)  # JUDGE r1: portico columns/deck understated vs west photo
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
