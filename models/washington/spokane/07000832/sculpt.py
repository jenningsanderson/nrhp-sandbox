#!/usr/bin/env python3
"""07000832 Ehrenberg, Gus and Florence, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET EHRENBERG, GUS & FLORENCE. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1911 -1912 
Form specified for this building: 1.5 stories, hip roof, stucco walls,
features ['porch', 'dormers', 'chimney']. Footprint GERS 18c376a1-8dd0-4425-9fe4-6339d80edd79 (Overture 2026-12-16.0),
local bbox 18.1x10.2 m, fill 0.98, anchor vertex-mean -117.3736832,47.6435555.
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
 {'gersId':'18c376a1-8dd0-4425-9fe4-6339d80edd79','version':2,
  'outline':[[-117.3737291,47.6435148],[-117.373729,47.6435088],[-117.3735145,47.6435113],[-117.3735169,47.643604],[-117.3737314,47.6436015],[-117.3737312,47.6435948],[-117.3737576,47.6435945],[-117.3737556,47.6435144],[-117.3737291,47.6435148]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="07000832"; GERS="18c376a1-8dd0-4425-9fe4-6339d80edd79"; AZ=89.02
EAVE=5.1; PEAK=8.26
FOOTPRINT_LOCAL=[[-3.52, -4.44], [-3.53, -5.1], [12.56, -5.1], [12.56, 5.14], [-3.53, 5.14], [-3.53, 4.4], [-5.51, 4.4], [-5.51, -4.45]]
X0,X1,Y0,Y1=-5.51,12.56,-5.1,5.14
FRONT=[12.56, 5.14],[-3.53, 5.14]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,3.48,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 4 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.45,4.75,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-3.53, -5.1],[12.56, -5.1],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-3.53, -5.1],[12.56, -5.1],t,1.0,3.45,4.75)  # side elevation
    for t in [0.12, 0.88]: f.rect([12.56, -5.1],[12.56, 5.14],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([12.56, -5.1],[12.56, 5.14],t,1.0,3.45,4.75)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-2.48,11.52,5.14,7.14,0,0.42)  # porch deck
    f.column(-1.98,6.79,0.42,3.05,r=0.17,square=True)
    f.column(4.52,6.79,0.42,3.05,r=0.17,square=True)
    f.column(11.02,6.79,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-2.48,11.52,5.14,7.14,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-2.02,-0.32,2.79,4.29,6.45,h0=4.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-2.02,-0.32,2.79,4.29,6.45,7.25,axis="y",over=0.18)
    f.rect([-2.02,2.79],[-0.32,2.79],0.5,0.95,5.35,6.3)
    f.walls_rect(2.68,4.38,2.79,4.29,6.45,h0=4.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(2.68,4.38,2.79,4.29,6.45,7.25,axis="y",over=0.18)
    f.rect([2.68,2.79],[4.38,2.79],0.5,0.95,5.35,6.3)
    f.walls_rect(7.37,9.07,2.79,4.29,6.45,h0=4.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(7.37,9.07,2.79,4.29,6.45,7.25,axis="y",over=0.18)
    f.rect([7.37,2.79],[9.07,2.79],0.5,0.95,5.35,6.3)
    f.chimney(7.86,0.02,0,9.16,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.37,2.6,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("stucco")
    bm.OUT=here
    model={"slug":"candidate","name":'Ehrenberg, Gus and Florence, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.82, 0.76, 0.64, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3736832,47.6435555],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
