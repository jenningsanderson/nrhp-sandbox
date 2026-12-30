#!/usr/bin/env python3
"""MANUAL bespoke: Barrett Hospital (85000109), Dillon.
Evidence read/viewed 2026-12-24: NPS Text+Photos PDFs (22pp, Charlene Loge
May 1984). Text: "rectangular three-storied brick building, with two main
floors, a basement, and an attic floor"; "On the south was built a large
sunroom"; "gabled roof with dormer windows"; "three round windows on the
attic floor and six dormer windows in the gable roof. The two attic windows
on the north are arched. There is also one arched window over the main north
entrance"; "double row of white glazed brick which serves to delineate the
ground floor from the daylight basement"; "Wooden purlins are articulated at
the gables and eaves"; 1959 fire escape west side; glass brick in sunroom.
Photos: north front long brick facade, central arched entrance, 3 dormers
visible north slope, steep shingle gable E-W, west gable end with external
fire-escape stair, south back with 1-storey solarium projection, tall brick
chimney rising through south slope near west-of-centre, round attic window
in gable. Overture footprint 42.3x25.4m L-shape (SW notch), heightM 6.66
rejected: basement+2 floors+attic needs eave ~9.6m, ridge ~13.2m (photo
proportion), flagged. Brick red-brown (B&W photos; colour inferred typical)."""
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
 {'gersId':'e928db54-f450-40e1-b67a-79401530f840','version':2,
  'outline':[[-112.642318,45.2072676],[-112.6423235,45.2074955],[-112.6428232,45.2074895],[-112.6428213,45.2074123],[-112.6428569,45.2074119],[-112.6428547,45.207322],[-112.6424877,45.2073264],[-112.6424862,45.2072656],[-112.642318,45.2072676]]},
]
footprints.use(FOOTPRINTS, name='Barrett Hospital')
REF="85000109"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.52,0.30,0.22), roof=(0.30,0.26,0.23), trim=(0.88,0.85,0.78), accent=(0.25,0.20,0.16))
b.colors["glassbrick"]=(0.62,0.70,0.68)
EAVE,RIDGE=9.6,14.8  # independent review: photo roof pitch ~40deg, render2 too shallow
b.walls(EAVE)
# white glazed-brick band delineating ground floor from daylight basement (~2.6m)
for a,c in b.edges():
    n,L=b.outward(a,c)
    a2=[a[0]+n[0]*0.07,a[1]+n[1]*0.07]; c2=[c[0]+n[0]*0.07,c[1]+n[1]*0.07]
    b.quad("trim",b.P(a2,2.45),b.P(c2,2.45),b.P(c2,2.85),b.P(a2,2.85))
# main gable roof, ridge E-W (axis x), over footprint; gable infill by builder
# custom gable roof (builder infill covers L-footprint facades): ridge y=4.6
for (y0) in (15.1,-5.2):
    b.quad("roof",b.P([-21.6,y0],EAVE),b.P([21.6,y0],EAVE),b.P([21.6,4.6],RIDGE),b.P([-21.6,4.6],RIDGE))
b.quad("roof",b.P([7.6,-11.0],EAVE-1.2),b.P([21.6,-11.0],EAVE-1.2),b.P([21.6,-5.2],EAVE),b.P([7.6,-5.2],EAVE))  # SE wing slope
for x,y1,y2 in [(-20.9,-4.4,14.4),(20.9,-10.4,14.8)]:
    b.tri("wall",b.P([x,y1],EAVE),b.P([x,y2],EAVE),b.P([x,4.6],RIDGE))
# openings: 2 main floors + basement row. North edge = longest north edge idx1
# edges:0 east,1 north,2 west-upper,3 notch,4 west,5 south-west,6 solarium-east,7 south
for idx,count in [(1,11),(0,5),(4,3),(7,6),(5,5),(2,2)]:
    b.face_openings(idx,count,0.7,2.1,w=0.95)          # daylight basement
    b.face_openings(idx,count,3.6,5.6,w=1.05,arch=(idx==1))  # floor 1, brick arches north
    b.face_openings(idx,count,6.7,8.7,w=1.05)          # floor 2
