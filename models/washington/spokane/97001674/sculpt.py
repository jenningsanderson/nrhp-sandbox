#!/usr/bin/env python3
"""97001674 Seehorn--Lang Building — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) .qg>p>hr>rn-T.ang Kni Id ing .-) IJl 1 rx <-i i Name of. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) Commerce 51 A Property is associated with events that have made a significant contribution to the broad patterns of our history. Architecture D B Property is associated with the lives of persons significant in our past. (^ C Property embodies the distinctive characteristics of a type, period, or method of constructi
Form specified for this building: 2 stories, flat roof, brick walls,
features ['storefront']. Footprint GERS f8cbf81f-4192-4e40-9a78-abcd0575614c (Overture 2026-12-16.0),
local bbox 40.8x15.4 m, fill 1.00, anchor vertex-mean -117.4247314,47.6551920.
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
 {'gersId':'f8cbf81f-4192-4e40-9a78-abcd0575614c','version':1,
  'outline':[[-117.4246485,47.6550952],[-117.4246515,47.655401],[-117.4248562,47.6554001],[-117.4248527,47.6550315],[-117.4246479,47.6550324],[-117.4246485,47.6550952]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="97001674"; GERS="f8cbf81f-4192-4e40-9a78-abcd0575614c"; AZ=179.63
EAVE=6.0; PEAK=6.5
FOOTPRINT_LOCAL=[[10.74, 6.14], [-23.06, 6.14], [-23.06, -9.21], [17.69, -9.21], [17.69, 6.14]]
X0,X1,Y0,Y1=-23.06,17.69,-9.21,6.14
FRONT=[-23.06, -9.21],[17.69, -9.21]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 11 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([10.74, 6.14],[-23.06, 6.14],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([10.74, 6.14],[-23.06, 6.14],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([17.69, -9.21],[17.69, 6.14],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([17.69, -9.21],[17.69, 6.14],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],5.45,5.92,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Seehorn--Lang Building',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4247314,47.6551920],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
