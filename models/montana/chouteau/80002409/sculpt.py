#!/usr/bin/env python3
"""MANUAL bespoke: St. Paul's Episcopal Church (80002409), Fort Benton.
Evidence read/viewed 2026-12-24: NPS Text+Photos (front north & west elev.,
west & south elev., 1979). Text: "one-story rectangular building of local
soft brick, 60 feet by 30 feet wide and 40 feet in height, it has five tall
narrow leaded glass lancet windows down each side with plain pilasters
between each. There is a large leaded glass window in the front of the
chancel... round rose window high on the rear wall over the entry. The roof
is a steep pitched gabled roof which is shingled. Twin chimneys protrude
from the rear wall and on the ridge between them is a large Celtic cross...
third chimney cuts through the side of the roof and on the front wall at
the ridge line is a fourth chimney. The entry is a low brick vestibule with
its own gabled roof and smaller cross on the ridge... low brick room is
attached to the front wall; it has a shed roof... two-foot-high concrete
curb poured around the base". Photos: front = NORTH gable with vestibule,
rose window, lancets flanking; long axis N-S; west side five lancets;
south chancel gable large lancet + low shed-roof room; chimneys along ridge.
FOOTPRINT MISMATCH SEVERE: accepted Overture polygon is 2m2, 2.0x1.8m,
heightM 1.75 - cannot be this 18.3x9.1m, 12.2m-tall church (likely a
cross/chimney fragment). Model therefore built to NOMINATION dimensions
centred on footprint centroid, north front; do not treat footprint as root.
Brick warm red-brown, roof weathered shingle grey-brown."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, os, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2f4699e8-653c-470a-89c2-fcb4faed3e22','version':1,
  'outline':[[-110.6669971,47.818234],[-110.6669769,47.8182244],[-110.66697,47.818231],[-110.6669902,47.8182406],[-110.6669971,47.818234]]},
]
footprints.use(FOOTPRINTS, name="St. Paul's Episcopal Church")
REF="80002409"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.55,0.33,0.24), roof=(0.38,0.34,0.30), trim=(0.62,0.42,0.32), accent=(0.35,0.22,0.16))
b.colors["brick"]=(0.55,0.33,0.24)
# nomination plan 30ft wide (E-W) x 60ft long (N-S), centred on footprint centroid
cx,cy=b.cx,b.cy; W,L=9.14,18.29
b.pts=[[cx-W/2,cy-L/2],[cx+W/2,cy-L/2],[cx+W/2,cy+L/2],[cx-W/2,cy+L/2]]
b.cx,b.cy=cx,cy
EAVE,RIDGE=5.6,12.19  # 40ft total height (text)
b.walls(EAVE)
# concrete curb 2ft around base (text)
for a,c in b.edges():
    n,_=b.outward(a,c); a2=[a[0]+n[0]*0.08,a[1]+n[1]*0.08]; c2=[c[0]+n[0]*0.08,c[1]+n[1]*0.08]
    b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,0.61),b.P(a2,0.61))
# steep gable roof, ridge N-S; custom slopes + gable infill N/S
for x0 in (cx-W/2-0.35,cx+W/2+0.35):
    b.quad("roof",b.P([x0,cy-L/2-0.3],EAVE),b.P([x0,cy+L/2+0.3],EAVE),b.P([cx,cy+L/2+0.3],RIDGE),b.P([cx,cy-L/2-0.3],RIDGE))
for y in (cy-L/2,cy+L/2):
    b.tri("wall",b.P([cx-W/2,y],EAVE),b.P([cx+W/2,y],EAVE),b.P([cx,y],RIDGE))
# five tall lancets each side (edges 1 east, 3 west) + pilasters between
b.face_openings(1,5,1.4,4.9,w=0.75,arch=True)
b.face_openings(3,5,1.4,4.9,w=0.75,arch=True)
for side in (-1,1):
    for k in range(6):
        y=cy-L/2+L*k/5
        b.box("trim",cx+side*(W/2+0.09),y,0.61,EAVE,0.22,0.55)
# north front (edge2): two lancets + rose window high centre
b.face_openings(2,2,1.6,4.4,w=0.85,arch=True)  # text: two lancets in rear/front end
b.box("trim",cx,cy+L/2+0.05,7.1,8.9,1.7,0.12)
b.box("glass",cx,cy+L/2+0.12,7.3,8.7,1.4,0.12)  # rose window (squared, trim ring)
# south chancel (edge0): large lancet centre
b.face_openings(0,1,1.7,5.0,w=1.5,arch=True)
# north vestibule: low brick, own gable, double doors, lancet above, small cross
VY=cy+L/2+1.35
b.box("wall",cx,VY,0,3.6,3.2,2.7)
for x0 in (cx-1.9,cx+1.9):
    b.quad("roof",b.P([x0,VY-1.55],3.6),b.P([x0,VY+1.55],3.6),b.P([cx,VY+1.55],5.5),b.P([cx,VY-1.55],5.5))
b.tri("wall",b.P([cx-1.6,VY+1.35],3.6),b.P([cx+1.6,VY+1.35],3.6),b.P([cx,VY+1.35],5.5))
b.box("door",cx,VY+1.42,0.05,2.45,1.6,0.14)
b.box("glass",cx,VY+1.42,2.7,4.3,0.65,0.14)
for sx,sy in [(-1.85,0),(1.85,0)]:
    b.box("glass",cx+sx,VY,1.3,2.7,0.14,0.6)
def cross(x,y,z,s=1.0):
    b.box("trim",x,y,z,z+1.15*s,0.13*s,0.13*s)
    b.box("trim",x,y,z+0.72*s,z+0.86*s,0.72*s,0.13*s)
cross(cx,VY+1.2,5.5,0.9)
cross(cx,cy-L/2+0.4,RIDGE,1.45)   # large Celtic cross, south ridge (text/photo)
# south low shed-roof room (photo2)
b.box("wall",cx+1.2,cy-L/2-1.15,0,2.5,5.6,2.3)
b.box("roof",cx+1.2,cy-L/2-1.15,2.5,2.72,6.0,2.7)
# four brick chimneys along ridge/slopes (text+photos)
for y,xoff in [(cy+L/2-0.7,0),(cy+L/2-2.6,0),(cy-2.0,1.4),(cy-L/2+2.2,0)]:
    b.box("brick",cx+xoff,y,RIDGE-2.2,RIDGE+1.1,0.6,0.6)
    b.box("trim",cx+xoff,y,RIDGE+1.1,RIDGE+1.27,0.78,0.78)
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out)
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed; nomination dimensions due to footprint failure","script":f"models/montana/chouteau/80002409/sculpt.py","iterations":3,"independentReview":"render3 (independent): HELD - footprint 2m2 cannot root 60x30ft church; geometry fixes only (2 front lancets per text, rose ring, taller vestibule, slimmer chimneys); openings quad fix via shared builder","verdict":"HELD - severe footprint mismatch, needs re-match before pass",
  "gaps":["SEVERE footprint mismatch - see footprintMismatch; orientation north-front from photo captions, plan centred on footprint centroid only","Rose window squared at this polygon count; leaded-glass detail not modelled","Chimney positions reconciled from text+2 photos, approximate"],
  "footprintMismatch":"SEVERE: Overture polygon 2m2 (2.0x1.8m, heightM 1.75) vs nomination 60x30ft, 40ft high. Polygon cannot root model; built to nomination dims centred on centroid. Match needs parent review/re-match."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["60 feet by 30 feet wide and 40 feet in height, it has five tall narrow leaded glass lancet windows down each side","round rose window high on the rear wall over the entry","entry is a low brick vestibule with its own gabled roof and smaller cross on the ridge"]},
 "heights":{"eaveM":EAVE,"totalM":RIDGE+1.27,"heightSource":"nomination 40ft ridge; eave photo proportion"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(out, _Path(__file__).resolve().parent / 'candidate.gltf')
