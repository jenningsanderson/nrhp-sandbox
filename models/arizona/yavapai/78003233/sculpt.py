#!/usr/bin/env python3
"""Hazeltine House (78003233), 202 S. Mt. Vernon, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1903 Twentieth Century Transitional, large 1.5-story symmetrical massing, rectangular plan except small one-story rear wing, ~50ft deep, first-story walls stuccoed white with red brick quoins at all corners, porch brick columns plus capitaled classical columns, grouped windows/doors with decorative mullions, large simple Shingle-style roof envelope. Photo viewed: front dormer/gable, flat porch roof.
MATCH: Chosen 3e049078 (score 18.6, dist 21.4m, area 313.9m2, 18.2m front x 21.6m deep incl porch/rear wing vs 50ft depth, west side S Mt Vernon = even 202, irregular outline). identity_held assumptive nearest on correct side. Anchor = footprint ring vertex-mean (-112.46354752,34.53964164), never NRHP point [-112.463281715, 34.53982042400003].
Frame: u along front facade (W=18.16m), v depth (D=21.57m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003233"; NAME="Hazeltine House"; GERS="3e049078-72ac-4041-a6b5-1f8076908999"
ANG=-90; EAVE=4.4; TOTAL=7.7; W=18.162; D=21.567
U0=-9.281; U1=8.881; V0=-12.332; V1=9.236
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.42, 0.33, 0.27, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-112.46354752,34.53964164)
FOOTPRINTS=[
 {'gersId': '3e049078-72ac-4041-a6b5-1f8076908999', 'version': 2, 'outline': [[-112.4634492, 34.5396085], [-112.4634468, 34.5396835], [-112.4634943, 34.5396845], [-112.4634931, 34.5397224], [-112.4636425, 34.5397256], [-112.4636456, 34.5396275], [-112.46368, 34.5396282], [-112.463682, 34.5395659], [-112.4634716, 34.5395613], [-112.4634701, 34.539609], [-112.4634492, 34.5396085]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000df56d526a91d5cc062122ee411454140e55bc41ca91d5cc06d585359144541407918ffe3a91d5cc03dd4b66114454140fc9af6dea91d5cc09675a49f1545414049a29751ac1d5cc030687cba15454140cc3b985eac1d5cc0d942908312454140cbf3e0eeac1d5cc0eb7f6f89124541409c6f44f7ac1d5cc0b644d37e10454140fd27c984a91d5cc0f8d73c5810454140208b7e7ea91d5cc04ad05fe811454140df56d526a91d5cc062122ee411454140",-112.46354752,34.53964164)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: shrink from 18.2x21.6m to ~14.6m wide x ~16.4m total (50ft-deep plan + porch/rear wing);
    # taller walls, smaller hip, grouped openings. Front east=+v.
    A0=-7.3; A1=7.3; B1=8.2; B0=-8.2
    s.walls(A0,A1,B0+2.8,B1-2.4,0,4.4)
    s.roof_hip(A0,A1,B0+2.8,B1-2.4,4.4,7.7,3.4,over=0.6)
    s.walls(A0+3.6,A1-3.6,B0,B0+2.8,0,3.2)
    s.roof_hip(A0+3.6,A1-3.6,B0,B0+2.8,3.2,4.7,1.5,over=0.35)
    s.box(A0-0.1,A1+0.1,B1-2.4,B1+0.1,0,0.48,mat='trim')
    Fm=((A0,B1-2.4),(A1,B1-2.4))
    s.win(Fm,0.5,1.6,0.48,3.1,'door')
    for cu in (-4.9,4.9):
        for du in (-1.15,0,1.15):
            s.win(Fm,(cu+du-A0)/(A1-A0),0.95,1.05,3.15)
    for seg in (((A0,B0+2.8),(A0,B1-2.4)),((A1,B1-2.4),(A1,B0+2.8))):
        for t in (0.28,0.42,0.68,0.82):
            s.win(seg,t,0.95,1.05,3.1)
    BkM=((A1-3.6,B0),(A0+3.6,B0))
    s.win(BkM,0.5,1.1,0.35,2.6,'door'); s.win(BkM,0.2,0.95,1.05,2.9); s.win(BkM,0.8,0.95,1.05,2.9)
    for u in (A0+0.5,A1-0.5):
        s.box(u-0.38,u+0.38,B1-0.8,B1-0.05,0.48,3.45,mat='accent')
    for u in (-3.7,0,3.7):
        s.column(u,B1-0.45,0.48,3.45,0.16)
        s.box(u-0.28,u+0.28,B1-0.73,B1-0.17,3.22,3.5,mat='trim')
    s.box(A0-0.2,A1+0.2,B1-2.6,B1+0.18,3.45,3.75,mat='roof')
    for u in (A0+0.32,A1-0.32):
        for v in (B0+3.12,B1-2.72):
            s.box(u-0.34,u+0.34,v-0.34,v+0.34,0,4.4,mat='accent')  # brick quoins, full wall height
    s.band(A0,A1,B0+2.8,B1-2.4,4.08,4.4,mat='accent',off=0.09)
    s.dormer(0,B1-4.0,'N',5.0,w=2.9,h=1.8,depth=2.0)
    s.steps(((A0,B1),(A1,B1)),0.5,w=2.8,top=0.48,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.7m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
