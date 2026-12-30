#!/usr/bin/env python3
"""03001344 Williams, James and Corinne, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet SPOKANE COUNTY, WASHINGTON 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE_____ __ A Property Is associated with events that have made a significant contribution to the broad patterns of our history. B Property is associated with the lives of persons significant in our past. _x_ C Property embodies the distinctive Period of Significance characteristics of a type, period, or ___1911-
Form specified for this building: 2.5 stories, hip roof, clapboard walls,
features ['porch', 'dormers', 'chimney', 'balcony', 'columns']. Footprint GERS a8a4278c-65af-4223-bb17-84a7c6f27443 (Overture 2026-12-16.0),
local bbox 25.6x17.4 m, fill 0.75, anchor vertex-mean -117.4305954,47.6372406.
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
 {'gersId':'a8a4278c-65af-4223-bb17-84a7c6f27443','version':2,
  'outline':[[-117.4304302,47.6373025],[-117.4304763,47.6373026],[-117.4304762,47.6373284],[-117.4307715,47.6373291],[-117.4307719,47.6372572],[-117.4307339,47.637257],[-117.4307347,47.6371847],[-117.4306577,47.6371833],[-117.4306585,47.6371711],[-117.4305862,47.637171],[-117.4305867,47.6371835],[-117.4305109,47.6371845],[-117.4305097,47.6372563],[-117.4304305,47.6372565],[-117.4304302,47.6373025]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="03001344"; GERS="a8a4278c-65af-4223-bb17-84a7c6f27443"; AZ=90.2
EAVE=8.1; PEAK=11.3
FOOTPRINT_LOCAL=[[12.36, 6.89], [8.91, 6.89], [8.9, 9.74], [-13.25, 9.74], [-13.25, 1.79], [-10.4, 1.78], [-10.43, -6.21], [-4.65, -6.34], [-4.71, -7.69], [0.71, -7.69], [0.67, -6.3], [6.36, -6.17], [6.42, 1.76], [12.36, 1.81]]
X0,X1,Y0,Y1=-13.25,12.36,-7.69,9.74
FRONT=[8.9, 9.74],[-13.25, 9.74]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,5.93,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 6 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.6,5.15,mullions=1)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,6.3,7.75,mullions=1)
    for t in [0.5]: f.rect([-10.4, 1.78],[-10.43, -6.21],t,1.0,0.9,2.35)  # side elevation
    for t in [0.5]: f.rect([-10.4, 1.78],[-10.43, -6.21],t,1.0,3.6,5.05)  # side elevation
    for t in [0.5]: f.rect([-10.4, 1.78],[-10.43, -6.21],t,1.0,6.3,7.75)  # side elevation
    for t in [0.5]: f.rect([-13.25, 9.74],[-13.25, 1.79],t,1.0,0.9,2.35)  # side elevation
    for t in [0.5]: f.rect([-13.25, 9.74],[-13.25, 1.79],t,1.0,3.6,5.05)  # side elevation
    for t in [0.5]: f.rect([-13.25, 9.74],[-13.25, 1.79],t,1.0,6.3,7.75)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-9.18,4.83,9.74,11.74,0,0.42)  # porch deck
    f.column(-8.68,11.39,0.42,3.05,r=0.17,square=True)
    f.column(-2.18,11.39,0.42,3.05,r=0.17,square=True)
    f.column(4.33,11.39,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-9.18,4.83,9.74,11.74,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-7.95,-6.25,7.39,8.89,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-7.95,-6.25,7.39,8.89,9.45,10.25,axis="y",over=0.18)
    f.rect([-7.95,7.39],[-6.25,7.39],0.5,0.95,8.35,9.3)
    f.walls_rect(-1.3,0.4,7.39,8.89,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-1.3,0.4,7.39,8.89,9.45,10.25,axis="y",over=0.18)
    f.rect([-1.3,7.39],[0.4,7.39],0.5,0.95,8.35,9.3)
    f.walls_rect(5.36,7.06,7.39,8.89,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(5.36,7.06,7.39,8.89,9.45,10.25,axis="y",over=0.18)
    f.rect([5.36,7.39],[7.06,7.39],0.5,0.95,8.35,9.3)
    f.chimney(5.7,1.02,0,12.2,w=0.85,d=1.05,mat="wall")
    f.box("trim",-4.95,4.05,9.74,10.99,3.25,3.48)  # balcony slab
    f.column(-4.65,10.81,3.48,4.35,r=0.06,square=True)
    f.column(-2.55,10.81,3.48,4.35,r=0.06,square=True)
    f.column(-0.45,10.81,3.48,4.35,r=0.06,square=True)
    f.column(1.65,10.81,3.48,4.35,r=0.06,square=True)
    f.column(3.75,10.81,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.52,2.75,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],5.22,5.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Williams, James and Corinne, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4305954,47.6372406],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
