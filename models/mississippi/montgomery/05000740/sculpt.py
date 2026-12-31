#!/usr/bin/env python3
"""Immanuel Episcopal Church (05000740), 416 Summit St., Winona.
Evidence: 1909 Gothic Revival brick church, slate roof; rectangular N-S nave, steep gable, small E/W transepts, gabled chancel north (cruciform); square tower projecting west from SW corner with octagonal spire, lower brick/upper wood, pointed-arch double doors S+W flanked by sloped buttresses, paired pointed openings + quatrefoil panel above; south gable large stained-glass window flanked by 2 pointed, quatrefoil above, stickwork peak, cross finial; 5 pointed windows east, 4 west; transept tracery windows; 2 stickwork dormers per roof side. Text+Photos PDF read/viewed.
MATCH: ccbf079a score 90.0 point-in-footprint; cruciform outline 19.0x25.5 m matches nave+transepts; tower merged into west transept bump in ML outline, placed at SW corner per text/photos.
Frame: u width 11.4m at 180deg, v depth 25.5m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000740"; NAME="Immanuel Episcopal Church"; GERS="ccbf079a-1191-40f0-824a-4b1c165735aa"
ANG=180; EAVE=5.2; TOTAL=9.5; W=11.4; D=25.5
WALL=[0.42, 0.26, 0.22, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.2, 0.34, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-89.7338298,33.4828772)
FOOTPRINTS=[
 {'gersId': 'ccbf079a-1191-40f0-824a-4b1c165735aa', 'version': 4, 'outline': [[-89.733899, 33.4828646], [-89.7338983, 33.4827259], [-89.733775, 33.4827264], [-89.7337756, 33.4828583], [-89.73373, 33.4828585], [-89.7337303, 33.4829211], [-89.7337813, 33.482921], [-89.7337815, 33.4829568], [-89.7338592, 33.4829565], [-89.7338591, 33.4829364], [-89.7339342, 33.4829361], [-89.7339339, 33.4828645], [-89.733899, 33.4828646]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004be48233f86e56c0b4b2d881cebd4040c3459330f86e56c051b758f6c9bd4040d5e76a2bf66e56c039758afac9bd40409426ef2df66e56c0138dff4ccebd40400586ac6ef56e56c03d0cad4ecebd404065a5ee6ff56e56c03086cd5bd0bd4040a67ad745f66e56c09bc6f65ad0bd40403b3aae46f66e56c0beb04687d1bd404099f7938cf76e56c00072c284d1bd4040cf97288cf76e56c0240626dcd0bd40409e9a26c7f86e56c066c7a1d9d0bd40403f7be4c5f86e56c01ff30181cebd40404be48233f86e56c0b4b2d881cebd4040",-89.7338298,33.4828772)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (front/south gable at +v)
    s.walls(-5.7,5.7,-8.8,16.7,0,EAVE)
    s.roof_gable(-5.7,5.7,-8.8,16.7,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-8.6,8.6,-6.5,2.0,0,4.8)  # transepts (outline 19.0 wide incl. tower)
    s.roof_gable(-8.6,8.6,-6.5,2.0,4.8,8.2,axis='u',over=0.35)
    s.walls(-3.6,3.6,-12.5,-8.8,0,4.4)  # chancel north
    s.roof_gable(-3.6,3.6,-12.5,-8.8,4.4,7.4,axis='v',over=0.3)
    s.walls(4.4,8.8,12.2,16.7,0,6.7)  # SW tower lower brick, attached to nave
    s.walls(4.6,8.6,12.4,16.5,6.7,10.8,mat='trim')  # upper wood stage
    s.cone(6.6,14.45,3.0,10.8,16.4,seg=8)  # octagonal spire
    s.column(6.6,14.45,16.2,17.3,0.06,mat='trim'); s.box(6.25,6.95,14.4,14.5,16.85,16.98,mat='trim')  # cross
    # Openings/features
    FW=((-5.7,16.7),(5.7,16.7))
    s.win(FW,0.5,2.6,1.2,5.6,'gothic')
    s.win(FW,0.14,1.0,1.4,4.4,'gothic'); s.win(FW,0.86,1.0,1.4,4.4,'gothic')
    s.win(FW,0.5,1.1,6.6,8.2,'disc')
    for t in (0.16,0.34,0.52,0.70,0.88): s.win(((-5.7,-8.8),(-5.7,16.7)),t,1.0,1.3,4.3,'gothic')
    for t in (0.2,0.42,0.64,0.86): s.win(((5.7,16.7),(5.7,-8.8)),t,1.0,1.3,4.3,'gothic')
    s.win(((-8.6,-6.5),(-8.6,2.0)),0.5,2.2,1.2,4.6,'gothic')
    s.win(((8.6,2.0),(8.6,-6.5)),0.5,2.2,1.2,4.6,'gothic')
    s.win(((4.4,16.7),(8.8,16.7)),0.5,1.7,0.1,3.0,'door')
    s.win(((8.8,16.7),(8.8,12.2)),0.5,1.7,0.1,3.0,'door')
    for seg in (((4.6,16.5),(8.6,16.5)),((8.6,16.5),(8.6,12.4))):
        for t in (0.32,0.5,0.68): s.win(seg,t,0.55,3.6,5.2,'gothic')
        s.win(seg,0.38,0.8,7.2,9.6,'gothic'); s.win(seg,0.62,0.8,7.2,9.6,'gothic')
        s.win(seg,0.5,0.9,9.9,10.7,'disc')
    # Features/materials (stage-5)
    s.band(4.4,8.8,12.2,16.7,6.35,6.7,mat='roof')  # tower stage band brick/wood
    s.band(4.6,8.6,12.4,16.5,10.45,10.8,mat='trim')
    for (a,b,c,dd) in ((4.2,5.1,16.7,17.6),(8.1,9.0,16.7,17.6),(8.8,9.7,12.0,12.9),(8.8,9.7,16.0,16.9)):
        s.box(a,b,c,dd,0,1.8,mat='wall'); s.box(a+0.18,b-0.18,c+0.18,dd-0.18,1.8,3.6,mat='wall')  # sloped buttresses
    for u in (-3.2,3.2):
        s.dormer(u,8.5,'S',5.6,1.0,1.3,1.2); s.dormer(u,-3.5,'N',5.6,1.0,1.3,1.2)
    s.column(0,16.7,9.4,10.6,0.05,mat='trim')  # cross finial post
    s.steps(((4.4,16.7),(8.8,16.7)),0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 9.5m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
