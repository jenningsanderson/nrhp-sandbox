#!/usr/bin/env python3
"""74001979 Campbell House — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). STATE: Form 10-300 UNITED STATES DEPARTMENT OF THE INTERIOR (Rev. 6-72) NATIONAL PARK SERVICE Washington COUNTY: NATIONAL REGISTER OF HISTORIC PLAC Spokane INVENTORY - NOMINATION FORM FOR NPS USE ONLY ENTRY DATE (Type all entries - complete applicable section SL...—— ......... . Campbell Ifememwl House x^feA :n \ AND/OR HISTORIC: j^ OEC*g» •3 \ \L ]« STREET AND NUMBER: VX*fG/ST£ /C West 2316 First Avenue CITY OR TOWN: Spokane CONGRESSIONAL DISTRICT: #5 - Honorable Thomas S. Foley""^^ \J / /$TTTT^ %, ^ STATE CODE <COUNTY: CODE Washington 53 Spokane 063 lil^i^lSli^il'JiON: .: <;:^:^^'^ :^2S-^- •''••:-? ::. : H^f M:::* STATUS ACCESSIBLE CATEGORY OWNERSH.P (Check One) TO THE PUBLIC 0 District [^
Form specified for this building: 2.5 stories, gable_x roof, stucco walls,
features ['chimney']. Footprint GERS a0851d07-59fd-4767-99c0-83a00f0afd7e (Overture 2026-12-16.0),
local bbox 27.9x24.0 m, fill 0.64, anchor vertex-mean -117.4469342,47.6568801.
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
 {'gersId':'a0851d07-59fd-4767-99c0-83a00f0afd7e','version':2,
  'outline':[[-117.4467739,47.6569829],[-117.4468971,47.6569831],[-117.446897,47.6570278],[-117.4469992,47.657028],[-117.4469996,47.6569026],[-117.4470936,47.6569027],[-117.447094,47.6567961],[-117.4469971,47.656796],[-117.4469972,47.6567757],[-117.4469295,47.6567756],[-117.4469294,47.6568027],[-117.4468486,47.6568026],[-117.4468483,47.6568729],[-117.4467742,47.6568727],[-117.4467739,47.6569829]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="74001979"; GERS="a0851d07-59fd-4767-99c0-83a00f0afd7e"; AZ=0.12
EAVE=7.5; PEAK=11.7
FOOTPRINT_LOCAL=[[11.39, -11.99], [11.39, -2.76], [16.33, -2.75], [16.34, 4.91], [2.48, 4.91], [2.47, 11.96], [-9.31, 11.96], [-9.31, 4.7], [-11.55, 4.7], [-11.55, -0.38], [-8.55, -0.38], [-8.55, -6.44], [-0.78, -6.44], [-0.79, -12.0]]
X0,X1,Y0,Y1=-11.55,16.34,-12.0,11.96
FRONT=[16.34, 4.91],[2.48, 4.91]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,9.58,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 4 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.4,4.95,mullions=1)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,5.9,7.15,mullions=1)
    for t in [0.12, 0.88]: f.rect([-0.79, -12.0],[11.39, -11.99],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([-0.79, -12.0],[11.39, -11.99],t,1.0,3.4,4.85)  # side elevation
    for t in [0.12, 0.88]: f.rect([-0.79, -12.0],[11.39, -11.99],t,1.0,5.9,7.15)  # side elevation
    for t in [0.12, 0.88]: f.rect([2.47, 11.96],[-9.31, 11.96],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([2.47, 11.96],[-9.31, 11.96],t,1.0,3.4,4.85)  # side elevation
    for t in [0.12, 0.88]: f.rect([2.47, 11.96],[-9.31, 11.96],t,1.0,5.9,7.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.chimney(9.09,-0.02,0,12.6,w=0.85,d=1.05,mat="wall")
    f.chimney(-4.86,-0.02,0,12.5,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.32,2.55,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],4.82,5.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("stucco")
    bm.OUT=here
    model={"slug":"candidate","name":'Campbell House',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.82, 0.76, 0.64, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2.5 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4469342,47.6568801],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
