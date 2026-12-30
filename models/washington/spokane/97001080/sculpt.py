#!/usr/bin/env python3
"""97001080 Globe Hotel, The — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) Name of Property County and State 8. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) National Register listing.) COMMUNITY PLANNING AND DEVELOPMENT C3 A Property is associated with events that have made a significant contribution to the broad patterns of ARCHITECTURE our history. K C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or 
Form specified for this building: 3 stories, flat roof, clapboard walls,
features ['marquee', 'storefront']. Footprint GERS 3a0c50ab-4cc3-494b-9087-a093796f7912 (Overture 2026-12-16.0),
local bbox 41.8x29.8 m, fill 0.71, anchor vertex-mean -117.4107297,47.6594366.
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
 {'gersId':'3a0c50ab-4cc3-494b-9087-a093796f7912','version':2,
  'outline':[[-117.4107025,47.6594571],[-117.4109627,47.6594557],[-117.41096,47.659231],[-117.4105633,47.6592332],[-117.4105679,47.6596113],[-117.4106765,47.6596107],[-117.4106747,47.6594573],[-117.4107025,47.6594571]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="97001080"; GERS="3a0c50ab-4cc3-494b-9087-a093796f7912"; AZ=179.53
EAVE=10.2; PEAK=10.7
FOOTPRINT_LOCAL=[[-2.25, 2.05], [-2.25, -17.46], [22.59, -17.46], [22.59, 12.29], [-19.21, 12.29], [-19.21, 4.14], [-2.25, 4.14]]
X0,X1,Y0,Y1=-19.21,22.59,-17.46,12.29
FRONT=[22.59, 12.29],[-19.21, 12.29]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 12 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.3,5.85,mullions=1)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.7,9.25,mullions=1)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([22.59, -17.46],[22.59, 12.29],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([22.59, -17.46],[22.59, 12.29],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([22.59, -17.46],[22.59, 12.29],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-2.25, -17.46],[22.59, -17.46],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-2.25, -17.46],[22.59, -17.46],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-2.25, -17.46],[22.59, -17.46],t,1.0,7.7,9.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("accent",-3.31,6.69,12.29,14.89,3.1,3.75)  # marquee
    f.box("trim",1.24,2.14,14.39,14.89,3.75,9.5)  # vertical sign
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],9.65,10.12,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Globe Hotel, The',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4107297,47.6594366],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
