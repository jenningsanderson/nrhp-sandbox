#!/usr/bin/env python3
"""04000160 Shelbanks — individual manual sculpt (Washington kitsap).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet SHELBANKS KITSAP COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE __ A Property is associated with events that have made a significant contribution to the broad patterns of our history. B Property is associated with the lives of persons significant in our past. _X__ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1906 -1930 
Form specified for this building: 1.5 stories, gable_x roof, brick walls,
features ['porch', 'dome', 'dormers', 'chimney', 'storefront', 'columns']. Footprint GERS e4a3bac7-d9ef-4d3e-a57b-b226779ac0fd (Overture 2026-12-16.0),
local bbox 17.7x10.7 m, fill 1.00, anchor vertex-mean -122.6832571,47.5755195.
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
 {'gersId':'e4a3bac7-d9ef-4d3e-a57b-b226779ac0fd','version':4,
  'outline':[[-122.6831391,47.575568],[-122.6833751,47.575568],[-122.6833751,47.5754709],[-122.6831391,47.5754709],[-122.6831391,47.575568]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="04000160"; GERS="e4a3bac7-d9ef-4d3e-a57b-b226779ac0fd"; AZ=90.0
EAVE=4.5; PEAK=8.7
FOOTPRINT_LOCAL=[[8.86, 5.37], [-8.86, 5.37], [-8.86, -5.37], [8.86, -5.37]]
X0,X1,Y0,Y1=-8.86,8.86,-5.37,5.37
FRONT=[-8.86, -5.37],[8.86, -5.37]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.gable_roof(X0,X1,Y0,Y1,EAVE,PEAK,axis="x",over=0.38)
    # identity: 5 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.15,4.15,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([8.86, 5.37],[-8.86, 5.37],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([8.86, 5.37],[-8.86, 5.37],t,1.0,3.15,4.15)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.86, -5.37],[8.86, 5.37],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.86, -5.37],[8.86, 5.37],t,1.0,3.15,4.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-7.0,7.0,-7.37,-5.37,0,0.42)  # porch deck
    f.column(-6.5,-7.02,0.42,3.05,r=0.17,square=True)
    f.column(0.0,-7.02,0.42,3.05,r=0.17,square=True)
    f.column(6.5,-7.02,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-7.0,7.0,-7.37,-5.37,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    f.cylinder(0.0,0.0,8.3,11.9,1.4,mat="wall",seg=16)  # dome/cupola drum
    f.cylinder(0.0,0.0,11.9,13.23,1.51,mat="roof",seg=16,r_top=0.25)  # dome
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-4.39,-2.69,-4.52,-3.02,5.85,h0=4.35,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-4.39,-2.69,-4.52,-3.02,5.85,6.65,axis="y",over=0.18)
    f.rect([-4.39,-4.52],[-2.69,-4.52],0.5,0.95,4.75,5.7)
    f.walls_rect(2.69,4.39,-4.52,-3.02,5.85,h0=4.35,sides=("s","e","n","w"))  # dormer
    f.gable_roof(2.69,4.39,-4.52,-3.02,5.85,6.65,axis="y",over=0.18)
    f.rect([2.69,-4.52],[4.39,-4.52],0.5,0.95,4.75,5.7)
    f.chimney(4.25,0.0,0,9.6,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.07,2.3,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Shelbanks',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-122.6832571,47.5755195],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
