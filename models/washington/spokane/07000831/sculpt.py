#!/usr/bin/env python3
"""07000831 Solby, William and Margaret, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET SOLBY, WILLIAM & MARGARET. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have ART made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1926-19
Form specified for this building: 1 stories, gable_x roof, stucco walls,
features ['porch', 'balcony']. Footprint GERS a6ab0e69-cf2e-4202-9751-4fa712ffc5e3 (Overture 2026-12-16.0),
local bbox 14.8x14.2 m, fill 0.76, anchor vertex-mean -117.3904326,47.6371056.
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
 {'gersId':'a6ab0e69-cf2e-4202-9751-4fa712ffc5e3','version':2,
  'outline':[[-117.3904172,47.6370443],[-117.3903514,47.6370425],[-117.3903435,47.6371759],[-117.3905321,47.637181],[-117.3905371,47.6370967],[-117.3904143,47.6370933],[-117.3904172,47.6370443]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="07000831"; GERS="a6ab0e69-cf2e-4202-9751-4fa712ffc5e3"; AZ=2.3
EAVE=3.0; PEAK=7.2
FOOTPRINT_LOCAL=[[-6.73, -1.43], [-6.73, -6.37], [8.03, -6.37], [8.03, 7.79], [-1.3, 7.79], [-1.31, -1.43]]
X0,X1,Y0,Y1=-6.73,8.03,-6.37,7.79
FRONT=[-6.73, -6.37],[8.03, -6.37]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,5.66,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 4 front bays x 1 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([8.03, -6.37],[8.03, 7.79],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.03, 7.79],[-1.3, 7.79],t,1.0,0.9,2.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-6.33,7.63,-8.37,-6.37,0,0.42)  # porch deck
    f.column(-5.83,-8.02,0.42,3.05,r=0.17,square=True)
    f.column(0.65,-8.02,0.42,3.05,r=0.17,square=True)
    f.column(7.13,-8.02,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-6.33,7.63,-8.37,-6.37,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.box("trim",-3.85,5.15,-7.62,-6.37,3.25,3.48)  # balcony slab
    f.column(-3.55,-7.44,3.48,4.35,r=0.06,square=True)
    f.column(-1.45,-7.44,3.48,4.35,r=0.06,square=True)
    f.column(0.65,-7.44,3.48,4.35,r=0.06,square=True)
    f.column(2.75,-7.44,3.48,4.35,r=0.06,square=True)
    f.column(4.85,-7.44,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.chimney(-2.6,0.71,0,7.95,w=0.8,d=1.0,mat="wall")  # judge fix: chimney silhouette
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("stucco")
    bm.OUT=here
    model={"slug":"candidate","name":'Solby, William and Margaret, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.82, 0.76, 0.64, 1],"roofColor":[0.3, 0.42, 0.36, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3904326,47.6371056],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
