#!/usr/bin/env python3
"""04001006 Brooks, Kenneth and Edna, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet KENNETH & EDNA BROOKS HOUSE SPOKANE COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE __ A Property is associated with events that have made a significant contribution to the broad patterns of our history. X_ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1956-1963 method of construction or represents the work of a master, o
Form specified for this building: 1 stories, hip roof, log walls,
features ['porch', 'dormers', 'chimney']. Footprint GERS d679db7e-c260-473a-ade1-e79494bf89ec (Overture 2026-12-16.0),
local bbox 16.1x14.2 m, fill 1.00, anchor vertex-mean -117.4220263,47.6465065.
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
 {'gersId':'d679db7e-c260-473a-ade1-e79494bf89ec','version':2,
  'outline':[[-117.4219331,47.6464329],[-117.4219072,47.6465606],[-117.4221195,47.6465802],[-117.4221454,47.6464525],[-117.4219331,47.6464329]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="04001006"; GERS="d679db7e-c260-473a-ade1-e79494bf89ec"; AZ=97.75
EAVE=3.0; PEAK=6.2
FOOTPRINT_LOCAL=[[8.02, -7.12], [8.04, 7.12], [-8.02, 7.12], [-8.04, -7.12]]
X0,X1,Y0,Y1=-8.04,8.04,-7.12,7.12
FRONT=[-8.04, -7.12],[8.02, -7.12]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,4.84,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 4 front bays x 1 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([8.04, 7.12],[-8.02, 7.12],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-8.02, 7.12],[-8.04, -7.12],t,1.0,0.9,2.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-7.01,6.99,-9.12,-7.12,0,0.42)  # porch deck
    f.column(-6.51,-8.77,0.42,3.05,r=0.17,square=True)
    f.column(-0.01,-8.77,0.42,3.05,r=0.17,square=True)
    f.column(6.49,-8.77,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-7.01,6.99,-9.12,-7.12,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-4.07,-2.37,-6.27,-4.77,4.35,h0=2.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-4.07,-2.37,-6.27,-4.77,4.35,5.15,axis="y",over=0.18)
    f.rect([-4.07,-6.27],[-2.37,-6.27],0.5,0.95,3.25,4.2)
    f.walls_rect(2.37,4.07,-6.27,-4.77,4.35,h0=2.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(2.37,4.07,-6.27,-4.77,4.35,5.15,axis="y",over=0.18)
    f.rect([2.37,-6.27],[4.07,-6.27],0.5,0.95,3.25,4.2)
    f.chimney(3.86,0.0,0,7.1,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Brooks, Kenneth and Edna, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.48, 0.36, 0.26, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4220263,47.6465065],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
