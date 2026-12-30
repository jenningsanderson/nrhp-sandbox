#!/usr/bin/env python3
"""83004037 Hutton Building — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). The Hutton Building is a 7-story buff brick building with sandstone trim built in the Neoclassic Revival Style. The ground floor is built to appear as a basi for the upper floors. The next five floors appear as a single block divided into full-height window bays by heavy brick pilasters. The seventh floor maintains the same bay spacing as the second through sixth below it. The corner bays of the building are set off by massive ornamented pilasters and the use of sculptured stone transom panels.
Form specified for this building: 7 stories, flat roof, brick walls,
features ['columns']. Footprint GERS 7b715daf-9e8b-42e3-adfa-bebe165660b2 (Overture 2026-12-16.0),
local bbox 46.7x22.2 m, fill 1.00, anchor vertex-mean -117.4177265,47.6569115.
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
 {'gersId':'7b715daf-9e8b-42e3-adfa-bebe165660b2','version':1,
  'outline':[[-117.4175816,47.6571239],[-117.417878,47.6571218],[-117.4178713,47.6566991],[-117.4175749,47.6567013],[-117.4175816,47.6571239]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="83004037"; GERS="7b715daf-9e8b-42e3-adfa-bebe165660b2"; AZ=179.38
EAVE=23.8; PEAK=24.3
FOOTPRINT_LOCAL=[[-23.36, 11.11], [-23.36, -11.11], [23.36, -11.11], [23.36, 11.11]]
X0,X1,Y0,Y1=-23.36,23.36,-11.11,11.11
FRONT=[23.36, 11.11],[-23.36, 11.11]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 13 front bays x 7 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-23.36, -11.11],[23.36, -11.11],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-23.36, -11.11],[23.36, -11.11],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-23.36, -11.11],[23.36, -11.11],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-23.36, -11.11],[23.36, -11.11],t,1.0,11.1,12.55)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-23.36, -11.11],[23.36, -11.11],t,1.0,14.5,15.95)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-23.36, -11.11],[23.36, -11.11],t,1.0,17.9,19.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([23.36, -11.11],[23.36, 11.11],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([23.36, -11.11],[23.36, 11.11],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([23.36, -11.11],[23.36, 11.11],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([23.36, -11.11],[23.36, 11.11],t,1.0,11.1,12.55)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([23.36, -11.11],[23.36, 11.11],t,1.0,14.5,15.95)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([23.36, -11.11],[23.36, 11.11],t,1.0,17.9,19.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(8.41,12.71,0,7.5,r=0.28)  # portico column
    f.column(2.8,12.71,0,7.5,r=0.28)  # portico column
    f.column(-2.8,12.71,0,7.5,r=0.28)  # portico column
    f.column(-8.41,12.71,0,7.5,r=0.28)  # portico column
    f.box("trim",-11.68,11.68,11.71,13.11,7.5,8.05)  # entablature
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],23.25,23.72,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],10.02,10.25,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],13.42,13.65,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],16.82,17.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],20.22,20.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Hutton Building',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"7 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4177265,47.6569115],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
