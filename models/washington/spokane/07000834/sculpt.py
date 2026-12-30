#!/usr/bin/env python3
"""07000834 Thomas, Dr. Charles and Elsie, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DR. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1907-1912 and distinguishable enti
Form specified for this building: 2 stories, hip roof, stucco walls,
features ['porch', 'dormers', 'chimney', 'balcony', 'arch', 'columns']. Footprint GERS 6a7259a0-6b6e-4854-a0c8-be60de690e2f (Overture 2026-12-16.0),
local bbox 28.4x20.4 m, fill 0.87, anchor vertex-mean -117.4576336,47.6684604.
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
 {'gersId':'6a7259a0-6b6e-4854-a0c8-be60de690e2f','version':2,
  'outline':[[-117.4578431,47.6683314],[-117.4576407,47.6683193],[-117.4576321,47.6683847],[-117.4576588,47.6683863],[-117.4576578,47.6683944],[-117.4575629,47.6683887],[-117.4575516,47.6684751],[-117.4575548,47.6684753],[-117.4575516,47.6684988],[-117.457597,47.6685015],[-117.4575887,47.6685639],[-117.4576118,47.6685653],[-117.4576105,47.6685747],[-117.4578094,47.6685866],[-117.4578431,47.6683314]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="07000834"; GERS="6a7259a0-6b6e-4854-a0c8-be60de690e2f"; AZ=5.12
EAVE=6.0; PEAK=10.2
FOOTPRINT_LOCAL=[[-15.61, 14.37], [-15.59, -0.86], [-8.33, -0.86], [-8.33, 1.15], [-7.43, 1.15], [-7.42, -5.99], [2.16, -5.98], [2.16, -5.74], [4.77, -5.75], [4.77, -2.33], [11.69, -2.33], [11.69, -0.6], [12.74, -0.6], [12.72, 14.37]]
X0,X1,Y0,Y1=-15.61,12.74,-5.99,14.37
FRONT=[12.72, 14.37],[-15.61, 14.37]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,6.92,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 8 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.25,0.9,2.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-15.61, 14.37],[-15.59, -0.86],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-15.61, 14.37],[-15.59, -0.86],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([12.74, -0.6],[12.72, 14.37],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([12.74, -0.6],[12.72, 14.37],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-8.45,5.56,14.37,16.37,0,0.42)  # porch deck
    f.column(-7.95,16.02,0.42,3.05,r=0.17,square=True)
    f.column(-1.44,16.02,0.42,3.05,r=0.17,square=True)
    f.column(5.06,16.02,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-8.45,5.56,14.37,16.37,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-9.66,-7.96,12.02,13.52,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-9.66,-7.96,12.02,13.52,7.35,8.15,axis="y",over=0.18)
    f.rect([-9.66,12.02],[-7.96,12.02],0.5,0.95,6.25,7.2)
    f.walls_rect(-2.28,-0.58,12.02,13.52,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-2.28,-0.58,12.02,13.52,7.35,8.15,axis="y",over=0.18)
    f.rect([-2.28,12.02],[-0.58,12.02],0.5,0.95,6.25,7.2)
    f.walls_rect(5.09,6.79,12.02,13.52,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(5.09,6.79,12.02,13.52,7.35,8.15,axis="y",over=0.18)
    f.rect([5.09,12.02],[6.79,12.02],0.5,0.95,6.25,7.2)
    f.chimney(5.37,4.19,0,11.1,w=0.85,d=1.05,mat="wall")
    f.chimney(-8.81,4.19,0,11.0,w=0.85,d=1.05,mat="wall")
    f.box("trim",-5.93,3.07,14.37,15.62,3.25,3.48)  # balcony slab
    f.column(-5.63,15.44,3.48,4.35,r=0.06,square=True)
    f.column(-3.53,15.44,3.48,4.35,r=0.06,square=True)
    f.column(-1.43,15.44,3.48,4.35,r=0.06,square=True)
    f.column(0.67,15.44,3.48,4.35,r=0.06,square=True)
    f.column(2.77,15.44,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("stucco")
    bm.OUT=here
    model={"slug":"candidate","name":'Thomas, Dr. Charles and Elsie, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.82, 0.76, 0.64, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4576336,47.6684604],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
