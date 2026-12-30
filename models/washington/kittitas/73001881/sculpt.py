#!/usr/bin/env python3
"""73001881 Northwestern Improvement Company Store — individual manual sculpt (Washington kittitas).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). . (If known) PHYSICAL APPEARANCE \ The Northwest Improvement Company Store was built in 1889 and is one of the few commercial buildings remaining in Washington from this time. It is in excellent con- dition as it has been in continuous use since being con- structed as a general store by the Northern Pacific Rail- road. It is approximately 284 feet long on the west side, 88 feet wide on the store front (south) and 52 feet wide on the north where the warehouse is combined under the same roof. There are two front entrances, a side entrance and exit, and a rear exit.\ Walls are 12" -15" thick and form the bearing walls for the roof structure. ^The general store portion (southend) con- tains the 
Form specified for this building: 2 stories, flat roof, brick walls,
features ['balcony', 'storefront', 'arch', 'columns']. Footprint GERS fe0147f2-23fd-417d-a7b6-5a1487496580 (Overture 2026-12-16.0),
local bbox 64.4x56.6 m, fill 0.56, anchor vertex-mean -120.9929083,47.2236797.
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
 {'gersId':'fe0147f2-23fd-417d-a7b6-5a1487496580','version':2,
  'outline':[[-120.99269,47.2238452],[-120.992792,47.2238051],[-120.9928055,47.2237998],[-120.9926074,47.2235676],[-120.9927763,47.2235011],[-120.9930888,47.2238672],[-120.9931899,47.2238274],[-120.993236,47.2238814],[-120.9933649,47.2238306],[-120.9933189,47.2237767],[-120.9931701,47.2236024],[-120.9932158,47.2235844],[-120.9931854,47.2235487],[-120.9931397,47.2235667],[-120.992938,47.2233304],[-120.9927079,47.2234209],[-120.9923344,47.2235679],[-120.9924028,47.2236481],[-120.9925569,47.2238286],[-120.9926459,47.2237935],[-120.99269,47.2238452]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="73001881"; GERS="fe0147f2-23fd-417d-a7b6-5a1487496580"; AZ=149.72
EAVE=6.0; PEAK=6.5
FOOTPRINT_LOCAL=[[-7.48, 23.48], [-7.54, 14.58], [-7.55, 13.41], [22.17, 13.4], [22.08, -1.33], [-24.78, -1.33], [-24.83, -10.15], [-31.75, -10.15], [-31.81, -21.4], [-24.91, -21.4], [-2.6, -21.4], [-2.62, -25.39], [1.94, -25.39], [1.97, -21.4], [32.21, -21.4], [32.34, -1.34], [32.55, 31.24], [22.28, 31.25], [-0.82, 31.24], [-0.86, 23.48]]
X0,X1,Y0,Y1=-31.81,32.55,-25.39,31.25
FRONT=[22.08, -1.33],[-24.78, -1.33]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 13 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,2.2,0.25,3.0,mullions=2)  # storefront
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([32.34, -1.34],[32.55, 31.24],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([32.34, -1.34],[32.55, 31.24],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([1.97, -21.4],[32.21, -21.4],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]: f.rect([1.97, -21.4],[32.21, -21.4],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(7.08,-2.93,0,6.0,r=0.28)  # portico column
    f.column(1.46,-2.93,0,6.0,r=0.28)  # portico column
    f.column(-4.16,-2.93,0,6.0,r=0.28)  # portico column
    f.column(-9.78,-2.93,0,6.0,r=0.28)  # portico column
    f.box("trim",-13.07,10.36,-1.93,-3.33,6.0,6.55)  # entablature
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],5.45,5.92,"trim",0.13)  # cornice
    f.box("trim",-4.13,4.87,-2.58,-1.33,3.25,3.48)  # balcony slab
    f.column(-3.83,-2.4,3.48,4.35,r=0.06,square=True)
    f.column(-1.73,-2.4,3.48,4.35,r=0.06,square=True)
    f.column(0.37,-2.4,3.48,4.35,r=0.06,square=True)
    f.column(2.47,-2.4,3.48,4.35,r=0.06,square=True)
    f.column(4.57,-2.4,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.strip(FRONT[0],FRONT[1],3.05,3.55,"accent",0.16)  # storefront sign band
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Northwestern Improvement Company Store',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-120.9929083,47.2236797],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
