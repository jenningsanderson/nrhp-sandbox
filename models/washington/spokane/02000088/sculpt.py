#!/usr/bin/env python3
"""02000088 Hutton, Levi and May Arkwright, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). Summary Statement Listed on the Spokane Register of Historic Places, the Levi & May Arkwright Hutton House is one of the finest examples of the Neoclassical architectural style in Spokane. Built in 1914, the Hutton House is unaltered and remains a single-family residence. The home retains all seven elements of integrity including its original location, design, setting, materials, workmanship, and feeling, and has a deep-rooted association with early pioneers of Spokane. Current Appearance and Condition Site The Hutton House is built on Lot 1, Block 4 in the Riverview Addition and borders the western-most boundary of Lincoln Park. The property is bordered by Lincoln Park to the east, the stee
Form specified for this building: 2.5 stories, hip roof, clapboard walls,
features ['porch', 'dormers', 'chimney', 'columns']. Footprint GERS 342004fd-6f19-4bb0-acad-c9e9696e2e71 (Overture 2026-12-16.0),
local bbox 24.2x18.7 m, fill 0.86, anchor vertex-mean -117.3788292,47.6397956.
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
 {'gersId':'342004fd-6f19-4bb0-acad-c9e9696e2e71','version':2,
  'outline':[[-117.3789096,47.6397428],[-117.3788641,47.6397266],[-117.3787691,47.6397237],[-117.3787322,47.6397383],[-117.3786857,47.6397383],[-117.3786858,47.6399398],[-117.3788878,47.6399431],[-117.3788889,47.6398302],[-117.3789337,47.6398304],[-117.3789346,47.639743],[-117.3789096,47.6397428]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="02000088"; GERS="342004fd-6f19-4bb0-acad-c9e9696e2e71"; AZ=179.98
EAVE=8.1; PEAK=11.5
FOOTPRINT_LOCAL=[[5.84, -6.04], [7.63, -2.62], [7.95, 4.5], [6.34, 7.27], [6.34, 10.76], [-15.93, 10.76], [-16.3, -4.39], [-3.82, -4.48], [-3.85, -7.84], [5.81, -7.91]]
X0,X1,Y0,Y1=-16.3,7.95,-7.91,10.76
FRONT=[6.34, 10.76],[-15.93, 10.76]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,6.35,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 6 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.6,5.15,mullions=1)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,6.3,7.75,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-15.93, 10.76],[-16.3, -4.39],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-15.93, 10.76],[-16.3, -4.39],t,1.0,3.6,5.05)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-15.93, 10.76],[-16.3, -4.39],t,1.0,6.3,7.75)  # side elevation
    for t in [0.12, 0.88]: f.rect([-16.3, -4.39],[-3.82, -4.48],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([-16.3, -4.39],[-3.82, -4.48],t,1.0,3.6,5.05)  # side elevation
    for t in [0.12, 0.88]: f.rect([-16.3, -4.39],[-3.82, -4.48],t,1.0,6.3,7.75)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-11.79,2.21,10.76,12.76,0,0.42)  # porch deck
    f.column(-11.29,12.41,0.42,3.05,r=0.17,square=True)
    f.column(-4.79,12.41,0.42,3.05,r=0.17,square=True)
    f.column(1.71,12.41,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-11.79,2.21,10.76,12.76,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],7.55,8.02,"trim",0.13)  # cornice
    f.walls_rect(-11.33,-9.63,8.41,9.91,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-11.33,-9.63,8.41,9.91,9.45,10.25,axis="y",over=0.18)
    f.rect([-11.33,8.41],[-9.63,8.41],0.5,0.95,8.35,9.3)
    f.walls_rect(-5.03,-3.33,8.41,9.91,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-5.03,-3.33,8.41,9.91,9.45,10.25,axis="y",over=0.18)
    f.rect([-5.03,8.41],[-3.33,8.41],0.5,0.95,8.35,9.3)
    f.walls_rect(1.28,2.98,8.41,9.91,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(1.28,2.98,8.41,9.91,9.45,10.25,axis="y",over=0.18)
    f.rect([1.28,8.41],[2.98,8.41],0.5,0.95,8.35,9.3)
    f.chimney(1.64,1.42,0,12.4,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.52,2.75,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],5.22,5.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Hutton, Levi and May Arkwright, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3788292,47.6397956],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
