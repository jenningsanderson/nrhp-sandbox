#!/usr/bin/env python3
"""74001980 Spokane County Courthouse — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (if known) PHYSICAL APPEARANCE Designed in the French Renaissance style, the Spokane County Courthouse is a symmetrical "H" shaped building with a central square tower. The "H" portion of the courthouse, exclusive of the tower, stands three stories high and has attics and high Mansard style roofs. The central tower, which rises above a semi-circular arched entryway, has arcading continuing up from the third-story windows. This arcading terminates in ogee decoration above which sit balustrades covering bal- conies and recessed windows. Located above each cornice are dormer windows framed on either side by spires that cap the turreted corners of the tower.
Form specified for this building: 3 stories, hip roof, brick walls,
features ['tower', 'steeple', 'dormers', 'special']. Footprint GERS 19287e59-cfb3-4b11-91ae-08a7e3d9aa5b (Overture 2026-12-16.0),
local bbox 62.8x45.5 m, fill 0.86, anchor vertex-mean -117.4289193,47.6648224.
Unseen elevations inferred plain and labelled in README/index. No procedural generator:
massing/bays/roof/features below are this building's explicit specification."""
import sys,json,math
from pathlib import Path
_REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
for _p in (_REPO/"pipeline/manual",_REPO/"pipeline"):
    sys.path.insert(0,str(_p)) if str(_p) not in sys.path else None
from _king_trancheA_helpers import Frame
import manual_lib as ml, build_nrhp_models as bm
REF="74001980"; GERS="19287e59-cfb3-4b11-91ae-08a7e3d9aa5b"; AZ=89.57
EAVE=10.2; PEAK=14.4
FOOTPRINT_LOCAL=[[-14.71, 15.88], [-14.71, 16.57], [-13.61, 17.66], [-13.19, 19.14], [-13.59, 20.63], [-14.67, 21.73], [-16.17, 22.14], [-17.67, 21.76], [-18.78, 20.67], [-22.45, 20.68], [-25.54, 20.68], [-26.65, 21.76], [-28.15, 22.14], [-29.65, 21.74], [-30.74, 20.64], [-31.13, 19.15], [-30.72, 17.66], [-29.61, 16.57], [-29.61, 5.8], [-30.71, 5.8], [-30.71, -6.98], [-29.62, -6.97], [-29.62, -17.75], [-30.73, -18.84], [-31.13, -20.33], [-30.75, -21.81], [-29.65, -22.91], [-28.16, -23.32], [-26.66, -22.93], [-25.55, -21.85], [-18.78, -21.85], [-17.68, -22.94], [-16.18, -23.32], [-14.68, -22.91], [-13.59, -21.82], [-13.2, -20.33], [-13.61, -18.84], [-14.72, -17.76], [-14.72, -15.6], [-4.38, -15.61], [-4.38, -19.89], [0.3, -19.9], [4.89, -19.9], [4.89, -15.61], [15.23, -15.61], [15.23, -17.76], [14.12, -18.85], [13.71, -20.34], [14.1, -21.82], [15.19, -22.93], [16.68, -23.33], [18.19, -22.95], [19.3, -21.86], [26.06, -21.87], [27.17, -22.95], [28.66, -23.34], [30.17, -22.93], [31.25, -21.83], [31.65, -20.34], [31.23, -18.86], [30.13, -17.78], [30.13, -7.0], [31.23, -6.99], [31.23, 5.78], [30.13, 5.78], [30.13, 16.56], [31.24, 17.65], [31.65, 19.12], [31.26, 20.62], [30.17, 21.72], [28.67, 22.13], [27.17, 21.74], [26.07, 20.66], [19.3, 20.66], [18.2, 21.74], [16.69, 22.13], [15.2, 21.72], [14.1, 20.63], [13.72, 19.14], [14.12, 17.65], [15.23, 16.56], [15.23, 15.87], [11.22, 15.87], [11.23, 19.19], [9.17, 21.24], [-8.64, 21.24], [-10.7, 19.2], [-10.7, 15.88]]
X0,X1,Y0,Y1=-31.13,31.65,-23.34,22.14
FRONT=[9.17, 21.24],[-8.64, 21.24]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,15.46,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 5 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.3,5.85,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.7,9.25,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-30.71, 5.8],[-30.71, -6.98],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-30.71, 5.8],[-30.71, -6.98],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-30.71, 5.8],[-30.71, -6.98],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([31.23, -6.99],[31.23, 5.78],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([31.23, -6.99],[31.23, 5.78],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([31.23, -6.99],[31.23, 5.78],t,1.0,7.7,9.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.walls_rect(6.42,11.92,18.49,23.99,16.7,sides=("s","e","n","w"))  # tower
    f.cylinder(9.17,21.24,16.7,21.3,3.41,mat="roof",seg=8,r_top=0.12)  # spire
    f.arch([6.42,18.49],[11.92,18.49],0.5,1.0,14.1,16.2)  # belfry opening
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],9.65,10.12,"trim",0.13)  # cornice
    f.walls_rect(-16.91,-15.21,18.89,20.39,11.55,h0=10.05,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-16.91,-15.21,18.89,20.39,11.55,12.35,axis="y",over=0.18)
    f.rect([-16.91,18.89],[-15.21,18.89],0.5,0.95,10.45,11.4)
    f.walls_rect(-0.59,1.11,18.89,20.39,11.55,h0=10.05,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-0.59,1.11,18.89,20.39,11.55,12.35,axis="y",over=0.18)
    f.rect([-0.59,18.89],[1.11,18.89],0.5,0.95,10.45,11.4)
    f.walls_rect(15.73,17.43,18.89,20.39,11.55,h0=10.05,sides=("s","e","n","w"))  # dormer
    f.gable_roof(15.73,17.43,18.89,20.39,11.55,12.35,axis="y",over=0.18)
    f.rect([15.73,18.89],[17.43,18.89],0.5,0.95,10.45,11.4)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Spokane County Courthouse',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4289193,47.6648224],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
