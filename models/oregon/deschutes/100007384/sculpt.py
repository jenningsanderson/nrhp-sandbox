#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100007384 Swanson, Norman and Frances, House, Redmond -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: SUBSTITUTE text-only: NPS Text/Photos not digitized (placeholder PNG); Oregon Heritage summary: 1966 Contemporary, Balzhiser Seder Rhodes, local natural materials, low-pitch gable broad eaves, large windows blending interior/exterior; NO photo viewed.
# Footprint-rooted on Overture GERS 1eeffa43-df6f-47d1-96a5-cd1cedd3d245 (queue area 163 m2, height 4.42958927154541, floors None, score 78.9).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1eeffa43-df6f-47d1-96a5-cd1cedd3d245','version':2,
  'outline':[[-121.182262,44.278933],[-121.182421,44.278827],[-121.182341,44.278765],[-121.182181,44.278871],[-121.182262,44.278933]]},
]
footprints.use(FOOTPRINTS, name='Swanson, Norman and Frances, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='100007384'; AZ=315; EAVE=3.2; TOTAL=4.6; FLOORS=1
b=B(REF,wall=(0.62, 0.5, 0.38),roof=(0.35, 0.3, 0.26),trim=(0.85, 0.8, 0.7),accent=(0.25, 0.25, 0.25))
FRONT=front_edge(b,AZ)
# longest edge facing within 60deg of AZ (segmented facade fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]
b.walls(EAVE)
band(b,0,0.45,'stone',0.1)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.3,arch=False,storefront=False,win_h=1.9)
band(b,0,0.7,'stone',0.12)
chimneys(b,1,TOTAL)
# independent review fix: broad-eave trim band added per substitute text (low-pitch gable, broad eaves); no photo
band(b,EAVE-0.35,EAVE,'trim',0.28)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; spacing=2.6,w=1.6 -> spacing=3.0,w=1.3
finish(b,EAVE,TOTAL,evidence='SUBSTITUTE text-only: NPS Text/Photos not digitized (placeholder PNG); Oregon Heritage summary: 1966 Contemporary, Balzhiser Seder Rhodes, local natural materials, low-pitch gable broad eaves, large windows blending interior/exterior; NO photo viewed',gaps='SUBSTITUTE text-only, no photo viewed; colours/form details inferred from Contemporary description + footprint; unseen elevations inferred plain',held=False,held_reason=None,mismatch='substitute-text-only',materials=[{'kind': 'substituteText', 'label': 'SUBSTITUTE Oregon Heritage News 2022-06-16 summary; NPS Text/Photos not digitized (placeholder), no photo viewed', 'url': 'https://omls.oregon.gov/pipermail/heritage/2022-June/001257.html'}],az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 4.42958927154541')