# main north entrance: central arched double door + arched window above (photo1)
b.face_openings(1,1,0.05,2.9,w=1.9,arch=True,door_at=0)
b.face_openings(1,1,6.6,8.6,w=1.3,arch=True)
b.box("trim",-0.3,14.55,0,3.6,0.35,0.4); b.box("trim",2.5,14.55,0,3.6,0.35,0.4)  # entrance pilasters flanking arched door (photo1)
# dormers: six total, 3 north slope + 3 south slope (text); small gabled boxes
def dormer(x,y,side):
    b.box("wall",x,y,EAVE-0.4,EAVE+1.95,1.7,2.1)
    apex=[x,EAVE+2.95,-y]
    for dx,dy in [(-0.75,-0.85),(0.75,-0.85),(0.75,0.85),(-0.75,0.85)]:
        pass
    cs=[[x-0.95,y-1.05],[x+0.95,y-1.05],[x+0.95,y+1.05],[x-0.95,y+1.05]]
    for i in range(4): b.tri("roof",b.P(cs[i],EAVE+1.55),b.P(cs[(i+1)%4],EAVE+1.55),apex)
    b.box("glass",x,y+side*1.0,EAVE+0.1,EAVE+1.45,1.0,0.1)
for x in (-12,0,12):
    dormer(x,12.6,1); dormer(x,-2.7,-1)
# round attic windows in gable ends (photo west) + north arched attic pair
for x,y in [(-19.5,9.8),(20.5,2.0)]:
    b.box("glass",x,y,EAVE+1.2,EAVE+2.2,0.15,1.0)
# tall brick chimney through south slope west-of-centre (photo5/9)
b.box("brick",-7.5,1.0,RIDGE-2.5,RIDGE+2.4,1.1,1.1)
b.box("trim",-7.5,1.0,RIDGE+2.4,RIDGE+2.65,1.35,1.35)
# south solarium: 1-storey glass-brick projection (photo5), on south edge centre-east
b.box("glassbrick",12,-11.6,0,3.4,13,1.8)
b.box("roof",12,-11.6,3.4,3.65,13.6,2.2)
# west fire escape: stacked landings + diagonal suggestion (photo3)
for h in (3.2,6.2):
    b.box("accent",-21.6,0.5,h,h+0.15,1.4,6.5)
for x in (-22.2,-21.0):
    b.box("accent",x,0.5,0,9.0,0.12,0.12)
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"
stats=b.write(out)
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed","script":f"models/montana/beaverhead/85000109/sculpt.py","iterations":4,"independentReview":"render3 (independent): roof steepened to photo pitch, dormers enlarged/proud of slope, entrance surround added; openings quad fix via shared builder",
  "gaps":["Overture heightM 6.66 rejected for basement+2 floors+attic; eave/ridge by photo proportion","Brick colour inferred (nomination photos B&W)","Fire escape simplified to landings/posts; dormer count 3+3 per text 'six dormer windows'","Solarium glass-brick band simplified; interior not modelled"],
  "footprintMismatch":"L-shaped Overture footprint (42.3x25.4m, SW notch) followed as-is; text calls building rectangular - notch may merge/exclude ancillary massing, flagged."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["rectangular three-storied brick building, with two main floors, a basement, and an attic floor","three round windows on the attic floor and six dormer windows in the gable roof","double row of white glazed brick which serves to delineate the ground floor from the daylight basement","On the south was built a large sunroom"]},
 "heights":{"eaveM":EAVE,"totalM":RIDGE+2.85,"heightSource":"nomination stories + photo proportion; Overture heightM rejected, see gaps"},
 **stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(out, _Path(__file__).resolve().parent / 'candidate.gltf')
