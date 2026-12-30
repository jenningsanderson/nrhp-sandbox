#!/usr/bin/env python3
"""05000920 Hillyard High School — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET Hlllyard High School SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark V in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) EDUCATION X A Property is associated with events that have COMMERCE made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. __ C Property embodies the distinctive characteristics Period of Significance of a type, period, or method of constru
Form specified for this building: 3 stories, flat roof, brick walls,
features ['tower', 'cupola', 'chimney', 'arch']. Footprint GERS 0ee5f590-f2f0-49e8-a371-563e1e6663d4 (Overture 2026-12-16.0),
local bbox 26.7x46.4 m, fill 0.86, anchor vertex-mean -117.3684750,47.7062891.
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
 {'gersId':'0ee5f590-f2f0-49e8-a371-563e1e6663d4','version':3,
  'outline':[[-117.3683107,47.706087],[-117.3683107,47.7062805],[-117.3683297,47.7062805],[-117.3683287,47.7065066],[-117.3685927,47.7065071],[-117.3685937,47.7062815],[-117.3686667,47.7062816],[-117.3686667,47.7060877],[-117.3683107,47.706087]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="05000920"; GERS="0ee5f590-f2f0-49e8-a371-563e1e6663d4"; AZ=90.17
EAVE=12.21; PEAK=12.71
FOOTPRINT_LOCAL=[[12.37, -22.3], [12.31, -0.91], [10.88, -0.91], [10.89, 24.08], [-8.89, 24.08], [-8.89, -0.86], [-14.36, -0.87], [-14.3, -22.3]]
X0,X1,Y0,Y1=-14.36,12.37,-22.3,24.08
FRONT=[-14.3, -22.3],[12.37, -22.3]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 7 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.25,0.9,2.8)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.97,6.52,mullions=1)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,9.04,10.59,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([10.88, -0.91],[10.89, 24.08],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([10.88, -0.91],[10.89, 24.08],t,1.0,4.97,6.42)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([10.88, -0.91],[10.89, 24.08],t,1.0,9.04,10.49)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-8.89, 24.08],[-8.89, -0.86],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-8.89, 24.08],[-8.89, -0.86],t,1.0,4.97,6.42)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-8.89, 24.08],[-8.89, -0.86],t,1.0,9.04,10.49)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.walls_rect(-17.05,-11.55,-25.05,-19.55,15.41,sides=("s","e","n","w"))  # tower
    f.hip_roof(-17.05,-11.55,-25.05,-19.55,15.41,18.01,2.75,over=0.3)  # tower cap
    f.arch([-17.05,-25.05],[-11.55,-25.05],0.5,1.0,12.81,14.91)  # belfry opening
    f.cylinder(0.0,0.0,12.31,14.51,2.1,mat="wall",seg=16)  # dome/cupola drum
    f.cylinder(0.0,0.0,14.51,16.51,2.27,mat="roof",seg=16,r_top=0.25)  # dome
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],11.66,12.13,"trim",0.13)  # cornice
    f.chimney(5.42,0.89,0,13.61,w=0.85,d=1.05,mat="wall")
    f.chimney(-7.94,0.89,0,13.51,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.89,4.12,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],7.96,8.19,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Hillyard High School',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3684750,47.7062891],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
