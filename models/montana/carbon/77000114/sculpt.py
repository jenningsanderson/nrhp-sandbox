#!/usr/bin/env python3
"""MANUAL bespoke: Ewing-Snell Ranch house (77000114), Dryhead. Matched
footprint is the ranch HOUSE (10.1x9.9m, 69m2), not shop/chicken house.
Evidence read/viewed 2026-12-24: NPS Text+Photos (front view looking west,
rear view looking east, 1973-74). Text: "one-story, hipped roof structure.
Completed in an L-plan of lap-joint, round log construction, it has a front
gable end. In filling the angle, a modern shed roofed porch, sheltering
separate entrances to the kitchen and living room... A shed roofed side
porch opens into the kitchen wing... modern fireplace at the rear wall
extends into a massive exterior brick chimney. Typically, two-over-two-light
sash fill the window openings. The roof is covered with roll roofing";
"plain board trim was repaired and repainted". Photos: front (east) white-
painted gable wing left with paired sash, log walls, deep porch across
centre/right under main hip roof, white trim; rear: massive brick chimney
centre, hip roof, log walls, small sash. Overture heightM 3.27 taken as
eave; ridge 5.2 by photo. Log brown, roll roofing dark grey-brown."""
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
 {'gersId':'bad26195-d872-4182-b69d-5f73a71fbfeb','version':4,
  'outline':[[-108.2642111,45.0840413],[-108.2642866,45.0840505],[-108.2643052,45.0839752],[-108.2641894,45.083961],[-108.2641772,45.0840106],[-108.2642175,45.0840155],[-108.2642111,45.0840413]]},
]
footprints.use(FOOTPRINTS, name='Ewing-Snell Ranch')
REF="77000114"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.42,0.32,0.22), roof=(0.30,0.27,0.24), trim=(0.90,0.88,0.82), accent=(0.35,0.22,0.15))
EAVE,RIDGE=3.27,4.85  # independent review: photo hip pitch is low
b.colors["brick"]=(0.48,0.26,0.18)
b.walls(EAVE)
b.gable_roof(EAVE,RIDGE,hip=True)  # hipped main roof (text+rear photo)
# front gable end (east, photo1 left wing): white gable triangle + paired sash
# eastmost edge idx3 (3.1,-5.8)-(4.0,-0.3); add gable cap above it
a,c=b.edges()[3]; mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.tri("trim",b.P(a,EAVE),b.P(c,EAVE),b.P(mid,RIDGE-0.85))
b.face_openings(3,2,1.15,2.55,w=0.9)
# sash windows around log walls (2/2, plain board trim)
for idx,count in [(0,2),(1,2),(2,2),(4,1),(5,1)]:
    b.face_openings(idx,count,1.15,2.55,w=0.9)
# shed-roofed porch filling L angle, front/east side, two entrances (text)
b.porch(3,width_frac=0.95,h=2.75,depth=1.9)
b.face_openings(3,2,0.05,2.3,w=0.95,door_at=0)
b.face_openings(3,2,0.05,2.3,w=0.95,door_at=1)
# massive exterior brick chimney at rear wall (west, photo3 centre)
b.box("brick",-5.9,0.0,0,5.9,1.05,1.05)
b.box("stone",-5.9,0.0,5.9,6.05,1.25,1.25)
# concrete sill/base replacement (text: sill logs replaced with concrete)
for a,c in b.edges():
    n,L=b.outward(a,c); a2=[a[0]+n[0]*0.07,a[1]+n[1]*0.07]; c2=[c[0]+n[0]*0.07,c[1]+n[1]*0.07]
    b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,0.45),b.P(a2,0.45))
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out)
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed","script":f"models/montana/carbon/77000114/sculpt.py","iterations":4,"independentReview":"render3 (independent): chimney slimmed/lowered and moved to rear wall, hip ridge lowered; openings quad fix via shared builder",
  "gaps":["Complex of 2+ contributing buildings: only matched ranch house modelled, shop/chicken house/sheds excluded","Hip+front-gable junction simplified; porch roof is slab, posts plain","Log chinking texture not modelled; colours inferred (B&W photos)"],
  "footprintMismatch":"Footprint 10.1x9.9m L-ish polygon followed; house L-plan reads weakly in ML polygon, flagged."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["one-story, hipped roof structure. Completed in an L-plan of lap-joint, round log construction, it has a front gable end","modern shed roofed porch, sheltering separate entrances to the kitchen and living room","massive exterior brick chimney"]},
 "heights":{"eaveM":EAVE,"totalM":6.05,"heightSource":"Overture heightM as eave; ridge/chimney photo proportion"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(out, _Path(__file__).resolve().parent / 'candidate.gltf')
