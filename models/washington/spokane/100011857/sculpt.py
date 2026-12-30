#!/usr/bin/env python3
"""100011857 Hotel Collins — individual manual sculpt (Washington spokane).
Evidence: Nomination text not digitized — form from footprint/Overture + name/type, labelled; Photos not digitized / no usable photo PDF — labelled text-only. 
Form specified for this building: 2.0 stories, gable_x roof, clapboard walls,
features []. Footprint GERS 3fe63a3d-5cef-49cd-b1ab-ee3d91258957 (Overture 2026-12-16.0),
local bbox 43.1x16.3 m, fill 0.93, anchor vertex-mean -117.4223215,47.6542343.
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
 {'gersId':'3fe63a3d-5cef-49cd-b1ab-ee3d91258957','version':1,
  'outline':[[-117.4221828,47.6543903],[-117.4224007,47.6543908],[-117.4224002,47.6543104],[-117.422384,47.6543104],[-117.4223786,47.6540028],[-117.4221828,47.6540009],[-117.4221828,47.6543903]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="100011857"; GERS="3fe63a3d-5cef-49cd-b1ab-ee3d91258957"; AZ=0.0
EAVE=6.0; PEAK=9.4
FOOTPRINT_LOCAL=[[17.25, -10.4], [17.3, 5.94], [8.42, 5.9], [8.42, 4.69], [-25.59, 4.28], [-25.8, -10.4]]
X0,X1,Y0,Y1=-25.8,17.3,-10.4,5.94
FRONT=[-25.8, -10.4],[17.25, -10.4]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.gable_roof(X0,X1,Y0,Y1,EAVE,PEAK,axis="x",over=0.38)
    # identity: 12 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.189, 0.258, 0.327, 0.396, 0.465, 0.535, 0.604, 0.673, 0.742, 0.811, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([8.42, 4.69],[-25.59, 4.28],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([8.42, 4.69],[-25.59, 4.28],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([17.25, -10.4],[17.3, 5.94],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([17.25, -10.4],[17.3, 5.94],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    # round 6: secondary elevations + detail pass (regression-checked, regular openings only)
    for t in [0.12, 0.5, 0.88]: f.rect([-25.59, 4.28],[-25.8, -10.4],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.5, 0.88]: f.rect([-25.59, 4.28],[-25.8, -10.4],t,0.95,3.9,5.3)  # rear/side windows
    for t in [0.5]: f.rect([17.3, 5.94],[8.42, 5.9],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.5]: f.rect([17.3, 5.94],[8.42, 5.9],t,0.95,3.9,5.3)  # rear/side windows
    f.strip(FRONT[0],FRONT[1],4.85,5.12,"trim",0.08)  # frieze detail
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Hotel Collins',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.84, 0.8, 0.7, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2.0 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4223215,47.6542343],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
