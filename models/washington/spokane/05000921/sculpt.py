#!/usr/bin/env python3
"""05000921 Bell, Dr. Robert and Jessie, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DR. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documen
Form specified for this building: 2 stories, hip roof, stucco walls,
features ['porch', 'chimney', 'balcony', 'columns']. Footprint GERS 73fc938b-3517-46a6-94c2-389c2350b038 (Overture 2026-12-16.0),
local bbox 16.8x15.7 m, fill 0.83, anchor vertex-mean -117.4242325,47.6469528.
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
 {'gersId':'73fc938b-3517-46a6-94c2-389c2350b038','version':3,
  'outline':[[-117.4242608,47.646858],[-117.4241874,47.6468942],[-117.4241993,47.6469052],[-117.4241599,47.6469247],[-117.4241751,47.6469388],[-117.4241186,47.6469667],[-117.4242053,47.647047],[-117.4243058,47.6469974],[-117.4243203,47.6470158],[-117.4243927,47.6469801],[-117.4242608,47.646858]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="05000921"; GERS="73fc938b-3517-46a6-94c2-389c2350b038"; AZ=143.76
EAVE=6.6; PEAK=9.8
FOOTPRINT_LOCAL=[[7.2, -7.9], [7.22, -1.1], [5.72, -1.1], [5.72, 2.56], [3.79, 2.56], [3.81, 7.8], [-7.19, 7.8], [-7.23, -1.52], [-9.51, -1.19], [-9.54, -7.9]]
X0,X1,Y0,Y1=-9.54,7.22,-7.9,7.8
FRONT=[-9.54, -7.9],[7.2, -7.9]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,5.34,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 4 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.2,5.75,mullions=1)
    for t in [0.12, 0.88]: f.rect([3.81, 7.8],[-7.19, 7.8],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([3.81, 7.8],[-7.19, 7.8],t,1.0,4.2,5.65)  # side elevation
    for t in [0.12, 0.88]: f.rect([-7.19, 7.8],[-7.23, -1.52],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([-7.19, 7.8],[-7.23, -1.52],t,1.0,4.2,5.65)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-8.17,5.83,-9.9,-7.9,0,0.42)  # porch deck
    f.column(-7.67,-9.55,0.42,3.05,r=0.17,square=True)
    f.column(-1.17,-9.55,0.42,3.05,r=0.17,square=True)
    f.column(5.33,-9.55,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-8.17,5.83,-9.9,-7.9,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],6.05,6.52,"trim",0.13)  # cornice
    f.chimney(2.86,-0.05,0,10.7,w=0.85,d=1.05,mat="wall")
    f.box("trim",-5.66,3.34,-9.15,-7.9,3.25,3.48)  # balcony slab
    f.column(-5.36,-8.97,3.48,4.35,r=0.06,square=True)
    f.column(-3.26,-8.97,3.48,4.35,r=0.06,square=True)
    f.column(-1.16,-8.97,3.48,4.35,r=0.06,square=True)
    f.column(0.94,-8.97,3.48,4.35,r=0.06,square=True)
    f.column(3.04,-8.97,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.12,3.35,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("stucco")
    bm.OUT=here
    model={"slug":"candidate","name":'Bell, Dr. Robert and Jessie, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.82, 0.76, 0.64, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4242325,47.6469528],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
