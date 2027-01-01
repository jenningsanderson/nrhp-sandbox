#!/usr/bin/env python3
"""Norman County Courthouse (83000923), 16 E.3rd Ave., Ada.
Evidence: 1904 Romanesque red-brick courthouse (Omeyer and Thori): central tower with pyramid roof, gabled clock dormers and arcaded brickwork, slightly projecting entrance pavilion with parapeted gable, name plate, large arched window, four smaller windows behind a colonnade and entrance flanked by short columns, foliated carved stone, pyramid roofs with gabled dormers at the four corners, paired relief archways below roofline, second-story double-hung sash with transoms, first-story paired windows with arched transoms. Nomination photo looking south viewed.
MATCH: Top candidate, exact name 'Norman County Courthouse'; main block 30.0x19.2m in frame plus stepped rear (south) annex in footprint, modelled as a lower rear block. Sheriff's Office candidate to the south rejected (different named building). Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 10deg from east, bounds u -18.9..11.1, v -10.9..19.9 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000923"; NAME="Norman County Courthouse"; GERS="39d91321-b0eb-4a61-9a0a-5b2fb41cb9eb"
ANG=10; EAVE=8.5; TOTAL=19.0; U0,U1,V0,V1=-18.9,11.1,-10.9,19.9
WALL=[0.48, 0.22, 0.16, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.75, 0.68, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-96.5133885,47.2983762)
FOOTPRINTS=[
 {'gersId': '39d91321-b0eb-4a61-9a0a-5b2fb41cb9eb', 'version': 2, 'outline': [[-96.5132896, 47.2985698], [-96.5136808, 47.2985234], [-96.5136394, 47.2983628], [-96.5134818, 47.2983815], [-96.5134527, 47.2982687], [-96.5133979, 47.2982752], [-96.5133719, 47.2982783], [-96.5133561, 47.2982964], [-96.5133614, 47.2983169], [-96.5133262, 47.298321], [-96.5133313, 47.2983411], [-96.5132957, 47.2983453], [-96.5133079, 47.2983925], [-96.5132458, 47.2983999], [-96.5132896, 47.2985698]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000001f589fbcd92058c06149038937a6474052256f25e02058c09d0bc80336a64740f93bca77df2058c0e72b92c030a64740d685c4e2dc2058c09f1d705d31a64740bfa2b668dc2058c0d1f533ab2da647407295dd82db2058c09b9abae12da64740dd4bd015db2058c0a1cdbbfb2da64740ef2c8bd3da2058c0dc4191932ea64740d701c6e9da2058c00cac883f2fa64740844b2256da2058c0e25aed612fa64740d860866bda2058c0bec6890a30a647405b2b35d6d92058c02935c52d30a64740d2d16009da2058c0936fb6b931a64740cd73e904d92058c099d0c9f731a647401f589fbcd92058c06149038937a64740",-96.5133885,47.2983762)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-18.9,11.1,0.7,19.9,0,8.5)
    s.roof_hip(-18.9,11.1,0.7,19.9,8.5,12.0,7.0,over=0.35)
    s.walls(-6.8,6.3,-10.9,0.7,0,6.0)  # stepped rear annex in footprint, simplified
    s.roof_hip(-6.8,6.3,-10.9,0.7,6.0,7.4,4.0,over=0.25)
    s.walls(-6.4,-1.4,7.0,12.0,0,15.0)  # central tower
    s.pyramid(-3.9,9.5,2.9,2.9,15.0,19.0)
    for cu,cv in ((-17.2,18.2),(9.4,18.2),(-17.2,2.4),(9.4,2.4)):
        s.walls(cu-1.7,cu+1.7,cv-1.7,cv+1.7,0,10.3)
        s.pyramid(cu,cv,2.0,2.0,10.3,13.8)
    s.walls(-7.1,-0.7,18.6,20.25,0,10.0)  # entrance pavilion, slight projection
    s.roof_gable(-7.1,-0.7,18.6,20.25,10.0,12.6,axis='v',over=0.15)

    NF=((-18.9,19.9),(11.1,19.9)); SF=((11.1,0.7),(-18.9,0.7))
    WF=((-18.9,19.9),(-18.9,0.7)); EF=((11.1,0.7),(11.1,19.9))
    for t in (0.08,0.17,0.26,0.74,0.83,0.92):
        s.win(NF,t,1.25,1.2,3.9,'arch'); s.win(NF,t,1.15,5.0,7.6)
    PF=((-7.1,20.25),(-0.7,20.25))
    s.win(PF,0.5,2.6,5.2,8.6,'arch')
    for t in (0.32,0.44,0.56,0.68): s.win(PF,t,0.55,3.6,4.9)
    s.win(PF,0.5,2.2,0.15,3.2,'door')
    for seg in (WF,EF):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.15,1.2,3.9,'arch'); s.win(seg,t,1.05,5.0,7.6)
    for t in (0.15,0.35,0.65,0.85):
        s.win(SF,t,1.1,5.0,7.6)
    TF=((-6.4,12.0),(-1.4,12.0)); s.win(TF,0.5,1.5,12.6,14.4,'disc')  # clock
    s.win(TF,0.5,1.2,9.8,12.2,'arch')

    s.band(-18.9,11.1,0.7,19.9,7.9,8.5,mat='trim',off=0.12)  # relief archway band
    s.band(-18.9,11.1,0.7,19.9,4.35,4.65,mat='trim',off=0.08)
    s.box(-6.6,-1.2,20.25,20.4,9.0,9.55,mat='accent')  # name plate, lettering not modelled
    for u in (-6.55,-1.25): s.column(u,20.45,0,3.4,0.28,mat='trim')
    for cu,cv in ((-17.2,18.2),(9.4,18.2),(-17.2,2.4),(9.4,2.4)):
        s.dormer(cu,cv+1.9,'N',10.6,w=0.9,h=1.2,depth=0.7)
    s.dormer(-3.9,12.35,'N',15.4,w=1.1,h=1.5,depth=0.8)  # tower clock dormer
    s.steps(((-7.1,20.25),(-0.7,20.25)),0.5,w=3.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 19.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
