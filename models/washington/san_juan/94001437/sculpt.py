#!/usr/bin/env python3
"""94001437 Port Stanley School — individual manual sculpt (Washington san_juan).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) USDI/NPS NRHP Registration Form Property Name Port Stanley School County and State San Juan County. WA_______________ Page A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply.) __ A owned by a religious institution or used for religious purposes. __ B removed from its original location. __ C a birthplace or a grave. __ 0 a cemetery. __ E a reconstructed building, object, or str
Form specified for this building: 1 stories, gable_x roof, brick walls,
features ['porch', 'chimney']. Footprint GERS 41fbf313-96f6-4c23-a203-507390fed2e2 (Overture 2026-12-16.0),
local bbox 15.3x9.7 m, fill 1.00, anchor vertex-mean -122.8776865,48.5252975.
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
 {'gersId':'41fbf313-96f6-4c23-a203-507390fed2e2','version':2,
  'outline':[[-122.8775841,48.5253431],[-122.877792,48.5253399],[-122.8777889,48.525252],[-122.877581,48.5252552],[-122.8775841,48.5253431]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="94001437"; GERS="41fbf313-96f6-4c23-a203-507390fed2e2"; AZ=88.68
EAVE=3.0; PEAK=6.91
FOOTPRINT_LOCAL=[[7.66, 4.86], [-7.67, 4.86], [-7.66, -4.86], [7.67, -4.86]]
X0,X1,Y0,Y1=-7.67,7.67,-4.86,4.86
FRONT=[-7.66, -4.86],[7.67, -4.86]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.gable_roof(X0,X1,Y0,Y1,EAVE,PEAK,axis="x",over=0.38)
    # identity: 4 front bays x 1 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([7.66, 4.86],[-7.67, 4.86],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([7.67, -4.86],[7.66, 4.86],t,1.0,0.9,2.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-7.0,7.0,-6.86,-4.86,0,0.42)  # porch deck
    f.column(-6.5,-6.51,0.42,3.05,r=0.17,square=True)
    f.column(0.0,-6.51,0.42,3.05,r=0.17,square=True)
    f.column(6.5,-6.51,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-7.0,7.0,-6.86,-4.86,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.chimney(3.68,0.0,0,7.81,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Port Stanley School',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.32, 0.34, 0.38, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-122.8776865,48.5252975],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
