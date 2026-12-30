#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86003175 Benson Hotel -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/86003175-*.pdf; 100011447 not digitized, substitute labelled).
# 1913 12st French Renaissance red brick/off-white terra cotta, copper/green-tile mansard pedimented dormers, V-plan light court, Broadway entrance, 2st terra cotta base + 8st shaft + capital; 1913 rendering east/north. Parcel 100x200ft, 1913 block 100x100ft SW, 1959 southern addition
# Match: Old 6b6bd3c3 named The Benson contains 309 SW Broadway + Benson places, rectangle 1834m2 = full 100x200 parcel (NRHP point 970m north offset); delineated NORTH/1913 half 100x100ft lobe only, 1959 addition not modelled; c00c25fa 310 Park Ave rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02','version':1,
  'outline':[[-122.6788915,45.5215297],[-122.6786678,45.5214694],[-122.6783831,45.5219872],[-122.6787386,45.5220831],[-122.6788026,45.5219668],[-122.6788829,45.5218206],[-122.6790233,45.5215653],[-122.6788915,45.5215297]]},
]
footprints.use(FOOTPRINTS, name='Benson Hotel')
REF='86003175'; EAVE=38.0; TOTAL=47.0; AZ=125
b=B(REF,wall=(0.55,0.34,0.28),roof=(0.30,0.42,0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=10.5,13.5,30.5,30.5,0.91
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
volume(b,rect_pts(cx,cy,sx+0.4,sy+0.4,yaw),7.0,mat='trim')  # terra cotta base
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in range(9):
 h0=8.5+f*3.1
 openings_rect(b,cx,cy,sx,sy,yaw,'E',7,h0,h0+1.9,w=1.3)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',7,h0,h0+1.9,w=1.3)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',5,h0,h0+1.9,w=1.3)
openings_rect(b,cx,cy,sx,sy,yaw,'E',5,0.5,5.5,w=2.2,arch=True,door_at=2)
for dx in (-10,-5,0,5,10): dormer_rect(b,cx,cy,yaw,'E',dx,EAVE,w=1.7,dist=13.5)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    for dx in (-10,-5,0,5,10): dormer_rect(b,cx,cy,yaw,'S',dx,EAVE,w=1.7,dist=13.5)  # JUDGE r1: mansard dormers one face only vs rendering
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
