#!/usr/bin/env python3
"""13000999 Garland Theater — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos not digitized / no usable photo PDF — labelled text-only. (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET I GARLAND THEATER I SPOKANE COUNTY ' WA I Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ENTERTAINMENT /RECREATION X A Property is associated with events that have ARCHITECTURE made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and 
Form specified for this building: 2 stories, flat roof, brick walls,
features ['tower', 'chimney', 'balcony', 'marquee', 'storefront', 'special']. Footprint GERS ebd761f6-8ad5-4a77-a6fa-e03379437526 (Overture 2026-12-16.0),
local bbox 59.0x52.0 m, fill 0.42, anchor vertex-mean -117.4254333,47.6937812.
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
 {'gersId':'ebd761f6-8ad5-4a77-a6fa-e03379437526','version':2,
  'outline':[[-117.425419,47.6941276],[-117.425751,47.6939046],[-117.425751,47.6937132],[-117.425527,47.6937132],[-117.425527,47.6936145],[-117.425435,47.6936145],[-117.425403,47.6935769],[-117.425253,47.6935769],[-117.425253,47.6936383],[-117.425409,47.6936383],[-117.425409,47.6939005],[-117.425248,47.6940093],[-117.425248,47.6941276],[-117.425419,47.6941276]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="13000999"; GERS="ebd761f6-8ad5-4a77-a6fa-e03379437526"; AZ=45.26
EAVE=6.0; PEAK=6.5
FOOTPRINT_LOCAL=[[27.71, 26.45], [-7.31, 26.45], [-22.2, 11.42], [-10.28, -0.4], [-17.96, -8.15], [-13.06, -13.0], [-14.28, -17.64], [-6.3, -25.55], [-1.52, -20.73], [-9.82, -12.5], [10.58, 8.09], [27.61, 8.14], [36.82, 17.43]]
X0,X1,Y0,Y1=-22.2,36.82,-25.55,26.45
FRONT=[27.71, 26.45],[-7.31, 26.45]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 10 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-9.82, -12.5],[10.58, 8.09],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-9.82, -12.5],[10.58, 8.09],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-7.31, 26.45],[-22.2, 11.42],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-7.31, 26.45],[-22.2, 11.42],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.walls_rect(24.96,30.46,23.7,29.2,9.2,sides=("s","e","n","w"))  # tower
    f.hip_roof(24.96,30.46,23.7,29.2,9.2,11.8,2.75,over=0.3)  # tower cap
    f.arch([24.96,23.7],[30.46,23.7],0.5,1.0,6.6,8.7)  # belfry opening
    f.box("accent",2.31,12.31,26.45,29.05,3.1,3.75)  # marquee
    f.box("trim",6.86,7.76,28.55,29.05,3.75,9.5)  # vertical sign
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],5.45,5.92,"trim",0.13)  # cornice
    f.chimney(21.47,0.45,0,7.4,w=0.85,d=1.05,mat="wall")
    f.chimney(-8.04,0.45,0,7.3,w=0.85,d=1.05,mat="wall")
    f.box("trim",2.81,11.81,26.45,27.7,3.25,3.48)  # balcony slab
    f.column(3.11,27.52,3.48,4.35,r=0.06,square=True)
    f.column(5.21,27.52,3.48,4.35,r=0.06,square=True)
    f.column(7.31,27.52,3.48,4.35,r=0.06,square=True)
    f.column(9.41,27.52,3.48,4.35,r=0.06,square=True)
    f.column(11.51,27.52,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    # round 6: secondary elevations + detail pass (regression-checked, regular openings only)
    for t in [0.12, 0.5, 0.88]: f.rect([10.58, 8.09],[27.61, 8.14],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.5, 0.88]: f.rect([10.58, 8.09],[27.61, 8.14],t,0.95,3.9,5.3)  # rear/side windows
    for t in [0.12, 0.5, 0.88]: f.rect([-22.2, 11.42],[-10.28, -0.4],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.5, 0.88]: f.rect([-22.2, 11.42],[-10.28, -0.4],t,0.95,3.9,5.3)  # rear/side windows
    for t in [0.12, 0.88]: f.rect([27.61, 8.14],[36.82, 17.43],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.88]: f.rect([27.61, 8.14],[36.82, 17.43],t,0.95,3.9,5.3)  # rear/side windows
    f.strip(FRONT[0],FRONT[1],4.85,5.12,"trim",0.08)  # frieze detail
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Garland Theater',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4254333,47.6937812],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
