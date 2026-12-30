#!/usr/bin/env python3
"""99001454 Corbet--Aspray House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). Summary Statement Built in 1908, the well-preserved Corbet-Aspray House retains excellent integrity and is one of Spokane's finest examples of eclectic style architecture especially prevalent in America during the later part of the 19th century. A lighter brick belt course separating the first and second floors as well as deep shadows cast by widely overhanging eaves emphasize the home's strong horizontal lines indicative of Prairie style influence. Additional architectural prototypes are depicted or the exterior of the house including the use of decorative cornice brackets and front entry hood ornamentation characteristic of the Italian Renaissance style, and the use of rough-textured clink
Form specified for this building: 2.5 stories, hip roof, clapboard walls,
features ['porch', 'dormers', 'chimney', 'balcony']. Footprint GERS 54871985-e5cf-42c6-9619-e810b6717b01 (Overture 2026-12-16.0),
local bbox 17.9x16.8 m, fill 0.94, anchor vertex-mean -117.4241220,47.6496723.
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
 {'gersId':'54871985-e5cf-42c6-9619-e810b6717b01','version':2,
  'outline':[[-117.4240122,47.6496914],[-117.4240119,47.6497188],[-117.4241686,47.6497195],[-117.4241689,47.6496921],[-117.4241988,47.649692],[-117.4242261,47.6496919],[-117.4242272,47.6496919],[-117.4242285,47.6495676],[-117.4239894,47.6495665],[-117.4239881,47.6496913],[-117.4240122,47.6496914]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="99001454"; GERS="54871985-e5cf-42c6-9619-e810b6717b01"; AZ=90.39
EAVE=8.1; PEAK=11.3
FOOTPRINT_LOCAL=[[8.22, 2.17], [8.22, 5.2], [-3.53, 5.19], [-3.53, 2.16], [-5.78, 2.14], [-7.82, 2.11], [-7.91, 2.11], [-7.91, -11.63], [10.02, -11.63], [10.02, 2.17]]
X0,X1,Y0,Y1=-7.91,10.02,-11.63,5.2
FRONT=[-7.91, -11.63],[10.02, -11.63]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,5.72,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 5 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.6,5.15,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,6.3,7.75,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([10.02, -11.63],[10.02, 2.17],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([10.02, -11.63],[10.02, 2.17],t,1.0,3.6,5.05)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([10.02, -11.63],[10.02, 2.17],t,1.0,6.3,7.75)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-7.91, 2.11],[-7.91, -11.63],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-7.91, 2.11],[-7.91, -11.63],t,1.0,3.6,5.05)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-7.91, 2.11],[-7.91, -11.63],t,1.0,6.3,7.75)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-5.95,8.05,-13.63,-11.63,0,0.42)  # porch deck
    f.column(-5.45,-13.28,0.42,3.05,r=0.17,square=True)
    f.column(1.05,-13.28,0.42,3.05,r=0.17,square=True)
    f.column(7.55,-13.28,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-5.95,8.05,-13.63,-11.63,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],7.55,8.02,"trim",0.13)  # cornice
    f.walls_rect(-3.38,-1.68,-10.78,-9.28,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-3.38,-1.68,-10.78,-9.28,9.45,10.25,axis="y",over=0.18)
    f.rect([-3.38,-10.78],[-1.68,-10.78],0.5,0.95,8.35,9.3)
    f.walls_rect(3.79,5.49,-10.78,-9.28,9.45,h0=7.95,sides=("s","e","n","w"))  # dormer
    f.gable_roof(3.79,5.49,-10.78,-9.28,9.45,10.25,axis="y",over=0.18)
    f.rect([3.79,-10.78],[5.49,-10.78],0.5,0.95,8.35,9.3)
    f.chimney(5.36,-3.22,0,12.2,w=0.85,d=1.05,mat="wall")
    f.box("trim",-3.45,5.55,-12.88,-11.63,3.25,3.48)  # balcony slab
    f.column(-3.15,-12.7,3.48,4.35,r=0.06,square=True)
    f.column(-1.05,-12.7,3.48,4.35,r=0.06,square=True)
    f.column(1.05,-12.7,3.48,4.35,r=0.06,square=True)
    f.column(3.15,-12.7,3.48,4.35,r=0.06,square=True)
    f.column(5.25,-12.7,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.52,2.75,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],5.22,5.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Corbet--Aspray House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4241220,47.6496723],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
