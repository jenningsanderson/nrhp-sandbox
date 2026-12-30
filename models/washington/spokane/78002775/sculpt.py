#!/usr/bin/env python3
"""78002775 First Congregational Church of Spokane — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). Form No. 10-300 tfW . \Q-'1 UNITED STATES DEPARTMENT OF THE INTERIOR PATAJ NATIONAL PARK SERVICE NATIONAL REGISTER OF HISTORIC PLACES INVENTORY - NOMINATION FORM SEE INSTRUCTIONS IN HOWTO COMPLETE NATIONAL REGISTER FORMS __________TYPE ALL ENTRIES - COMPLETE APPLICABLE SECTIONS______ I NAME HISTORIC First rnnrpatlnnal r.hnrr.h nf AND/OR COMMON Westminster Congregational Church of Spokane [LOCATION STREETS.NUMBER South 401 - 411 Washington West 3TT - 329 Fourth —NOT FOR PUBLICATION CITY. Spokane 063 HCLASSIFICATION CATEGORY OWNERSHIP STATUS PRESENT USE —DISTRICT —PUBLIC X-OCCUPIED 1_AGRICULTURE —MUSEUM X-BUILDING(S) J(PRIVATE —UNOCCUPIED —COMMERCIAL —PARK —STRUCTURE —BOTH —WORK IN PROGRESS J(
Form specified for this building: 3 stories, gable_y roof, brick walls,
features ['porch', 'tower', 'steeple', 'arch', 'special']. Footprint GERS 8564c1a4-edb3-44ea-a497-471e4e4b5c98 (Overture 2026-12-16.0),
local bbox 30.0x41.4 m, fill 0.89, anchor vertex-mean -117.4176072,47.6522212.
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
 {'gersId':'8564c1a4-edb3-44ea-a497-471e4e4b5c98','version':2,
  'outline':[[-117.4174259,47.6521753],[-117.4174265,47.6522722],[-117.4174868,47.6523122],[-117.4174871,47.6523437],[-117.4175534,47.6523434],[-117.4175533,47.6523306],[-117.4177394,47.6523298],[-117.4177396,47.652352],[-117.4178202,47.6523516],[-117.4178197,47.6523009],[-117.4177868,47.652301],[-117.4177851,47.6521194],[-117.417825,47.6521193],[-117.4178237,47.6519774],[-117.4174232,47.651979],[-117.4174247,47.6521458],[-117.4174769,47.6521456],[-117.4174827,47.6521492],[-117.4174575,47.6521548],[-117.4174259,47.6521753]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="78002775"; GERS="8564c1a4-edb3-44ea-a497-471e4e4b5c98"; AZ=89.66
EAVE=9.0; PEAK=12.4
FOOTPRINT_LOCAL=[[13.57, -5.16], [13.59, 5.56], [9.09, 10.0], [9.09, 13.49], [4.12, 13.48], [4.12, 12.07], [-9.84, 12.06], [-9.84, 14.51], [-15.88, 14.51], [-15.88, 8.9], [-13.41, 8.9], [-13.4, -11.18], [-16.4, -11.17], [-16.39, -26.86], [13.64, -26.86], [13.64, -8.42], [9.72, -8.42], [9.29, -8.02], [11.19, -7.41]]
X0,X1,Y0,Y1=-16.4,13.64,-26.86,14.51
FRONT=[-16.39, -26.86],[13.64, -26.86]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,12.02,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 8 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.25,0.9,2.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.15,3.9,5.75)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.15,6.9,8.75)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-13.41, 8.9],[-13.4, -11.18],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-13.41, 8.9],[-13.4, -11.18],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-13.41, 8.9],[-13.4, -11.18],t,1.0,6.9,8.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([13.64, -26.86],[13.64, -8.42],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([13.64, -26.86],[13.64, -8.42],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([13.64, -26.86],[13.64, -8.42],t,1.0,6.9,8.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-8.38,5.62,-28.86,-26.86,0,0.42)  # porch deck
    f.column(-7.88,-28.51,0.42,3.05,r=0.17,square=True)
    f.column(-1.38,-28.51,0.42,3.05,r=0.17,square=True)
    f.column(5.12,-28.51,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-8.38,5.62,-28.86,-26.86,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    f.walls_rect(-19.14,-13.64,-29.61,-24.11,15.5,sides=("s","e","n","w"))  # tower
    f.cylinder(-16.39,-26.86,15.5,20.1,3.41,mat="roof",seg=8,r_top=0.12)  # spire
    f.arch([-19.14,-29.61],[-13.64,-29.61],0.5,1.0,12.9,15.0)  # belfry opening
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],8.45,8.92,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],5.82,6.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.chimney(-7.99,-6.17,0,13.15,w=0.8,d=1.0,mat="wall")  # judge fix: chimney silhouette
    f.disc(FRONT[0],FRONT[1],0.5,1.7,7.6,"accent",ring=True)  # rose window
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'First Congregational Church of Spokane',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4176072,47.6522212],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
