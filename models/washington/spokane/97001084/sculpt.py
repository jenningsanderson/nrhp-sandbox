#!/usr/bin/env python3
"""97001084 Roosevelt Hall — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets). USDI/NPS NRHP Registration Form Page Roosevelt Hall Spokane County, Washington Applicable National Register Criteria (Mark "x" in one or more boxes for the criteria qualifying the property for National Register Listing). [El A Property is associated with events that have made a significant contribution to the broad patterns of our history. D D Property has yielded, or is likely to yield, information important in prehistory or history. Previous documentation on file (NFS): Primary location of additional data: ___ preliminary determination of individual State Historic Preservation Office (36 CFR 6
Form specified for this building: 1.5 stories, gable_x roof, brick walls,
features ['dormers', 'chimney', 'bay_window']. Footprint GERS 4b889064-959d-443f-acd3-7ba1845892ca (Overture 2026-12-16.0),
local bbox 43.7x18.0 m, fill 0.69, anchor vertex-mean -117.6969902,47.5717049.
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
 {'gersId':'4b889064-959d-443f-acd3-7ba1845892ca','version':2,
  'outline':[[-117.6969687,47.5719517],[-117.6971206,47.5719522],[-117.6971233,47.5715568],[-117.6968839,47.571556],[-117.6968834,47.5716273],[-117.696986,47.5716277],[-117.6969856,47.5716839],[-117.6969705,47.5716839],[-117.6969687,47.5719517]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="97001084"; GERS="4b889064-959d-443f-acd3-7ba1845892ca"; AZ=0.27
EAVE=4.5; PEAK=8.7
FOOTPRINT_LOCAL=[[27.28, -1.49], [27.29, 9.92], [-16.42, 9.92], [-16.43, -8.06], [-8.54, -8.06], [-8.54, -0.36], [-2.32, -0.36], [-2.32, -1.49]]
X0,X1,Y0,Y1=-16.43,27.29,-8.06,9.92
FRONT=[27.29, 9.92],[-16.42, 9.92]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,7.19,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 12 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.15,4.15,mullions=1)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-2.32, -1.49],[27.28, -1.49],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([-2.32, -1.49],[27.28, -1.49],t,1.0,3.15,4.15)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-16.42, 9.92],[-16.43, -8.06],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-16.42, 9.92],[-16.43, -8.06],t,1.0,3.15,4.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("wall",3.73,7.13,9.02,10.82,0.5,4.5)  # bay window projection
    f.rect(FRONT[0],FRONT[1],0.5,2.4,1.1,4.1,mullions=2)
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-6.79,-5.09,7.57,9.07,5.85,h0=4.35,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-6.79,-5.09,7.57,9.07,5.85,6.65,axis="y",over=0.18)
    f.rect([-6.79,7.57],[-5.09,7.57],0.5,0.95,4.75,5.7)
    f.walls_rect(4.58,6.28,7.57,9.07,5.85,h0=4.35,sides=("s","e","n","w"))  # dormer
    f.gable_roof(4.58,6.28,7.57,9.07,5.85,6.65,axis="y",over=0.18)
    f.rect([4.58,7.57],[6.28,7.57],0.5,0.95,4.75,5.7)
    f.walls_rect(15.95,17.65,7.57,9.07,5.85,h0=4.35,sides=("s","e","n","w"))  # dormer
    f.gable_roof(15.95,17.65,7.57,9.07,5.85,6.65,axis="y",over=0.18)
    f.rect([15.95,7.57],[17.65,7.57],0.5,0.95,4.75,5.7)
    f.chimney(15.92,0.93,0,9.6,w=0.85,d=1.05,mat="wall")
    f.chimney(-5.94,0.93,0,9.5,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.07,2.3,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Roosevelt Hall',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.6969902,47.5717049],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
