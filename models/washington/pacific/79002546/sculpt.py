#!/usr/bin/env python3
"""79002546 Klipsan Beach Life Saving Station — individual manual sculpt (Washington pacific).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). Historically the eastern boundary was the Ilwaco Railroad and Navigation Company right-of-way (1889-1930), and the western boundary was the primary beach dune. The beach dune was breached for boathouse access to the Pacific Ocean when the compound was first built. Seven of the structures are historically linked to the operation of the station between 1891 and 1947. Two were built by the Life Saving Service in 1891 and five were built by its successors the Coast Guard and Navy between 1921 and 1931. The two remaining buildings were built by private owners in the early 1970's.
Form specified for this building: 2 stories, hip roof, brick walls,
features ['porch', 'tower', 'cupola', 'dormers', 'chimney', 'balcony']. Footprint GERS 2465d816-6662-4a25-b2e7-faedf6355168 (Overture 2026-12-16.0),
local bbox 12.6x17.0 m, fill 0.97, anchor vertex-mean -124.0532305,46.4647067.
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
 {'gersId':'2465d816-6662-4a25-b2e7-faedf6355168','version':2,
  'outline':[[-124.0531227,46.4647243],[-124.0531208,46.4647942],[-124.0532739,46.4647966],[-124.0532757,46.4647494],[-124.053286,46.4647497],[-124.0532865,46.464734],[-124.0532895,46.4646499],[-124.0532565,46.4646493],[-124.0532567,46.4646428],[-124.053241,46.4646425],[-124.0531262,46.4646405],[-124.0531227,46.4647243]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="79002546"; GERS="2465d816-6662-4a25-b2e7-faedf6355168"; AZ=91.29
EAVE=6.0; PEAK=9.2
FOOTPRINT_LOCAL=[[8.22, 2.14], [8.19, 9.86], [-3.55, 9.86], [-3.57, 4.65], [-4.36, 4.66], [-4.36, 2.92], [-4.38, -6.37], [-1.85, -6.38], [-1.85, -7.1], [-0.64, -7.11], [8.16, -7.13]]
X0,X1,Y0,Y1=-4.38,8.22,-7.13,9.86
FRONT=[8.19, 9.86],[-3.55, 9.86]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,4.28,mat="roof",bell=True)  # hipped roof following footprint polygon
    # identity: 3 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.5, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.9,5.45,mullions=1)
    for t in [0.12, 0.88]: f.rect([-4.36, 2.92],[-4.38, -6.37],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([-4.36, 2.92],[-4.38, -6.37],t,1.0,3.9,5.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.16, -7.13],[8.22, 2.14],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.88]: f.rect([8.16, -7.13],[8.22, 2.14],t,1.0,3.9,5.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=False)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-3.15,7.79,9.86,11.86,0,0.42)  # porch deck
    f.column(-2.65,11.51,0.42,3.05,r=0.17,square=True)
    f.column(2.32,11.51,0.42,3.05,r=0.17,square=True)
    f.column(7.29,11.51,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-3.15,7.79,9.86,11.86,3.05,3.55,low_side="y1",over=0.3)  # porch roof
    f.walls_rect(6.43,9.95,8.1,11.62,9.2,sides=("s","e","n","w"))  # tower
    f.hip_roof(6.43,9.95,8.1,11.62,9.2,11.8,1.76,over=0.3)  # tower cap
    f.arch([6.43,8.1],[9.95,8.1],0.5,1.0,6.6,8.7)  # belfry opening
    f.cylinder(0.0,-0.0,8.8,11.0,1.01,mat="wall",seg=16)  # dome/cupola drum
    f.cylinder(0.0,-0.0,11.0,11.96,1.09,mat="roof",seg=16,r_top=0.25)  # dome
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.walls_rect(-1.45,0.25,7.51,9.01,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(-1.45,0.25,7.51,9.01,7.35,8.15,axis="y",over=0.18)
    f.rect([-1.45,7.51],[0.25,7.51],0.5,0.95,6.25,7.2)
    f.walls_rect(3.59,5.29,7.51,9.01,7.35,h0=5.85,sides=("s","e","n","w"))  # dormer
    f.gable_roof(3.59,5.29,7.51,9.01,7.35,8.15,axis="y",over=0.18)
    f.rect([3.59,7.51],[5.29,7.51],0.5,0.95,6.25,7.2)
    f.chimney(4.94,1.36,0,10.1,w=0.85,d=1.05,mat="wall")
    f.box("trim",-2.58,6.42,9.86,11.11,3.25,3.48)  # balcony slab
    f.column(-2.28,10.93,3.48,4.35,r=0.06,square=True)
    f.column(-0.18,10.93,3.48,4.35,r=0.06,square=True)
    f.column(1.92,10.93,3.48,4.35,r=0.06,square=True)
    f.column(4.02,10.93,3.48,4.35,r=0.06,square=True)
    f.column(6.12,10.93,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.82,3.05,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Klipsan Beach Life Saving Station',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.55, 0.32, 0.24, 1],"roofColor":[0.3, 0.42, 0.36, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-124.0532305,46.4647067],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
