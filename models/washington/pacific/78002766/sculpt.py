#!/usr/bin/env python3
"""78002766 Tokeland Hotel — individual manual sculpt (Washington pacific).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (IF KNOWN) PHYSICAL APPEARANCE The Tokeland Hotel stands on Toke Point, a windswept peninsula off the north shore of Washington's Willapa Bay. The present-day "front" elevation of the hotel faces west, while the "rear" elevation commands a northeasterly view of the bay, across a landscaped lawn. To the north of the hotel property is a large frame tavern which is regularly open for business. The present-day: Tokeland Hotel is the result of at least three additions to the Kindred family farmhouse, first built in 1885. The original structure was a two-story wood frame building with a gabled roof and a brick fireplace built into the north wall.
Form specified for this building: 2 stories, gable_x roof, clapboard walls,
features ['porch']. Footprint GERS f075efa0-ef76-42d1-adfd-1092cbe2912e (Overture 2026-12-16.0),
local bbox 32.3x18.3 m, fill 0.92, anchor vertex-mean -123.9845239,46.7083974.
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
 {'gersId':'f075efa0-ef76-42d1-adfd-1092cbe2912e','version':2,
  'outline':[[-123.984471,46.7085404],[-123.9846745,46.70855],[-123.9847037,46.7082586],[-123.9844861,46.7082484],[-123.9844766,46.7083426],[-123.9844549,46.7083416],[-123.9844442,46.7084479],[-123.9844801,46.7084496],[-123.984471,46.7085404]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="78002766"; GERS="f075efa0-ef76-42d1-adfd-1092cbe2912e"; AZ=3.96
EAVE=6.0; PEAK=10.2
FOOTPRINT_LOCAL=[[16.05, -2.94], [16.04, 12.63], [-16.25, 12.63], [-16.23, -4.01], [-5.79, -4.02], [-5.79, -5.68], [5.99, -5.68], [5.99, -2.94]]
X0,X1,Y0,Y1=-16.25,16.05,-5.68,12.63
FRONT=[16.04, 12.63],[-16.25, 12.63]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.gable_roof(X0,X1,Y0,Y1,EAVE,PEAK,axis="x",over=0.38)
    # identity: 9 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([-16.25, 12.63],[-16.23, -4.01],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-16.25, 12.63],[-16.23, -4.01],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([16.05, -2.94],[16.04, 12.63],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([16.05, -2.94],[16.04, 12.63],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-7.11,6.89,12.63,14.63,0,0.42)  # porch deck
    f.column(-6.61,14.28,0.42,3.05,r=0.17,square=True)
    f.column(-0.11,14.28,0.42,3.05,r=0.17,square=True)
    f.column(6.39,14.28,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-7.11,6.89,12.63,14.63,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Tokeland Hotel',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.84, 0.8, 0.7, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-123.9845239,46.7083974],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
