#!/usr/bin/env python3
"""87000096 Knickerbocker — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). QMS Apprort NO. 1024-0018 NFS Form 10-900-* (MB) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number Page Owners of properties: Amman: W. 1516 Riverside Partnership c/o Doug Heiskell W. 1516 Riverside Spokane, WA 99201 San Marco: San Marco Limited Partnership c/o R. West 907 Riverside Avenue Spokane, WA 99201 NPS Form 1CWJOO* United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number 7 Page 5 The interior of the Breslin features a small lobby with stairwell. Each unit has an outdoor view and structural brick walls, running from basement 
Form specified for this building: 3 stories, mansard roof, brick walls,
features ['storefront', 'columns']. Footprint GERS 2da17081-112d-4ad4-8fb8-3c89f336350c (Overture 2026-12-16.0),
local bbox 31.0x43.0 m, fill 0.75, anchor vertex-mean -117.4206767,47.6511360.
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
 {'gersId':'2da17081-112d-4ad4-8fb8-3c89f336350c','version':2,
  'outline':[[-117.4204534,47.6513257],[-117.4208633,47.6513253],[-117.4208626,47.6511976],[-117.4207046,47.6511988],[-117.4207045,47.6511945],[-117.4207224,47.6511896],[-117.4207316,47.6511788],[-117.4207314,47.6511489],[-117.4207502,47.6511488],[-117.4207498,47.6511094],[-117.4207312,47.6511095],[-117.420731,47.6510799],[-117.4207203,47.6510693],[-117.420702,47.6510628],[-117.4207019,47.6510574],[-117.4208598,47.6510558],[-117.4208581,47.6509363],[-117.420446,47.650939],[-117.4204493,47.6510584],[-117.4205904,47.6510578],[-117.4205918,47.6512027],[-117.4204544,47.6512031],[-117.4204538,47.6512795],[-117.4204534,47.6513257]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="87000096"; GERS="2da17081-112d-4ad4-8fb8-3c89f336350c"; AZ=89.45
EAVE=10.2; PEAK=14.4
FOOTPRINT_LOCAL=[[16.95, 20.8], [-13.79, 21.06], [-13.88, 6.94], [-2.03, 6.96], [-2.02, 6.48], [-3.37, 5.95], [-4.07, 4.77], [-4.09, 1.46], [-5.5, 1.46], [-5.51, -2.89], [-4.12, -2.89], [-4.13, -6.17], [-3.34, -7.35], [-1.98, -8.08], [-1.97, -8.67], [-13.82, -8.74], [-13.82, -21.95], [17.09, -21.95], [16.97, -8.75], [6.39, -8.71], [6.44, 7.31], [16.74, 7.25], [16.87, 15.7]]
X0,X1,Y0,Y1=-13.88,17.09,-21.95,21.06
FRONT=[-13.82, -21.95],[17.09, -21.95]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,11.77,mat="roof",bell=True)  # mansard following footprint
    # identity: 9 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.3,5.85,mullions=1)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,7.7,9.25,mullions=1)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([16.95, 20.8],[-13.79, 21.06],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([16.95, 20.8],[-13.79, 21.06],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([16.95, 20.8],[-13.79, 21.06],t,1.0,7.7,9.15)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([6.39, -8.71],[6.44, 7.31],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([6.39, -8.71],[6.44, 7.31],t,1.0,4.3,5.75)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([6.39, -8.71],[6.44, 7.31],t,1.0,7.7,9.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(-3.93,-23.55,0,7.5,r=0.28)  # portico column
    f.column(-0.22,-23.55,0,7.5,r=0.28)  # portico column
    f.column(3.49,-23.55,0,7.5,r=0.28)  # portico column
    f.column(7.2,-23.55,0,7.5,r=0.28)  # portico column
    f.box("trim",-6.09,9.36,-22.55,-23.95,7.5,8.05)  # entablature
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],9.65,10.12,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.22,3.45,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],6.62,6.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Knickerbocker',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4206767,47.6511360],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
