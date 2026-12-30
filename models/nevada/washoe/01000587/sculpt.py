#!/usr/bin/env python3
"""Bethel AME Church (01000587), 220 Bell St., Reno.
Evidence read/viewed: 1910 church enlarged 1941, 1,782sqft rectangular brick (running bond), gabled asphalt roof, cross at front gable peak, four Gothic pointed-arch stained-glass windows south, flat-roof enlarged vestibule with side entry, 7 concrete stairs, flattened-arch oculus, raised basement. Photo1 front gable+cross.
MATCH: REASSIGNED: top b02ed082 1401m2 merged modern building north rejected; chosen 1aada9f4 score37.4 dist2.6m area184m2 matches 1,782sqft=165m2 nomination area.
Frame: u at 13deg from east, u -8.5..8.5m, v -5.2..5.2m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82111685714287, 39.52603378571428), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Held pending independent judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="01000587"; NAME='Bethel AME Church'; GERS="1aada9f4-3edf-457b-b7e6-34c57eb04a79"
ANG=13; EAVE=5.2; TOTAL=8.6
U0,U1,V0,V1=-8.5,8.5,-5.2,5.2
WALL=[0.48, 0.24, 0.18, 1]; ROOF=[0.28, 0.26, 0.26, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-119.82111685714287,39.52603378571428)
FOOTPRINTS=[
 {'gersId': '1aada9f4-3edf-457b-b7e6-34c57eb04a79', 'version': 1, 'outline': [[-119.8211952, 39.5260724], [-119.8211691, 39.5259903], [-119.8211487, 39.5259942], [-119.8211448, 39.525982], [-119.8209702, 39.526015], [-119.821, 39.5261092], [-119.82119, 39.5260734], [-119.8211952, 39.5260724]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000076e84f768ef45dc003aa245756c34340173fd7088ef45dc0b14170a653c34340c9e946b38df45dc05e7127c753c34340f351eba28df45dc07024d06053c3434066ff97c68af45dc04c1aa37554c34340068195438bf45dc0f70fd88b57c34340587380608ef45dc0d425885f56c3434076e84f768ef45dc003aa245756c34340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.35)
    s.walls(U1-3.4,U1+1.6,-3.2,3.2,0,3.6)  # enlarged flat-roof vestibule, front (+u)
    s.box(U1-3.6,U1+1.8,-3.4,3.4,3.6,3.85,mat='roof')
    for t in (.18,.38,.58,.78): s.win(F,t,1.15,1.6,4.5,'gothic')
    for t in (.25,.5,.75): s.win(Bk,t,1.0,1.6,4.2,'gothic')
    s.win(Rt,.5,1.5,4.8,6.6,'gothic')
    for t in (.3,.5,.7): s.win(((U1+1.6,-3.2),(U1+1.6,3.2)),t,.9,1.2,3.0)
    s.win(((U1-1.0,3.2),(U1+1.6,3.2)),.5,1.3,.35,2.7,'door')
    s.box(U1+.9,U1+1.1,-.09,.09,8.2,9.6,mat='trim'); s.box(U1+.45,U1+1.55,-.09,.09,9.15,9.32,mat='trim')  # gable cross
    s.band(U0,U1,V0,V1,0,.55,mat='trim',off=.06)
    s.steps(((U1-1.0,3.2),(U1+1.6,3.2)),.5,w=1.8,top=.35,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.2m/total 8.6m from nomination form, photo proportion and Overture height None.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"pending independent judge; same-agent self-check only"}))
if __name__=="__main__":
    main()
