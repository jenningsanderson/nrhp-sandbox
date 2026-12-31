#!/usr/bin/env python3
"""Freeman, John A., House (80000768), Main and Freeman Sts., Snowflake.
Evidence: 1.5-story brick house, T plan 33x54ft, steep cross-gable shingled roof, corbelled chimneys at gables, two flush gabled wall dormers on front, two-level full-width front porch (4 turned posts, spindlework, balustrade), transomed door flanked 2/2 windows, side/rear porches + 1-story hip addition. Photo E/S viewed.
MATCH: score90 point-in-footprint area103.1 but 9.5x11.1m is smaller than 33x54ft T plan: footprint truncated to front block, rear wing not in footprint; modelled within footprint, too-small flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.5m at 0deg, v depth 11.1m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="80000768"; NAME="Freeman, John A., House"; GERS="ff3ece0f-0cc7-4b2d-9f38-6b0d5339e4f0"
ANG=0; EAVE=6.0; TOTAL=9.2; W=9.5; D=11.1
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.079278,34.5108771)
FOOTPRINTS=[{'gersId': 'ff3ece0f-0cc7-4b2d-9f38-6b0d5339e4f0', 'version': 2, 'outline': [[-110.0792264, 34.5108277], [-110.0792273, 34.5109271], [-110.0793296, 34.5109265], [-110.0793287, 34.5108271], [-110.0792264, 34.5108277]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b53e9b0b12855bc009b254cd62414140d39c610f12855bc0f091280f66414140b46675bc13855bc07214200a664141409708afb813855bc08c344cc862414140b53e9b0b12855bc009b254cd62414140",-110.079278,34.5108771)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: T-plan/cross-gable read within the truncated footprint -
    # front block with N-S ridge, intersecting E-W cross-gable rear wing,
    # 1-story hip addition; openings on local volume walls.
    s.walls(-1.0,W2,-D2,D2,0,EAVE)                          # front block
    s.roof_gable(-1.0,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-W2,-1.0,-2.8,2.8,0,5.2)                        # rear (cross) wing
    s.roof_gable(-W2,1.2,-2.8,2.8,5.2,TOTAL-0.5,axis='u',over=0.35)
    s.walls(-W2,-1.0,-D2,-2.8,0,3.2)                        # hip addition
    s.roof_hip(-W2,-1.0,-D2,-2.8,3.2,4.7,1.3,over=0.3)
    # east front: transomed door flanked by windows, upper windows
    s.win(Rt,0.5,1.2,0.2,2.9,'door')
    for t in (0.2,0.8): s.win(Rt,t,0.95,1.0,2.9); s.win(Rt,t,0.9,4.0,5.7)
    north=((-1.0,D2),(W2,D2)); south_main=((W2,-D2),(-1.0,-D2))
    for t in (0.3,0.7):
        s.win(north,t,0.9,1.0,2.9); s.win(north,t,0.9,4.0,5.7)
        s.win(south_main,t,0.9,4.0,5.7)  # above the hip addition
    s.win(((-1.0,2.8),(-W2,2.8)),0.5,0.9,1.0,2.9)
    s.win(((-W2,-2.8),(-W2,2.8)),0.5,0.95,1.0,2.9)   # cross-gable west end
    s.win(((-W2,-2.8),(-W2,2.8)),0.5,0.85,3.6,5.0)
    for t in (0.3,0.7): s.win(((-1.0,-D2),(-W2,-D2)),t,0.9,1.0,2.6)
    # two-level full-width front porch, stouter posts, lower deck
    s.box(W2,W2+1.7,-D2,D2,0,0.3,mat='trim')
    s.box(W2,W2+1.7,-D2,D2,3.15,3.4,mat='trim')
    s.box(W2,W2+1.7,-D2,D2,6.0,6.25,mat='roof')
    for v in (-D2+0.3,-1.8,1.8,D2-0.3): s.column(W2+1.5,v,0.3,6.0,0.17)
    s.rail(((W2+1.55,-D2),(W2+1.55,D2)),3.4,4.25,n=13)
    # flush gabled wall dormers on the east slope
    s.dormer(W2,-2.6,'E',5.4,w=1.2,h=1.7,depth=1.5)
    s.dormer(W2,2.6,'E',5.4,w=1.2,h=1.7,depth=1.5)
    # corbelled chimneys at the gable ends
    s.chimney(1.9,D2-0.7,8.2,10.0,0.8); s.chimney(1.9,-D2+0.7,8.2,10.0,0.8)
    s.chimney(-W2+0.7,0,7.0,9.3,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.2m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
