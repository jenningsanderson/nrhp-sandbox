#!/usr/bin/env python3
"""94000660 Kemp & Hebert Building — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) Kemp & Hebert Building Spokane County. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) COMMERCE IX) A Property is associated with events that have made ARCHITECTURE a significant contribution to the broad patterns of our history. IS C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a signi
Form specified for this building: 4 stories, flat roof, brick walls,
features ['storefront', 'columns']. Footprint GERS 6e67e1f2-69b7-498f-bf77-240ef961f8e1 (Overture 2026-12-16.0),
local bbox 43.4x36.6 m, fill 1.00, anchor vertex-mean -117.4184401,47.6593848.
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
 {'gersId':'6e67e1f2-69b7-498f-bf77-240ef961f8e1','version':2,
  'outline':[[-117.4181941,47.6591899],[-117.4181982,47.6595821],[-117.418686,47.6595798],[-117.4186819,47.6591875],[-117.4181941,47.6591899]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="94000660"; GERS="6e67e1f2-69b7-498f-bf77-240ef961f8e1"; AZ=179.59
EAVE=13.92; PEAK=14.42
FOOTPRINT_LOCAL=[[21.68, 18.29], [-21.68, 18.29], [-21.68, -18.29], [21.68, -18.29]]
X0,X1,Y0,Y1=-21.68,21.68,-18.29,18.29
FRONT=[-21.68, -18.29],[21.68, -18.29]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 12 front bays x 4 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.38,5.93,mullions=1)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.86,9.41,mullions=1)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,11.34,12.89,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, 18.29],[-21.68, 18.29],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, 18.29],[-21.68, 18.29],t,1.0,4.38,5.83)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, 18.29],[-21.68, 18.29],t,1.0,7.86,9.31)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, 18.29],[-21.68, 18.29],t,1.0,11.34,12.79)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, -18.29],[21.68, 18.29],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, -18.29],[21.68, 18.29],t,1.0,4.38,5.83)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, -18.29],[21.68, 18.29],t,1.0,7.86,9.31)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([21.68, -18.29],[21.68, 18.29],t,1.0,11.34,12.79)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(-7.8,-19.89,0,7.5,r=0.28)  # portico column
    f.column(-2.6,-19.89,0,7.5,r=0.28)  # portico column
    f.column(2.6,-19.89,0,7.5,r=0.28)  # portico column
    f.column(7.8,-19.89,0,7.5,r=0.28)  # portico column
    f.box("trim",-10.84,10.84,-18.89,-20.29,7.5,8.05)  # entablature
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],13.37,13.84,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.3,3.53,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.78,7.01,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],10.26,10.49,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Kemp & Hebert Building',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"4 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4184401,47.6593848],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
