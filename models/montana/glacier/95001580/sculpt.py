#!/usr/bin/env python3
"""MANUAL bespoke: Two Medicine Campground Camptender's Cabin (95001580),
Glacier NP, Building #145. Evidence read/viewed 2026-12-24: NPS Text+Photos
(view to NE = front, view to SW = rear, interiors). Text: "single-story log
dwelling with a square footprint... stone-pier foundation... front-gable
log-frame roof... exposed rafters and purlins, and a wide eave overhang. The
front gable extends approximately two feet beyond the side walls to protect
the entry. Log columns and an exposed log-truss system support this
extension. The logs are joined with saddle notches and are chinked with
painted cement... Front (south) elevation... vertical-plank/four-light door
... flanked to the west by a six-light awning window. A six-light awning
window is centered within the west elevation. The rear (north) elevation
contains a paneled door... no features on the east elevation... building is
painted brown... door and window surrounds are painted white". Photos: dark
brown horizontal logs with pale chinking, steep shingle gable, front log
truss + two log posts, metal stove chimney near rear slope. Footprint is a
rotated square (12.7x11.7 bbox, 74m2); front edge = south edge idx0.
No Overture height: eave 2.9/ridge 5.4 by photo proportion."""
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
 {'gersId':'a27149ca-c0c8-434b-8cb3-e41d9ef192ec','version':1,
  'outline':[[-113.3662111,48.4882585],[-113.3660842,48.4882052],[-113.3660395,48.4882575],[-113.3661665,48.4883108],[-113.3662111,48.4882585]]},
]
footprints.use(FOOTPRINTS, name="Two Medicine Campground Camptender's Cabin")
REF="95001580"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.36,0.25,0.16), roof=(0.33,0.29,0.25), trim=(0.92,0.90,0.84), accent=(0.28,0.19,0.12))
EAVE,RIDGE=2.9,5.9  # independent review: photo front-gable pitch steeper than render2
b.walls(EAVE)
# chinking bands: pale horizontal strips on all walls (photo: strong banding)
b.colors["chink"]=(0.72,0.66,0.55)
for h in (0.4,0.78,1.16,1.54,1.92,2.3,2.62):
    for a,c in b.edges():
        n,L=b.outward(a,c); a2=[a[0]+n[0]*0.05,a[1]+n[1]*0.05]; c2=[c[0]+n[0]*0.05,c[1]+n[1]*0.05]
        b.quad("chink",b.P(a2,h),b.P(c2,h),b.P(c2,h+0.055),b.P(a2,h+0.055))
# front-gable roof: ridge perpendicular to front (south) edge idx0, i.e. NE-SW
a,c=b.edges()[0]; d=[c[0]-a[0],c[1]-a[1]]; L=math.hypot(*d)
# custom front-gable roof on rotated square corners A,B,C,D
A,Bc,C,D=b.pts[0],b.pts[1],b.pts[2],b.pts[3]
Mf=[(A[0]+Bc[0])/2,(A[1]+Bc[1])/2]; Mr=[(D[0]+C[0])/2,(D[1]+C[1])/2]
b.quad("roof",b.P(A,EAVE),b.P(D,EAVE),b.P(Mr,RIDGE),b.P(Mf,RIDGE))
b.quad("roof",b.P(Bc,EAVE),b.P(C,EAVE),b.P(Mr,RIDGE),b.P(Mf,RIDGE))
b.tri("wall",b.P(A,EAVE),b.P(Bc,EAVE),b.P(Mf,RIDGE))
b.tri("wall",b.P(D,EAVE),b.P(C,EAVE),b.P(Mr,RIDGE))
# front (idx0): door east-of-centre + six-light awning window west (text)
b.face_openings(0,2,1.25,2.15,w=0.95,door_at=1)  # text: one awning window west of door
# west elevation (idx3): centred awning window; east (idx1): none (text)
b.face_openings(3,1,1.25,2.15,w=0.95)
# rear (idx2): paneled door above sill
b.face_openings(2,1,0.35,2.25,w=0.95,door_at=0)
# front gable extension on log columns + truss beam (photo1, text ~2ft)
n,_=b.outward(a,c)
for t in (0.08,0.38,0.62,0.92):  # photo1: four log columns under front gable
    px=a[0]+d[0]*t+n[0]*0.85; py=a[1]+d[1]*t+n[1]*0.85
    b.box("accent",px,py,0,EAVE+0.55,0.34,0.34)
p1=[a[0]+d[0]*0.05+n[0]*0.85,a[1]+d[1]*0.05+n[1]*0.85]
p2=[a[0]+d[0]*0.95+n[0]*0.85,a[1]+d[1]*0.95+n[1]*0.85]
mid=[(p1[0]+p2[0])/2,(p1[1]+p2[1])/2]
b.quad("accent",b.P(p1,EAVE+0.45),b.P(p2,EAVE+0.45),b.P(p2,EAVE+0.8),b.P(p1,EAVE+0.8))
b.box("accent",mid[0],mid[1],EAVE+0.8,RIDGE+0.15,0.3,0.3)  # king post
# stone-pier foundation suggestion + stove chimney (photo1 left)
for a2,c2 in b.edges():
    nn,_=b.outward(a2,c2); q1=[a2[0]+nn[0]*0.06,a2[1]+nn[1]*0.06]; q2=[c2[0]+nn[0]*0.06,c2[1]+nn[1]*0.06]
    b.quad("stone",b.P(q1,0),b.P(q2,0),b.P(q2,0.4),b.P(q1,0.4))
b.box("accent",-2.2,2.6,RIDGE-1.2,RIDGE+0.55,0.18,0.18)  # thin stove pipe (photo1)
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out); Path(__file__).with_name("candidate.gltf").write_bytes(out.read_bytes())  # own model for county_package legacy lookup
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed","script":f"models/montana/glacier/95001580/sculpt.py","iterations":4,"independentReview":"render3 (independent): front reduced to text door+1 window, four log columns, chinking thinned, ridge steepened, stove pipe thinned; openings quad fix via shared builder",
  "gaps":["No Overture height; eave/ridge photo proportion","Front compass: text says south, footprint edge faces SW - building rotated, flagged","Log truss simplified to posts+beam+king post; saddle-notch log ends not modelled"],
  "footprintMismatch":"Rotated-square Overture footprint followed; 74m2 is large for camptender cabin but consistent with square plan in text."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["single-story log dwelling with a square footprint","front gable extends approximately two feet beyond the side walls to protect the entry. Log columns and an exposed log-truss system support this extension","building is painted brown"]},
 "heights":{"eaveM":EAVE,"totalM":RIDGE+0.55,"heightSource":"photo proportion; no Overture height"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)
