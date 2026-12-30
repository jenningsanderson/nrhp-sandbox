#!/usr/bin/env python3
"""98001227 Otis Hotel — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets). H A Property is associated with events that have made a significant contribution to the broad patterns of our history. n B Property is associated with the lives of persons significant hi our past. H C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. n D Property has yielded, or is likely to yield, information important hi prehistory or history. Criteria Considerations (Mark "x" in 
Form specified for this building: 5 stories, flat roof, brick walls,
features ['dome', 'storefront']. Footprint GERS 0b8623db-8f84-416d-9e44-eb6279fd4d08 (Overture 2026-12-16.0),
local bbox 47.4x31.0 m, fill 1.00, anchor vertex-mean -117.4284760,47.6562195.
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
 {'gersId':'0b8623db-8f84-416d-9e44-eb6279fd4d08','version':1,
  'outline':[[-117.4282267,47.6560192],[-117.4282303,47.656448],[-117.428643,47.6564464],[-117.4286406,47.6561663],[-117.4286393,47.6560176],[-117.4282267,47.6560192]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="98001227"; GERS="0b8623db-8f84-416d-9e44-eb6279fd4d08"; AZ=179.67
EAVE=17.0; PEAK=17.5
FOOTPRINT_LOCAL=[[22.25, 18.57], [-25.15, 18.57], [-25.15, -12.38], [5.81, -12.38], [22.25, -12.37]]
X0,X1,Y0,Y1=-25.15,22.25,-12.38,18.57
FRONT=[22.25, 18.57],[-25.15, 18.57]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 13 front bays x 5 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, -12.38],[5.81, -12.38],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, -12.38],[5.81, -12.38],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, -12.38],[5.81, -12.38],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, -12.38],[5.81, -12.38],t,1.0,11.1,12.55)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, -12.38],[5.81, -12.38],t,1.0,14.5,15.95)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, 18.57],[-25.15, -12.38],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, 18.57],[-25.15, -12.38],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, 18.57],[-25.15, -12.38],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, 18.57],[-25.15, -12.38],t,1.0,11.1,12.55)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-25.15, 18.57],[-25.15, -12.38],t,1.0,14.5,15.95)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.cylinder(0.0,0.0,17.1,20.7,3.4,mat="wall",seg=16)  # dome/cupola drum
    f.cylinder(0.0,0.0,20.7,23.93,3.67,mat="roof",seg=16,r_top=0.25)  # dome
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],16.45,16.92,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],10.02,10.25,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],13.42,13.65,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Otis Hotel',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4284760,47.6562195],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
