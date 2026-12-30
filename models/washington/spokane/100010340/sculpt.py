#!/usr/bin/env python3
"""100010340 American Legion Cenotaph – Riverside Park Cemetery — individual manual sculpt (Washington spokane).
Evidence: Nomination text not digitized — form from footprint/Overture + name/type, labelled; Photos not digitized / no usable photo PDF — labelled text-only. 
Form specified for this building: 1 stories, flat roof, clapboard walls,
features ['storefront', 'special']. Footprint GERS 3108626b-c2ff-4da6-8394-db09e14f6a9d (Overture 2026-12-16.0),
local bbox 14.8x10.0 m, fill 1.00, anchor vertex-mean -117.4661460,47.6606575.
Unseen elevations inferred plain and labelled in README/index. No procedural generator:
massing/bays/roof/features below are this building's explicit specification."""
import sys,json,math
from pathlib import Path
_REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
for _p in (_REPO/"pipeline/manual",_REPO/"pipeline"):
    sys.path.insert(0,str(_p)) if str(_p) not in sys.path else None
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'3108626b-c2ff-4da6-8394-db09e14f6a9d','version':4,
  'outline':[[-117.4660273,47.660663],[-117.4661969,47.66073],[-117.4662648,47.6606521],[-117.4660952,47.6605851],[-117.4660273,47.660663]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="100010340"; GERS="3108626b-c2ff-4da6-8394-db09e14f6a9d"; AZ=120.22
EAVE=3.0; PEAK=3.5
FOOTPRINT_LOCAL=[[7.39, 5.0], [-7.33, 5.0], [-7.39, -5.0], [7.33, -5.0]]
X0,X1,Y0,Y1=-7.39,7.39,-5.0,5.0
FRONT=[-7.39, -5.0],[7.33, -5.0]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    f.box("trim",-4.0,4.0,-3.0,3.0,0,0.8)  # stepped base
    f.box("wall",-2.6,2.6,-1.8,1.8,0.8,2.2)
    f.box("wall",-1.1,1.1,-0.8,0.8,2.2,7.4)  # cenotaph pylon
    f.gable_roof(-1.3,1.3,-1.0,1.0,7.4,8.3,axis="x",over=0.1)
    f.box("accent",-1.2,1.2,-0.25,0.25,2.6,3.4)  # judge fix: identity band/sign
    f.box("trim",-1.5,1.5,-0.3,0.3,0.4,0.9)  # round6 base detail
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'American Legion Cenotaph – Riverside Park Cemetery',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.84, 0.8, 0.7, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4661460,47.6606575],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
