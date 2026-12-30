#!/usr/bin/env python3
"""05001063 Trout Lake Tourist Club — individual manual sculpt (Washington klickitat).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET TROUT LAKE TOURIST CLUB KLICKITAT COUNTY . Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) COMMERCE x A Property is associated with events that have ENTERTAINMENT/ RECREATION made a significant contribution to the broad patterns ARCHITECTURE of our history. __ B Property is associated with the lives of persons significant in our past. x C Property embodies the distinctive characteristics of a type, period, or method of construction
Form specified for this building: 2 stories, hip roof, clapboard walls,
features ['porch', 'dormers', 'storefront']. Footprint GERS 4816aaa4-3a5a-4a4d-9cf8-98c4ea48b743 (Overture 2026-12-16.0),
local bbox 31.3x16.1 m, fill 0.84, anchor vertex-mean -121.5394943,46.0021272.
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
 {'gersId':'4816aaa4-3a5a-4a4d-9cf8-98c4ea48b743','version':3,
  'outline':[[-121.5392796,46.002025],[-121.5392234,46.0021648],[-121.5395309,46.0022244],[-121.5395446,46.0021903],[-121.5396271,46.0022063],[-121.5396502,46.002149],[-121.5396225,46.0021436],[-121.5396372,46.0021069],[-121.5395082,46.0020819],[-121.5395002,46.0021018],[-121.5393978,46.0020819],[-121.5394105,46.0020504],[-121.5392796,46.002025]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="05001063"; GERS="4816aaa4-3a5a-4a4d-9cf8-98c4ea48b743"; AZ=105.49
EAVE=6.0; PEAK=10.2
FOOTPRINT_LOCAL=[[19.02, -6.45], [19.08, 9.6], [-5.59, 9.6], [-5.61, 5.69], [-12.23, 5.69], [-12.26, -0.89], [-10.03, -0.9], [-10.05, -5.11], [0.3, -5.11], [0.31, -2.83], [8.53, -2.83], [8.51, -6.45]]
X0,X1,Y0,Y1=-12.26,19.08,-6.45,9.6
FRONT=[19.08, 9.6],[-5.59, 9.6]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,5.46,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 7 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([19.02, -6.45],[19.08, 9.6],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([19.02, -6.45],[19.08, 9.6],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.51, -6.45],[19.02, -6.45],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.51, -6.45],[19.02, -6.45],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-0.26,13.74,9.6,11.6,0,0.42)  # porch deck
    f.column(0.24,11.25,0.42,3.05,r=0.17,square=True)
    f.column(6.74,11.25,0.42,3.05,r=0.17,square=True)
    f.column(13.24,11.25,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-0.26,13.74,9.6,11.6,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],5.45,5.92,"trim",0.13)  # cornice
    f.walls_rect(-5.59,-3.89,7.25,8.75,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-5.59,-3.89,7.25,8.75,7.35,8.15,axis="y",over=0.18)
    f.rect([-5.59,7.25],[-3.89,7.25],0.5,0.95,6.25,7.2)
    f.walls_rect(2.56,4.26,7.25,8.75,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(2.56,4.26,7.25,8.75,7.35,8.15,axis="y",over=0.18)
    f.rect([2.56,7.25],[4.26,7.25],0.5,0.95,6.25,7.2)
    f.walls_rect(10.71,12.41,7.25,8.75,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(10.71,12.41,7.25,8.75,7.35,8.15,axis="y",over=0.18)
    f.rect([10.71,7.25],[12.41,7.25],0.5,0.95,6.25,7.2)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Trout Lake Tourist Club',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-121.5394943,46.0021272],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
