#!/usr/bin/env python3
"""2 1/2 Beacon Street (84000500), 2 1/2 Beacon St. Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
NH State Prison cabinet shop: 1860 two-story brick building, existing form rectangular 40ft wide x 240ft long, 15 bays of 16ft8in, typically 4 windows/doors per bay (2 per floor), 1868 north/west one-story boiler/drying addition 62x32ft, originally flat roof, slight pitched section later south half, granite lintels, east-side original doors, arched masonry openings Tremont St end. Photo viewed: Tremont end + long side, arched opening, tall sash with granite lintels.
MATCH: REJECTED top f2516695 106.6m2 dist11.1m (small house, wrong identity/size for 240ft shop) and cea16965 724.8m2. Reassigned 951c94f1 v2 score24.2 dist15.8m area1193.9m2: 74.5m long (=244ft) x ~14.6m with 19.3x10.2m west addition matching 62x32ft; identity confident by dimensions, identity_held flagged per reassignment.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 110.8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000500'; NAME='2 1/2 Beacon Street'; GERS='951c94f1-5fda-402a-84d8-7ebe4de510b5'
ANG=110.8; EAVE=7.6; TOTAL=8.4
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.32, 0.31, 0.32, 1]; ACCENT=[0.78, 0.75, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-71.54254325, 43.211685625)
FOOTPRINTS=[
 {'gersId': '951c94f1-5fda-402a-84d8-7ebe4de510b5', 'version': 2, 'outline': [[-71.542362, 43.211324], [-71.542209, 43.211366], [-71.542534, 43.211995], [-71.542703, 43.211949], [-71.54263, 43.211806], [-71.542731, 43.211779], [-71.542647, 43.211617], [-71.54253, 43.211649], [-71.542362, 43.211324]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000f6251b0fb6e251c0116e32aa0c9b454033a6608db3e251c040be840a0e9b4540f5bd86e0b8e251c030f5f3a6229b45403b1c5da5bbe251c0bfb51325219b454006f52d73bae251c05d8c81751c9b4540a0e1cd1abce251c0637d03931b9b454071917bbabae251c089230f44169b454054c6bfcfb8e251c0959d7e50179b4540f6251b0fb6e251c0116e32aa0c9b4540',-71.54254325,43.211685625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-42.7,31.8,-12.4,0.4,0,7.6); s.box(-42.9,32.0,-12.6,0.6,7.6,8.05,mat='roof')
    s.walls(-4.2,15.1,0.4,10.6,0,4.2); s.box(-4.4,15.3,0.2,10.8,4.2,4.55,mat='roof')
    # Stage 5: 15 bays, typically two windows per floor per bay (four/bay),
    # regular paired rhythm both long walls, granite lintels over each.
    for i in range(15):
        uc=-42.7+(i+0.5)*(74.5/15)
        for du in (-1.15,1.15):
            u=uc+du; tt=(u+42.7)/74.5
            for h0,h1 in ((1.0,3.3),(4.6,6.9)):
                s.win(((-42.7,-12.4),(31.8,-12.4)),tt,1.05,h0,h1)
                s.box(u-0.68,u+0.68,-12.58,-12.36,h1,h1+0.24,mat='trim')
                s.win(((31.8,0.4),(-42.7,0.4)),1-tt,1.05,h0,h1)
                s.box(u-0.68,u+0.68,0.36,0.58,h1,h1+0.24,mat='trim')
    # east-side original doors on the unobstructed long wall, in bay rhythm
    for i in (2,7,12):
        uc=-42.7+(i+0.5)*(74.5/15)
        s.win(((-42.7,-12.4),(31.8,-12.4)),(uc-1.15+42.7)/74.5,1.15,0.1,3.1,'door')
        s.box(uc-1.83,uc-0.47,-12.58,-12.36,3.1,3.34,mat='trim')
    s.win(((-42.7,0.4),(-42.7,-12.4)),0.62,3.2,0.1,4.6,'arch')
    for tt in (0.25,0.5,0.75):
        s.win(((-42.7,0.4),(-42.7,-12.4)),tt,1.2,4.8,7.0)
        s.win(((31.8,-12.4),(31.8,0.4)),tt,1.2,1.2,3.4); s.win(((31.8,-12.4),(31.8,0.4)),tt,1.2,4.8,7.0)
    # boiler/drying addition fenestrated on long + end walls, with door
    for tt in (0.14,0.32,0.5,0.68,0.86):
        s.win(((15.1,10.6),(-4.2,10.6)),tt,1.15,1.0,3.2)
        u=15.1-tt*19.3; s.box(u-0.68,u+0.68,10.56,10.78,3.2,3.44,mat='trim')
    s.win(((15.1,0.4),(15.1,10.6)),0.5,1.15,0.1,3.0,'door')
    s.win(((-4.2,10.6),(-4.2,0.4)),0.5,1.15,1.0,3.2)
    s.band(-42.7,31.8,-12.4,0.4,7.15,7.6,mat='accent',off=0.1)
    s.band(-42.7,31.8,-12.4,0.4,3.85,4.1,mat='accent',off=0.06)
    s.roof_gable(-42.7,-5.0,-12.4,0.4,8.0,8.9,axis='u',over=0.2)
    s.chimney(8.0,5.5,4.4,7.2,1.1,mat='wall')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
