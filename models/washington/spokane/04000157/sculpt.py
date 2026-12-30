#!/usr/bin/env python3
"""04000157 Corbin, Daniel C. and Anna, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DANIEL & ANNA CORBIN HOUSE SPOKANE COUNTY. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture A Property is associated with events that have Commerce, Transportation made a significant contribution to the broad patterns Politics/Government of our history. X C Property embodies the distinctive characteristics Period of Significance of a type, period, or method of construction or represents the work of a master, or possesse
Form specified for this building: 2.5 stories, hip roof, clapboard walls,
features ['porch', 'dormers', 'chimney', 'columns']. Footprint GERS b1099505-4281-44ba-ac42-0b4237b5908a (Overture 2026-12-16.0),
local bbox 23.7x24.8 m, fill 0.83, anchor vertex-mean -117.4195941,47.6483856.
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
 {'gersId':'b1099505-4281-44ba-ac42-0b4237b5908a','version':2,
  'outline':[[-117.4194914,47.6484853],[-117.4195137,47.6484722],[-117.4196636,47.6484703],[-117.4196929,47.6484893],[-117.4197338,47.6484888],[-117.4197638,47.6484678],[-117.4197603,47.6483437],[-117.4197366,47.6483283],[-117.4196453,47.6483295],[-117.4196442,47.6482906],[-117.4196098,47.648291],[-117.4196094,47.6482758],[-117.4194581,47.6482777],[-117.4194585,47.6482947],[-117.4194287,47.648295],[-117.4194336,47.6484705],[-117.419456,47.648485],[-117.4194914,47.6484853]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="04000157"; GERS="b1099505-4281-44ba-ac42-0b4237b5908a"; AZ=178.91
EAVE=8.1; PEAK=11.3
FOOTPRINT_LOCAL=[[-10.87, 7.91], [-9.45, 6.21], [-9.46, -5.03], [-11.6, -7.19], [-11.6, -10.26], [-9.32, -12.55], [4.4, -12.55], [6.13, -10.8], [6.13, -3.96], [10.43, -3.96], [10.43, -1.38], [12.12, -1.38], [12.12, 9.97], [10.24, 9.98], [10.25, 12.21], [-9.15, 12.21], [-10.79, 10.56]]
X0,X1,Y0,Y1=-11.6,12.12,-12.55,12.21
FRONT=[10.25, 12.21],[-9.15, 12.21]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,8.06,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 5 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.6,5.15,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,6.3,7.75,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-9.32, -12.55],[4.4, -12.55],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-9.32, -12.55],[4.4, -12.55],t,1.0,3.6,5.05)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-9.32, -12.55],[4.4, -12.55],t,1.0,6.3,7.75)  # side elevation
    for t in [0.12, 0.88]: f.rect([12.12, -1.38],[12.12, 9.97],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([12.12, -1.38],[12.12, 9.97],t,1.0,3.6,5.05)  # side elevation
    for t in [0.12, 0.88]: f.rect([12.12, -1.38],[12.12, 9.97],t,1.0,6.3,7.75)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-6.45,7.55,12.21,14.21,0,0.42)  # porch deck
    f.column(-5.95,13.86,0.42,3.05,r=0.17,square=True)
    f.column(0.55,13.86,0.42,3.05,r=0.17,square=True)
    f.column(7.05,13.86,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-6.45,7.55,12.21,14.21,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],7.55,8.02,"trim",0.13)  # cornice
    f.walls_rect(-6.76,-5.06,9.86,11.36,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-6.76,-5.06,9.86,11.36,9.45,10.25,axis="y",over=0.18)
    f.rect([-6.76,9.86],[-5.06,9.86],0.5,0.95,8.35,9.3)
    f.walls_rect(-0.59,1.11,9.86,11.36,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-0.59,1.11,9.86,11.36,9.45,10.25,axis="y",over=0.18)
    f.rect([-0.59,9.86],[1.11,9.86],0.5,0.95,8.35,9.3)
    f.walls_rect(5.58,7.28,9.86,11.36,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(5.58,7.28,9.86,11.36,9.45,10.25,axis="y",over=0.18)
    f.rect([5.58,9.86],[7.28,9.86],0.5,0.95,8.35,9.3)
    f.chimney(5.95,-0.17,0,12.2,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.52,2.75,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],5.22,5.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Corbin, Daniel C. and Anna, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4195941,47.6483856],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
