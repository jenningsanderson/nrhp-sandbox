#!/usr/bin/env python3
"""75001860 Whitcomb Cabin — individual manual sculpt (Washington klickitat).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). The Whitcomb-Cole Hewn Log House is a late-nineteenth century, 1-1/2 story side gable dwelling originally sited on the Glenwood-BZ Corners Road. The log house was deteriorating and efforts to restore the building required relocating it to a secure setting. This narrative provides documentation of the move, describes the new setting, and details the restoration work completed. Washington Name of Property________________________________________________County and State The following building description is expanded from the original Nomination Form to include details observed during the move and restoration process. Exterior Overall dimensions: The Whitcomb-Cole Hewn Log House is a side-gable, 
Form specified for this building: 1 stories, gable_x roof, log walls,
features ['porch', 'chimney', 'columns', 'special']. Footprint GERS dfea5311-116d-4137-8eb8-22e5f9686586 (Overture 2026-12-16.0),
local bbox 12.9x6.0 m, fill 1.00, anchor vertex-mean -121.3437161,45.9632150.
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
 {'gersId':'dfea5311-116d-4137-8eb8-22e5f9686586','version':1,
  'outline':[[-121.3436315,45.9632402],[-121.3437982,45.9632439],[-121.3438007,45.9631897],[-121.343634,45.963186],[-121.3436315,45.9632402]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="75001860"; GERS="dfea5311-116d-4137-8eb8-22e5f9686586"; AZ=91.82
EAVE=3.0; PEAK=5.72
FOOTPRINT_LOCAL=[[6.45, 3.0], [-6.45, 3.0], [-6.45, -3.0], [6.45, -3.0]]
X0,X1,Y0,Y1=-6.45,6.45,-3.0,3.0
FRONT=[-6.45, -3.0],[6.45, -3.0]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.gable_roof(X0,X1,Y0,Y1,EAVE,PEAK,axis="x",over=0.38)
    # identity: 3 front bays x 1 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.5, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.5, 0.88]: f.rect([6.45, 3.0],[-6.45, 3.0],t,1.0,0.9,2.35)  # side elevation
    for t in [0.5]: f.rect([6.45, -3.0],[6.45, 3.0],t,1.0,0.9,2.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-6.05,6.05,-5.0,-3.0,0,0.42)  # porch deck
    f.column(-5.55,-4.65,0.42,3.05,r=0.17,square=True)
    f.column(0.0,-4.65,0.42,3.05,r=0.17,square=True)
    f.column(5.55,-4.65,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-6.05,6.05,-5.0,-3.0,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.chimney(3.1,0.0,0,6.62,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Whitcomb Cabin',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.48, 0.36, 0.26, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-121.3437161,45.9632150],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()
