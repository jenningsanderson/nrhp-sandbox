#!/usr/bin/env python3
"""Lampton--Thompson--Bourne House (98001335), 423 Church St., Columbia.
Evidence: Queen Anne/Colonial Revival 1-story weatherboard house, gable-on-hip roof steep hip belcast eaves truncated by metal balustrade with ball finials, irregular massing, continuous brick foundation; south facade 3 bays: left projecting hip-roofed bay window, central entry porch projecting from front gable, eastern clipped-corner bay under wrap porch across south + part east (shallow hipped roof, tripled round Ionic columns on paneled bases at entry, turned-spindle balustrade, cutwork brackets); front gable Palladian window in arched recess, sawtooth shingle facing, round-arch center window; entry door bevelled lights + leaded sidelights; 1/1 windows; east/west 4 bays + gabled dormers, projecting bays, chimneys; rear ell + enclosed porch. Text+Photos PDF read/viewed.
MATCH: Top candidate 9faa7c01 (53 m2) rejected as fragment/porch; 8866b202 (343 m2, 17.1x22.6 m, h5.40, 12.3 m) is house-size footprint at 423 Church St incl. wrap porch/rear ell. Anchor unverified.
Frame: u width 16m at 180deg, v depth 13m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001335"; NAME="Lampton--Thompson--Bourne House"; GERS="8866b202-d00c-458a-9e3b-ccd2489ef1b9"
ANG=180; EAVE=5.2; TOTAL=8.6; W=16; D=13
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.2, 0.26, 0.28, 1]; TEXTURE="weatherboard"
ANCHOR=(-89.8308403,31.2537649)
FOOTPRINTS=[
 {'gersId': '8866b202-d00c-458a-9e3b-ccd2489ef1b9', 'version': 2, 'outline': [[-89.8307386, 31.2538536], [-89.8308883, 31.2538468], [-89.8308849, 31.253792], [-89.8309063, 31.253791], [-89.8308975, 31.2536492], [-89.8307264, 31.253657], [-89.8307386, 31.2538536]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000097a13bd22a7556c0ccf8ad8cfc403f4042c81e462d7556c0bb31981afc403f40600fdc372d7556c087fc3383f8403f4095229e912d7556c0e6046d72f8403f400135b56c2d7556c015a86a27ef403f4020fb0f9f2a7556c0c76647aaef403f4097a13bd22a7556c0ccf8ad8cfc403f40",-89.8308403,31.2537649)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (south front at +v)
    s.walls(-W2,W2,-D2,D2-2.4,0.5,EAVE)
    s.roof_hip(-W2,W2,-D2,D2-2.4,EAVE,TOTAL,inset=5.2,over=0.65)
    s.walls(-2.5,2.5,-D2-6.5,-D2,0.5,4.4)  # rear ell
    s.roof_gable(-2.5,2.5,-D2-6.5,-D2,4.4,6.6,axis='v',over=0.4)
    s.walls(3.8,7.6,D2-2.4,D2+0.4,0.5,4.6)  # left projecting bay (u+ = west)
    s.roof_hip(3.8,7.6,D2-2.4,D2+0.4,4.6,6.2,inset=1.6,over=0.35)
    # Openings/features
    FW=((-W2,D2-2.4),(W2,D2-2.4))
    s.win(FW,0.5,1.7,0.6,3.6,'door')
    for t in (0.12,0.3,0.7,0.88): s.win(FW,t,1.15,1.3,4.2)
    s.win(((3.8,D2+0.4),(7.6,D2+0.4)),0.5,1.6,1.3,4.2)  # projecting hip bay, south left
    s.win(((7.6,D2+0.4),(7.6,D2-2.4)),0.5,1.2,1.3,4.2)
    s.prism([(-8.0,D2-2.4),(-4.6,D2-2.4),(-4.6,D2+0.1),(-5.6,D2+0.9),(-8.0,D2+0.9)],0.5,4.4,mat='wall')  # clipped-corner bay
    s.win(((-8.0,D2+0.9),(-5.6,D2+0.9)),0.5,1.5,1.3,4.0)
    s.win(((-5.6,D2+0.9),(-4.6,D2+0.1)),0.5,1.0,1.3,4.0)
    for seg in (Lf,Rt):
        for t in (0.16,0.38,0.6,0.82): s.win(seg,t,1.1,1.3,4.2)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.1,1.3,4.2)
    # Features/materials (stage-5)
    s.box(-W2-0.1,3.8,D2-2.4,D2+0.5,0.35,0.55,mat='trim')  # wrap porch deck
    s.roof_hip(-W2-0.3,4.0,D2-2.7,D2+0.8,4.15,5.0,inset=3.4,over=0.3)
    for u in (-7.6,-4.9,3.5): s.column(u,D2+0.15,0.55,4.15,0.14)
    for u in (-2.25,-1.9,-1.55,1.55,1.9,2.25):  # tripled Ionic columns at entry
        s.box(u-0.2,u+0.2,D2-0.05,D2+0.35,0.55,1.35,mat='trim')  # paneled bases
        s.column(u,D2+0.15,1.35,4.15,0.13)
    s.rail(((-W2+0.3,D2+0.15),(-2.6,D2+0.15)),0.55,1.45,n=11)  # turned-spindle balustrade
    s.rail(((2.6,D2+0.15),(3.6,D2+0.15)),0.55,1.45,n=3)
    s.brackets(((-W2+0.3,D2+0.15),(3.6,D2+0.15)),4.15,n=13)  # cutwork brackets
    s.walls(-3.1,3.1,D2-4.6,D2-2.2,4.9,7.3,sides='EW')  # front gable
    s.roof_gable(-3.1,3.1,D2-4.6,D2-2.2,7.3,9.0,axis='v',over=0.3,mat='roof',gable='trim')  # sawtooth shingle
    s.win(((-3.1,D2-2.18),(3.1,D2-2.18)),0.5,3.4,5.1,7.7,'arch',mat='trim')  # arched recess
    s.win(((-3.1,D2-2.12),(3.1,D2-2.12)),0.5,1.5,5.3,7.5,'arch')  # Palladian center
    s.win(((-3.1,D2-2.12),(3.1,D2-2.12)),0.2,0.75,5.5,7.0,'arch')
    s.win(((-3.1,D2-2.12),(3.1,D2-2.12)),0.8,0.75,5.5,7.0,'arch')
    s.dormer(-W2+2.4,0,'W',5.9,1.7,1.8,1.7); s.dormer(W2-2.4,0,'E',5.9,1.7,1.8,1.7)
    for seg in (((-2.9,-1.6),(2.9,-1.6)),((2.9,-1.6),(2.9,1.6)),((2.9,1.6),(-2.9,1.6)),((-2.9,1.6),(-2.9,-1.6))):
        s.rail(seg,TOTAL-0.2,TOTAL+0.5,n=9)  # metal balustrade on truncated hip
    for u in (-2.9,2.9):
        for v in (-1.6,1.6):
            s.column(u,v,TOTAL-0.2,TOTAL+0.62,0.09,mat='trim'); s.win(((u-0.2,v),(u+0.2,v)),0.5,0.34,TOTAL+0.55,TOTAL+0.9,'disc',mat='trim')  # ball finials
    s.chimney(-5.2,-1.5,6.8,9.6,0.85,mat='roof'); s.chimney(5.2,1.5,6.8,9.6,0.85,mat='roof')  # brick
    s.steps(((-W2,D2+0.5),(3.8,D2+0.5)),0.62,w=2.8,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
