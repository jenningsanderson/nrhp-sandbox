#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000287 Stettler, Frank C., House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/90000287-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st Craftsman stucco/cedar 40x47ft square formal plan, parallel gables, entry portico + porte-cochere, stucco chimneys; photo NW corner front
# Match: Old 57775086 contains 2606 NW Lovejoy, 258m2 articulated: north main square lobe + south porte-cochere lobe; claimed 53990bc7 2582 Lovejoy excluded, neighbours rejected
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
import footprints
FOOTPRINTS=[
 {'gersId':'57775086-3672-4f79-8b9a-f2be72b4cd0c','version':1,
  'outline':[[-122.7044685,45.5293707],[-122.7044717,45.5294516],[-122.7044621,45.5294531],[-122.7044662,45.5295083],[-122.7045296,45.5295098],[-122.7045299,45.5295193],[-122.7045971,45.5295193],[-122.7045966,45.5295072],[-122.7046483,45.5295048],[-122.7046469,45.5294671],[-122.704687,45.5294636],[-122.7046855,45.5294246],[-122.7046529,45.5294252],[-122.7046418,45.5293377],[-122.704571,45.5293404],[-122.7045717,45.5293607],[-122.7045353,45.5293614],[-122.7045357,45.5293721],[-122.7044685,45.5293707]]},
]
footprints.use(FOOTPRINTS, name='Stettler, Frank C., House')
REF='90000287'; EAVE=6.8; TOTAL=9.8; AZ=315
b=B(REF,wall=(0.78,0.70,0.58),roof=(0.25,0.23,0.22),trim=(0.92,0.90,0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
cx,cy,sx,sy,yaw=0.5,1.2,13.5,15.5,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy-3.8,sx,sy/2,EAVE,TOTAL,yaw=yaw)
roof_prism(b,cx,cy+3.8,sx,sy/2,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'N',4,0.9+f*2.9,2.5+f*2.9)
 openings_rect(b,cx,cy,sx,sy,yaw,'W',5,0.9+f*2.9,2.5+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'W',0.4,3.0,2.0,4)
b.box('roof',-1.6,-8.8,2.9,3.25,8.3,4.2)  # porte-cochere south lobe
for dx in (-5,1.8): b.box('trim',dx,-10.4,0,2.9,0.25,0.25)
b.chimney(3,4,TOTAL+0.6); b.chimney(-3,-2,TOTAL+0.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    roof_prism(b,cx,cy,sx*0.5,sy,EAVE+0.3,TOTAL+0.2,yaw=math.pi/2)  # JUDGE r1: parallel-gable read unclear
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf")
