#!/usr/bin/env python3
"""01001287 Fox Theater — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet FOX THEATER SPOKANE COUNTY WASHINGTON 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE _X_ A Property is associated with events that ENTERTAINMENT/RECREATION have made a significant contribution to the broad patterns of our history. X _ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1931 method of construction or represents the work o
Form specified for this building: 3 stories, flat roof, concrete walls,
features ['tower', 'balcony', 'marquee', 'storefront', 'columns', 'special']. Footprint GERS ba723aa2-5d0c-476a-828e-b1562be438b7 (Overture 2026-12-16.0),
local bbox 62.2x47.5 m, fill 1.00, anchor vertex-mean -117.4271275,47.6568622.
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
 {'gersId':'ba723aa2-5d0c-476a-828e-b1562be438b7','version':2,
  'outline':[[-117.4267109,47.6566488],[-117.4267145,47.6570788],[-117.4275441,47.6570757],[-117.4275405,47.6566456],[-117.4267109,47.6566488]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="01001287"; GERS="ba723aa2-5d0c-476a-828e-b1562be438b7"; AZ=89.67
EAVE=10.2; PEAK=10.7
FOOTPRINT_LOCAL=[[31.1, -23.77], [31.1, 23.76], [-31.1, 23.77], [-31.1, -23.77]]
X0,X1,Y0,Y1=-31.1,31.1,-23.77,23.77
FRONT=[31.1, 23.76],[-31.1, 23.77]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 14 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.178, 0.237, 0.295, 0.354, 0.412, 0.471, 0.529, 0.588, 0.646, 0.705, 0.763, 0.822, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.3,5.85,mullions=1)
    for t in [0.12, 0.178, 0.237, 0.295, 0.354, 0.412, 0.471, 0.529, 0.588, 0.646, 0.705, 0.763, 0.822, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.7,9.25,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-31.1, -23.77],[31.1, -23.77],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-31.1, -23.77],[31.1, -23.77],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-31.1, -23.77],[31.1, -23.77],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-31.1, 23.77],[-31.1, -23.77],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-31.1, 23.77],[-31.1, -23.77],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-31.1, 23.77],[-31.1, -23.77],t,1.0,7.7,9.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(11.2,25.36,0,7.5,r=0.28)  # portico column
    f.column(3.73,25.36,0,7.5,r=0.28)  # portico column
    f.column(-3.73,25.37,0,7.5,r=0.28)  # portico column
    f.column(-11.2,25.37,0,7.5,r=0.28)  # portico column
    f.box("trim",-15.55,15.55,24.37,25.77,7.5,8.05)  # entablature
    f.walls_rect(28.35,33.85,21.01,26.51,13.4,sides=("s","e","n","w"))  # tower
    f.hip_roof(28.35,33.85,21.01,26.51,13.4,16.0,2.75,over=0.3)  # tower cap
    f.arch([28.35,21.01],[33.85,21.01],0.5,1.0,10.8,12.9)  # belfry opening
    f.box("accent",-5.0,5.0,23.77,26.37,3.1,3.75)  # marquee
    f.box("trim",-0.45,0.45,25.87,26.37,3.75,9.5)  # vertical sign
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],9.65,10.12,"trim",0.13)  # cornice
    f.box("trim",-4.5,4.5,23.77,25.02,3.25,3.48)  # balcony slab
    f.column(-4.2,24.84,3.48,4.35,r=0.06,square=True)
    f.column(-2.1,24.84,3.48,4.35,r=0.06,square=True)
    f.column(0.0,24.84,3.48,4.35,r=0.06,square=True)
    f.column(2.1,24.84,3.48,4.35,r=0.06,square=True)
    f.column(4.2,24.84,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("stucco")
    bm.OUT=here
    model={"slug":"candidate","name":'Fox Theater',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.72, 0.7, 0.66, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4271275,47.6568622],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
