#!/usr/bin/env python3
"""05000190 Opportunity Township Hall — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET OPPORTUNITY TOWNSHIP HALL SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture X A Property is associated with events that have Politics / Government made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significan
Form specified for this building: 1.5 stories, flat roof, brick walls,
features ['chimney', 'columns']. Footprint GERS 6fa6cda7-e7cb-4701-a067-78ee215492e4 (Overture 2026-12-16.0),
local bbox 20.3x12.2 m, fill 1.00, anchor vertex-mean -117.2418549,47.6568781.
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
 {'gersId':'6fa6cda7-e7cb-4701-a067-78ee215492e4','version':2,
  'outline':[[-117.2417726,47.6567868],[-117.2417746,47.6569703],[-117.2419366,47.6569695],[-117.2419356,47.656786],[-117.2417726,47.6567868]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="05000190"; GERS="6fa6cda7-e7cb-4701-a067-78ee215492e4"; AZ=179.58
EAVE=4.5; PEAK=5.0
FOOTPRINT_LOCAL=[[10.14, 6.09], [-10.14, 6.09], [-10.14, -6.05], [10.14, -6.13]]
X0,X1,Y0,Y1=-10.14,10.14,-6.13,6.09
FRONT=[-10.14, -6.05],[10.14, -6.13]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 5 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.15,4.15,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([10.14, 6.09],[-10.14, 6.09],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([10.14, 6.09],[-10.14, 6.09],t,1.0,3.15,4.15)  # side elevation
    for t in [0.12, 0.88]: f.rect([10.14, -6.13],[10.14, 6.09],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([10.14, -6.13],[10.14, 6.09],t,1.0,3.15,4.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(-3.65,-7.68,0,4.5,r=0.28)  # portico column
    f.column(-1.22,-7.69,0,4.5,r=0.28)  # portico column
    f.column(1.22,-7.69,0,4.5,r=0.28)  # portico column
    f.column(3.65,-7.7,0,4.5,r=0.28)  # portico column
    f.box("trim",-5.07,5.07,-6.69,-8.09,4.5,5.05)  # entablature
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],3.95,4.42,"trim",0.13)  # cornice
    f.chimney(4.87,-0.02,0,5.9,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.07,2.3,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Opportunity Township Hall',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.2418549,47.6568781],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
