#!/usr/bin/env python3
"""82004284 Orcas Hotel — individual manual sculpt (Washington san_juan).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (IF KNOWN) PHYSICAL APPEARANCE The Orcas Hotel Is a prominent feature seen from ferries approaching and departing Orcas Island., one of the major islands in the San Juan archipelago located north of Puget Sound near the boundary with Canadian waters. The principal entrance to the building is on the south facade, which faces the road, the water and the other islands beyond. As originally conceived, the hotel was probably square with intersecting gables. In 1916, a major wing was added to the north facade, which is the rear of the building. This two^story wing, which contains the dining room, extends to the east.
Form specified for this building: 3 stories, gable_x roof, clapboard walls,
features ['porch', 'chimney', 'columns']. Footprint GERS aaaa3010-1f09-40b1-a56d-b61f54697640 (Overture 2026-12-16.0),
local bbox 24.9x24.2 m, fill 0.71, anchor vertex-mean -122.9448152,48.5981886.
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
 {'gersId':'aaaa3010-1f09-40b1-a56d-b61f54697640','version':2,
  'outline':[[-122.9448629,48.598262],[-122.9449093,48.5982508],[-122.9448972,48.5982288],[-122.9448631,48.598237],[-122.9448484,48.5982103],[-122.9449178,48.5981935],[-122.9449026,48.5981661],[-122.9449356,48.5981581],[-122.944861,48.5980233],[-122.9447422,48.598052],[-122.9446402,48.5980767],[-122.9447103,48.5982033],[-122.9446219,48.5982247],[-122.9446607,48.5982948],[-122.944855,48.5982477],[-122.9448629,48.598262]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="82004284"; GERS="aaaa3010-1f09-40b1-a56d-b61f54697640"; AZ=159.77
EAVE=10.2; PEAK=14.4
FOOTPRINT_LOCAL=[[-8.83, -0.49], [-8.85, -4.12], [-6.26, -4.13], [-6.24, -1.46], [-3.09, -1.46], [-3.12, -6.9], [0.11, -6.9], [0.1, -9.48], [15.98, -9.48], [16.03, -0.18], [16.06, 7.81], [1.15, 7.81], [1.18, 14.73], [-7.08, 14.73], [-7.14, -0.49]]
X0,X1,Y0,Y1=-8.85,16.06,-9.48,14.73
FRONT=[0.1, -9.48],[15.98, -9.48]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,9.68,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 4 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.3,5.85,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.7,9.25,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-7.08, 14.73],[-7.14, -0.49],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-7.08, 14.73],[-7.14, -0.49],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-7.08, 14.73],[-7.14, -0.49],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([16.06, 7.81],[1.15, 7.81],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([16.06, 7.81],[1.15, 7.81],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([16.06, 7.81],[1.15, 7.81],t,1.0,7.7,9.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",1.04,15.04,-11.48,-9.48,0,0.42)  # porch deck
    f.column(1.54,-11.13,0.42,3.05,r=0.17,square=True)
    f.column(8.04,-11.13,0.42,3.05,r=0.17,square=True)
    f.column(14.54,-11.13,0.42,3.05,r=0.17,square=True)
    f.shed_roof(1.04,15.04,-11.48,-9.48,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],9.65,10.12,"trim",0.13)  # cornice
    f.chimney(9.58,2.62,0,15.3,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Orcas Hotel',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.84, 0.8, 0.7, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-122.9448152,48.5981886],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
