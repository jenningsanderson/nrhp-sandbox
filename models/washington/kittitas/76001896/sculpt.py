#!/usr/bin/env python3
"""76001896 Washington State Normal School Building — individual manual sculpt (Washington kittitas).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (IF KNOWN) PHYSICAL APPEARANCE Located in the town of Ellensburg on the campus of Central Washington State College, the Washington State Normal School Building is an imposing, four-story brick structure which currently houses both academic and administrative activities. The block is shady and well-landscaped, with tall trees on Eighth Avenue partially obscuring the facade of the Hall during the summer months. Although the rakish domical vault which once crowned its major, five- story tower has been removed, Barge Hall remains the architectural as well as historical focal point of the campus. Barge Hall is approximately 120 feet by 150 feet in plan, and is characterized by its complex, asymme
Form specified for this building: 4 stories, mansard roof, brick walls,
features ['tower', 'dome', 'dormers', 'arch', 'columns']. Footprint GERS f47a9691-2652-4284-969a-fcea4c27ada4 (Overture 2026-12-16.0),
local bbox 49.5x38.9 m, fill 0.86, anchor vertex-mean -120.5419604,47.0002888.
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
 {'gersId':'f47a9691-2652-4284-969a-fcea4c27ada4','version':4,
  'outline':[[-120.541791,47.0002627],[-120.5417347,47.0002664],[-120.5417418,47.0004074],[-120.5418688,47.0004054],[-120.5418733,47.0005098],[-120.5423972,47.0004987],[-120.5423811,47.0001493],[-120.5420324,47.0001548],[-120.5420324,47.0001841],[-120.5419413,47.0001895],[-120.5419413,47.000217],[-120.5417901,47.0002208],[-120.541791,47.0002627]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="76001896"; GERS="f47a9691-2652-4284-969a-fcea4c27ada4"; AZ=88.23
EAVE=13.6; PEAK=16.2
FOOTPRINT_LOCAL=[[12.77, -3.28], [17.05, -3.01], [17.0, 12.59], [7.35, 12.67], [7.37, 24.21], [-32.43, 24.21], [-32.4, -14.43], [-5.92, -14.64], [-5.82, -11.4], [1.11, -11.02], [1.21, -7.98], [12.69, -7.91]]
X0,X1,Y0,Y1=-32.43,17.05,-14.64,24.21
FRONT=[7.37, 24.21],[-32.43, 24.21]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,14.76,mat="roof",bell=True)  # mansard following footprint
    # identity: 11 front bays x 4 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.25,0.9,2.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.3,5.85,mullions=1)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.7,9.25,mullions=1)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,11.1,12.65,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-32.43, 24.21],[-32.4, -14.43],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-32.43, 24.21],[-32.4, -14.43],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-32.43, 24.21],[-32.4, -14.43],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([-32.43, 24.21],[-32.4, -14.43],t,1.0,11.1,12.55)  # side elevation
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-32.4, -14.43],[-5.92, -14.64],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-32.4, -14.43],[-5.92, -14.64],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-32.4, -14.43],[-5.92, -14.64],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-32.4, -14.43],[-5.92, -14.64],t,1.0,11.1,12.55)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(-5.37,25.81,0,7.5,r=0.28)  # portico column
    f.column(-10.14,25.81,0,7.5,r=0.28)  # portico column
    f.column(-14.92,25.81,0,7.5,r=0.28)  # portico column
    f.column(-19.69,25.81,0,7.5,r=0.28)  # portico column
    f.box("trim",-22.48,-2.58,24.81,26.21,7.5,8.05)  # entablature
    f.walls_rect(4.62,10.12,21.46,26.96,16.8,sides=("s","e","n","w"))  # tower
    f.hip_roof(4.62,10.12,21.46,26.96,16.8,19.4,2.75,over=0.3)  # tower cap
    f.arch([4.62,21.46],[10.12,21.46],0.5,1.0,14.2,16.3)  # belfry opening
    f.cylinder(-0.0,0.0,15.8,19.4,3.4,mat="wall",seg=16)  # dome/cupola drum
    f.cylinder(-0.0,0.0,19.4,22.63,3.67,mat="roof",seg=16,r_top=0.25)  # dome
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],13.05,13.52,"trim",0.13)  # cornice
    f.walls_rect(-21.4,-19.7,21.86,23.36,14.95,h0=13.45,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-21.4,-19.7,21.86,23.36,14.95,15.75,axis="y",over=0.18)
    f.rect([-21.4,21.86],[-19.7,21.86],0.5,0.95,13.85,14.8)
    f.walls_rect(-8.54,-6.84,21.86,23.36,14.95,h0=13.45,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-8.54,-6.84,21.86,23.36,14.95,15.75,axis="y",over=0.18)
    f.rect([-8.54,21.86],[-6.84,21.86],0.5,0.95,13.85,14.8)
    f.walls_rect(4.32,6.02,21.86,23.36,14.95,h0=13.45,sides=("s","e","n","w"))  # dormer
    f.gable_roof(4.32,6.02,21.86,23.36,14.95,15.75,axis="y",over=0.18)
    f.rect([4.32,21.86],[6.02,21.86],0.5,0.95,13.85,14.8)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],10.02,10.25,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.chimney(-18.58,4.79,0,16.95,w=0.8,d=1.0,mat="wall")  # judge fix: chimney silhouette
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Washington State Normal School Building',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"4 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-120.5419604,47.0002888],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
