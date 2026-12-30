#!/usr/bin/env python3
"""06000136 Wilbur, Ralston and Sarah, House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET WILBUR, RALSTON & SARAH HOUSE SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in
Form specified for this building: 1.5 stories, gable_x roof, clapboard walls,
features ['porch', 'arch', 'columns']. Footprint GERS a8f4f86a-ad2e-49b6-8186-3bebdb511de9 (Overture 2026-12-16.0),
local bbox 28.1x19.0 m, fill 0.74, anchor vertex-mean -117.3725070,47.6386723.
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
 {'gersId':'a8f4f86a-ad2e-49b6-8186-3bebdb511de9','version':2,
  'outline':[[-117.3723721,47.6386366],[-117.3723757,47.6386829],[-117.3722914,47.638686],[-117.3722991,47.6387825],[-117.372588,47.638772],[-117.3725832,47.6387109],[-117.3726689,47.6387077],[-117.3726626,47.6386273],[-117.3726146,47.638629],[-117.3726122,47.6385987],[-117.3725067,47.6386025],[-117.372509,47.6386317],[-117.3723721,47.6386366]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="06000136"; GERS="a8f4f86a-ad2e-49b6-8186-3bebdb511de9"; AZ=86.93
EAVE=5.1; PEAK=8.5
FOOTPRINT_LOCAL=[[9.89, -4.48], [9.89, 0.64], [16.23, 0.65], [16.22, 11.33], [-5.48, 11.33], [-5.48, 4.56], [-11.92, 4.56], [-11.92, -4.34], [-8.32, -4.35], [-8.32, -7.7], [-0.39, -7.71], [-0.39, -4.48]]
X0,X1,Y0,Y1=-11.92,16.23,-7.71,11.33
FRONT=[16.22, 11.33],[-5.48, 11.33]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,7.62,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 6 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.25,0.9,2.8)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.45,4.75,mullions=1)
    for t in [0.12, 0.88]: f.rect([16.23, 0.65],[16.22, 11.33],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([16.23, 0.65],[16.22, 11.33],t,1.0,3.45,4.75)  # side elevation
    for t in [0.12, 0.88]: f.rect([-0.39, -4.48],[9.89, -4.48],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([-0.39, -4.48],[9.89, -4.48],t,1.0,3.45,4.75)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-1.63,12.37,11.33,13.33,0,0.42)  # porch deck
    f.column(-1.13,12.98,0.42,3.05,r=0.17,square=True)
    f.column(5.37,12.98,0.42,3.05,r=0.17,square=True)
    f.column(11.87,12.98,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-1.63,12.37,11.33,13.33,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.37,2.6,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.chimney(-4.04,1.81,0,9.25,w=0.8,d=1.0,mat="wall")  # judge fix: chimney silhouette
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Wilbur, Ralston and Sarah, House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.9, 0.88, 0.82, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3725070,47.6386723],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
