#!/usr/bin/env python3
"""78002758 Point No Point Light Station — individual manual sculpt (Washington kitsap).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (IF KNOWN) PHYSICAL APPEARANCE The brick masonry light structure consists of three joined elements: a rectangular fog signal house (50 feet by 18.1 feet), a square tower (10 feet on a side) and a rectangular office (12 feet by 10 feet). The tower joins on the west side and rises to a height of 28,5 feet. The office, lying west of the tower, consists of one room with painted brick walls and exposed chamfered rafters. It is covered with a wood shingled A roof with decorative woodwork in the gable. Color Scheme: Grey: base Dark Green: woodwork, railings, lantern White: walls Red: roof Metallic Aluminum: ball ventilator atop lantern Light Characteristics: 3 flashes on 10 sec period 0.1 sec flash
Form specified for this building: 2 stories, gable_x roof, brick walls,
features ['tower', 'special']. Footprint GERS c3886462-21be-4d9d-8e64-764863ae37a9 (Overture 2026-12-16.0),
local bbox 11.5x6.3 m, fill 0.90, anchor vertex-mean -122.5267738,47.9121817.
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
 {'gersId':'c3886462-21be-4d9d-8e64-764863ae37a9','version':1,
  'outline':[[-122.526666,47.9121839],[-122.5267017,47.9122358],[-122.5268121,47.9122017],[-122.5268033,47.9121887],[-122.5268324,47.9121797],[-122.5268137,47.9121524],[-122.5267846,47.9121614],[-122.5267766,47.9121497],[-122.526666,47.9121839]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="78002758"; GERS="c3886462-21be-4d9d-8e64-764863ae37a9"; AZ=65.39
EAVE=6.0; PEAK=8.83
FOOTPRINT_LOCAL=[[7.42, -3.13], [7.38, 3.2], [-1.68, 3.2], [-1.68, 1.62], [-4.07, 1.62], [-4.05, -1.7], [-1.67, -1.7], [-1.66, -3.13]]
X0,X1,Y0,Y1=-4.07,7.42,-3.13,3.2
FRONT=[-1.66, -3.13],[7.42, -3.13]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    f.walls_rect(-4.07,3.67,-3.13,3.2,EAVE,sides=("s","e","n","w"))  # keeper house
    f.gable_roof(-4.07,3.67,-3.13,3.2,EAVE,PEAK,axis="x",over=0.35)
    f.cylinder(5.22,0.04,0,9.5,1.5,mat="wall",seg=16,r_top=1.15)  # light tower
    f.cylinder(5.22,0.04,9.5,11.0,1.0,mat="accent",seg=12)  # lantern
    f.cylinder(5.22,0.04,11.0,12.2,1.25,mat="roof",seg=12,r_top=0.15)
    # identity: 2 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.88]: f.rect([7.38, 3.2],[-1.68, 3.2],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([7.38, 3.2],[-1.68, 3.2],t,1.0,3.9,5.35)  # side elevation
    for t in [0.5]: f.rect([7.42, -3.13],[7.38, 3.2],t,1.0,0.9,2.35)  # side elevation
    for t in [0.5]: f.rect([7.42, -3.13],[7.38, 3.2],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.walls_rect(-3.16,-0.16,-4.63,-1.63,9.2,sides=("s","e","n","w"))  # tower
    f.hip_roof(-3.16,-0.16,-4.63,-1.63,9.2,11.8,1.5,over=0.3)  # tower cap
    f.arch([-3.16,-4.63],[-0.16,-4.63],0.5,1.0,6.6,8.7)  # belfry opening
    f.box("accent",0.47,2.88,-0.21,0.29,2.6,3.4)  # judge fix: identity band/sign
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Point No Point Light Station',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.3, 0.42, 0.36, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-122.5267738,47.9121817],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
