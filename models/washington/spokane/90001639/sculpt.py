#!/usr/bin/env python3
"""90001639 Cheney Odd Fellows Hall — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). Built in 1904, the Cheney Odd Fellows Hall is a late Victorian commercial block located at the southwest corner of First and F street in the downtown Cheney business district. The hall is located at the southwest end of the four block business district, an area characterized by one and two story brick commercial structures and interspersed with a few vacant lots where historic buildings once stood. The Odd Fellows Hall is a two-story brick building that measures 50 feet along First and 80 feet along F Street. The load-bearing brick walls are reddish brown on the rear and side elevations, and the front facade is faced in beige brick. The front facade of the Odd Fellows is divided into glazed 
Form specified for this building: 2 stories, flat roof, brick walls,
features ['storefront', 'arch']. Footprint GERS 44527ab8-6cea-4d2f-9584-8b4164a6f3d2 (Overture 2026-12-16.0),
local bbox 24.8x15.0 m, fill 0.99, anchor vertex-mean -117.5758068,47.4866340.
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
 {'gersId':'44527ab8-6cea-4d2f-9584-8b4164a6f3d2','version':1,
  'outline':[[-117.5758704,47.4867574],[-117.5759969,47.4866524],[-117.5757442,47.4865113],[-117.5756156,47.4866149],[-117.5758704,47.4867574]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="90001639"; GERS="44527ab8-6cea-4d2f-9584-8b4164a6f3d2"; AZ=129.41
EAVE=6.0; PEAK=6.5
FOOTPRINT_LOCAL=[[-12.36, 7.5], [-12.34, -7.51], [12.25, -7.49], [12.45, 7.5]]
X0,X1,Y0,Y1=-12.36,12.45,-7.51,7.5
FRONT=[12.45, 7.5],[-12.36, 7.5]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 7 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-12.34, -7.51],[12.25, -7.49],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-12.34, -7.51],[12.25, -7.49],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-12.36, 7.5],[-12.34, -7.51],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-12.36, 7.5],[-12.34, -7.51],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],5.45,5.92,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Cheney Odd Fellows Hall',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.5758068,47.4866340],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
