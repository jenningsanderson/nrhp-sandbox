#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05000574 Pfunder, Louis, House -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/05000574-*.pdf; 100011447 not digitized, substitute labelled).
# 2.5st wood-frame foursquare roughly square plan, 2770sqft/2 floors, east front asymmetric hip porch scroll brackets, wood shingles, detached garage Myrtle; photo east primary
# Match: Old ab6ab669 contains 2211 SW Vista, elongated diagonal 273m2/23.3x19.7m bounds vs ~129m2 plan; polygon does not articulate square main lobe vs garage/patio/adjacent mass - delineation would be invented
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_multnomah_builder import B, finish, ROOT, record, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
REF='05000574'; EAVE=6.8; TOTAL=9.8; AZ=90
b=B(REF,wall=(0.74,0.66,0.56),roof=(0.42,0.39,0.36),trim=(0.92,0.89,0.83),accent=(0.25,0.30,0.28))
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
volume(b,b.pts,EAVE)
roof_prism(b,1,0,16,13,EAVE,TOTAL,yaw=-0.5,hip=True)
for f in (0,1):
 openings_rect(b,1,0,16,13,-0.5,'E',3,0.9+f*2.9,2.5+f*2.9,door_at=0 if f==0 else None)
 openings_rect(b,1,0,16,13,-0.5,'S',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,1,0,16,13,-0.5,'E',0.45,2.9,2.0,4)
dormer_rect(b,1,0,-0.5,'E',0,EAVE)
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    porch_rect(b,1,0,16,13,-0.5,'E',0.55,3.1,2.3,5)  # JUDGE r1: east porch understated; still held, lobe invented
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf",f'{REF}-render{n}.png',az=AZ)
