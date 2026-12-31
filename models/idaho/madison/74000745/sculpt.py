#!/usr/bin/env python3
"""Rexburg Stake Tabernacle (74000745), 25 N. Center St., Rexburg, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Italianate stone tabernacle, two square towers flanking three-arched entrance, each tower three tall narrow round-arched windows per face, flat-pitched tower roofs wide eaves finials, baroque entry silhouette, round arches/windows over entry, local stone. Photo front three-quarter.
MATCH: Chosen top candidate ac81f0b9 named 'Tabernacle / Civic Center' (859.3 m2, point-in-footprint, 0.0 m) at 25 N Center St - identity verified by name. Outline is tabernacle + civic-center addition; historic stone tabernacle modelled in the east/front portion (26.8 m front, twin towers flanking three-arched entry kept), addition envelope west left empty. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `ac81f0b9-5b5c-47ff-b638-7c49369fd86b` v2, score 90.0, dist 0.0 m, area 859.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-111.784313856, 43.827415681), never the NRHP point.
Frame: u width 26.8m at -90deg, v depth 22.0m, front facade at +v; model centre offset OU=-0.2 OV=2.5 within footprint envelope.
Anchor = footprint ring vertex-mean (-111.784313856, 43.827415681), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000745"; NAME="Rexburg Stake Tabernacle"; GERS="ac81f0b9-5b5c-47ff-b638-7c49369fd86b"
ANG=-90; EAVE=7.8; TOTAL=12.6; W=26.8; D=22.0
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-111.784313856,43.827415681)
FOOTPRINTS=[
 {'gersId': 'ac81f0b9-5b5c-47ff-b638-7c49369fd86b', 'version': 2, 'outline': [[-111.7845169, 43.8274806], [-111.7846722, 43.8274803], [-111.7846717, 43.8272964], [-111.7842129, 43.8272971], [-111.7842129, 43.8273117], [-111.784146, 43.8273118], [-111.7841461, 43.8273539], [-111.7842178, 43.8273538], [-111.7842179, 43.8274142], [-111.7841523, 43.8274143], [-111.7841524, 43.827452], [-111.7842168, 43.827452], [-111.7842169, 43.8274779], [-111.7843758, 43.8274777], [-111.784376, 43.8275387], [-111.7845171, 43.8275385], [-111.7845169, 43.8274806]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000322a5f8635f25bc0888961e2eae945402545bf1138f25bc0c94adddfeae945403166a60f38f25bc09d0c33d9e4e945407ca64d8b30f25bc0af4912dfe4e945407ca64d8b30f25bc0918c8b59e5e945408352b4722ff25bc0254c625ae5e945404db21f732ff25bc0e95b8bbbe6e945403afcda9f30f25bc0549cb4bae6e94540055c46a030f25bc07d9f60b5e8e9454053e5208d2ff25bc0125f37b6e8e945401d458c8d2ff25bc0418177f2e9e94540523ea99b30f25bc0418177f2e9e945401d9e149c30f25bc0d554bbcbeae9454087318e3633f25bc0acd50dcaeae945401bf1643733f25bc05156c2c9ece94540c7e9358735f25bc028d714c8ece94540322a5f8635f25bc0888961e2eae94540",-111.784313856,43.827415681)
T,_th=uv_transform(ANG)
OU=-0.2; OV=2.5  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: towers taller/narrower over lower main roof (no hip slab),
    # enlarged entry arches + round windows, dark glazing, sides regular.
    s.walls(-9.6,9.6,-5.0,D2,0,EAVE)
    s.roof_gable(-9.6,9.6,-5.0,D2,EAVE,TOTAL-3.0,axis='v',over=0.4)
    for u in (-7.6,7.6):
        s.walls(u-1.7,u+1.7,D2-3.4,D2,0,TOTAL-0.85)  # square towers, raised
        s.box(u-2.15,u+2.15,D2-3.85,D2+0.45,TOTAL-1.05,TOTAL-0.78,mat='trim')
        s.pyramid(u,D2-1.7,2.1,2.1,TOTAL-0.78,TOTAL-0.05)  # flat-pitched roof
        s.cone(u,D2-1.7,0.2,TOTAL-0.1,TOTAL+0.55,mat='trim')  # finial
        seg=((u-1.7,D2),(u+1.7,D2))
        for t in (0.25,0.5,0.75):
            s.win(seg,t,0.68,7.3,10.7,'arch',mat='roof')
            s.win(seg,t,0.72,3.2,6.1,'arch',mat='roof')
            s.win(seg,t,0.68,0.9,2.6,'arch',mat='roof')
        side=((u+1.7,D2),(u+1.7,D2-3.4)) if u>0 else ((u-1.7,D2-3.4),(u-1.7,D2))
        for t in (0.25,0.5,0.75):
            s.win(side,t,0.68,7.3,10.7,'arch',mat='roof'); s.win(side,t,0.68,3.2,6.1,'arch',mat='roof')
    fr=((-9.6,D2),(9.6,D2))
    for t in (0.35,0.5,0.65): s.win(fr,t,1.75,0.5,4.3,'arch',mat='roof')  # three arches
    for t in (0.35,0.5,0.65):
        s.win(((-9.6,D2+0.12),(9.6,D2+0.12)),t,1.35,5.15,6.5,'disc',mat='roof')
    s.box(-3.6,3.6,D2,D2+0.4,EAVE-1.15,EAVE+0.3,mat='wall')  # baroque gable base
    s.box(-2.7,2.7,D2,D2+0.48,EAVE+0.3,EAVE+0.95,mat='wall')
    s.box(-1.5,1.5,D2,D2+0.52,EAVE+0.95,EAVE+1.5,mat='trim')
    s.win(((-1.5,D2+0.55),(1.5,D2+0.55)),0.5,0.85,EAVE+0.55,EAVE+1.4,'disc',mat='roof')
    s.cone(0,D2+0.28,0.24,EAVE+1.45,EAVE+2.2,mat='trim')
    s.steps(fr,0.5,w=5.2,top=0.5,n=5)
    for seg in (((-9.6,-5.0),(-9.6,D2)),((9.6,D2),(9.6,-5.0))):
        for t in (0.16,0.38,0.6,0.82): s.win(seg,t,1.05,2.1,5.6,'arch',mat='roof')
    for t in (0.3,0.5,0.7): s.win(((9.6,-5.0),(-9.6,-5.0)),t,1.05,2.1,5.6,'arch',mat='roof')
    s.band(-9.6,9.6,-5.0,D2,0,0.8,mat='accent',off=0.07)
    s.band(-9.6,9.6,-5.0,D2,EAVE-0.45,EAVE-0.1,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 12.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
