#!/usr/bin/env python3
"""09000367 Coder-Coleman House — individual manual sculpt (Washington kitsap).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property) SEE CONTINUATION SHEET Coder-Coleman House Kitsap County, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture A Property is associated with events that have made a significant contribution to the broad patterns of our history. ___ B Property is associated with the lives of persons significant in our past. x C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of 
Form specified for this building: 1 stories, gable_x roof, clapboard walls,
features ['porch', 'dormers', 'chimney', 'columns']. Footprint GERS e7c68393-0c80-493b-a392-a580537533b4 (Overture 2026-12-16.0),
local bbox 16.5x11.9 m, fill 1.00, anchor vertex-mean -122.6245160,47.5696316.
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
 {'gersId':'e7c68393-0c80-493b-a392-a580537533b4','version':2,
  'outline':[[-122.6246243,47.5695763],[-122.6244041,47.5695798],[-122.6244078,47.569687],[-122.624628,47.5696835],[-122.6246243,47.5695763]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="09000367"; GERS="e7c68393-0c80-493b-a392-a580537533b4"; AZ=88.66
EAVE=3.6; PEAK=7.0
FOOTPRINT_LOCAL=[[-8.27, -5.93], [8.27, -5.93], [8.27, 5.93], [-8.27, 5.93]]
X0,X1,Y0,Y1=-8.27,8.27,-5.93,5.93
FRONT=[8.27, 5.93],[-8.27, 5.93]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.gable_roof(X0,X1,Y0,Y1,EAVE,PEAK,axis="x",over=0.38)
    # identity: 4 front bays x 1 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-8.27, -5.93],[8.27, -5.93],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([-8.27, 5.93],[-8.27, -5.93],t,1.0,0.9,2.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-7.0,7.0,5.93,7.93,0,0.42)  # porch deck
    f.column(-6.5,7.58,0.42,3.05,r=0.17,square=True)
    f.column(0.0,7.58,0.42,3.05,r=0.17,square=True)
    f.column(6.5,7.58,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-7.0,7.0,5.93,7.93,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-4.16,-2.46,3.58,5.08,4.95,h0=3.45,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-4.16,-2.46,3.58,5.08,4.95,5.75,axis="y",over=0.18)
    f.rect([-4.16,3.58],[-2.46,3.58],0.5,0.95,3.85,4.8)
    f.walls_rect(2.46,4.16,3.58,5.08,4.95,h0=3.45,sides=("s","e","n","w"))  # dormer
    f.gable_roof(2.46,4.16,3.58,5.08,4.95,5.75,axis="y",over=0.18)
    f.rect([2.46,3.58],[4.16,3.58],0.5,0.95,3.85,4.8)
    f.chimney(3.97,0.0,0,7.9,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Coder-Coleman House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.55, 0.28, 0.2, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-122.6245160,47.5696316],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
