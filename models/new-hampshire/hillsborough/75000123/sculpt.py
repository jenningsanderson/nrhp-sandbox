#!/usr/bin/env python3
"""Athens Building (75000123), 76-96 Hanover St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Two parts: 2-story brick/stone pressed-metal front, 5 bays Hanover St, center bay wider, end bays pilasters + stepped pressed-metal rosette pavilions, 4 store units, western bay Palace Theatre entrance 3 double doors recessed ~8ft, black granite pilaster bases; 2nd floor near-continuous window band, stone lintels, ATHENS BUILDING plaque center, pressed metal panels below, end bays 3 windows; auditorium behind via 1-story connector western bay, red brick plain, rises several stories, interior 72.5x59.8ft. Photo Hanover facade viewed.
MATCH: assumptive identity_held: top score38.1 dist1.9 but margin2.2; chosen L footprint = 2-story Hanover front + deep auditorium block behind, name Red Oak Coworking in Athens/Palace complex; rejected Manchester Courthouse candidate north across Hanover (name) and unnamed 698m2 rectangle east (adjacent block, no auditorium depth). Chosen GERS 14bebb19-d914-4dd3-8e36-a926c2d4862a v1 score 38.1 dist 1.9m area 1163.4m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.46136657699998, 42.99143090000007].
Frame: u at 0deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="75000123"; NAME="Athens Building"; GERS="14bebb19-d914-4dd3-8e36-a926c2d4862a"
ANG=0; EAVE=8.0; TOTAL=14.5
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.1, 0.13, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-71.461497960,42.991229330)
FOOTPRINTS=[{'gersId': '14bebb19-d914-4dd3-8e36-a926c2d4862a', 'version': 1, 'outline': [[-71.4616798, 42.9910146], [-71.4613159, 42.9910149], [-71.4613161, 42.9911159], [-71.4613162, 42.9912021], [-71.4613164, 42.991414], [-71.461577, 42.9914138], [-71.4615769, 42.9912906], [-71.4616005, 42.9912905], [-71.4616004, 42.9912685], [-71.4616804, 42.9912684], [-71.4616798, 42.9910146]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000538e6e298cdd51c0e46d0091d97e4540fde71f3386dd51c0a3ac8493d97e454092a7f63386dd51c0d685c4e2dc7e45405c07623486dd51c0ff9cddb5df7e4540f1c6383586dd51c0f56569a7e67e45407ee5417a8add51c0cbe6bba5e67e4540b385d6798add51c086ea419ce27e45404ed4d2dc8add51c0f12a6b9be27e4540837467dc8add51c00987dee2e17e454012cdf22b8cdd51c075c707e2e17e4540538e6e298cdd51c0e46d0091d97e4540",-71.461497960,42.991229330)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.4,14.8,4.3,20.4,0,8.0,sides='ESW'); s.box(-6.7,15.1,4.0,20.7,8.0,8.45,mat='roof')
    s.seg((-2.2,20.4),(14.8,20.4),0,8.0); s.seg((-6.4,20.4),(-2.2,20.4),4.0,8.0)  # Hanover front, western bay open below
    s.seg((-2.2,18.0),(-6.4,18.0),0,4.0); s.seg((-6.4,20.4),(-6.4,18.0),0,4.0); s.seg((-2.2,18.0),(-2.2,20.4),0,4.0)  # Palace entrance recessed ~8ft (stage5)
    s.walls(-14.8,14.8,-23.7,4.3,0,14.0,mat='wall'); s.box(-15.1,15.1,-24.0,4.6,14.0,14.5,mat='roof')
    s.walls(-14.8,-6.4,4.3,12,0,4.2); s.box(-15.0,-6.2,4.1,12.2,4.2,4.55,mat='roof')
    F=((14.8,20.4),(-6.4,20.4))
    for t in (0.34,0.54,0.74,0.92): s.win(F,t,2.7,0.3,3.7)  # four store units; western bay is theatre entrance
    PB=((-2.2,18.0),(-6.4,18.0))
    for t in (0.18,0.5,0.82): s.win(PB,t,1.05,0.15,3.4,'door')  # three Palace double doors in recess
    for t in (0.06,0.13,0.20,0.36,0.5,0.64,0.80,0.87,0.94): s.win(F,t,1.0,4.7,7.3)  # end bays grouped as three windows
    W=((-6.4,4.3),(-6.4,20.4)); E=((14.8,20.4),(14.8,4.3))
    for t in (0.3,0.7): s.win(W,t,1.1,4.7,7.3); s.win(E,t,1.1,4.7,7.3)
    AW=((-14.8,-23.7),(-14.8,4.3)); AE=((14.8,4.3),(14.8,-23.7)); AS=((14.8,-23.7),(-14.8,-23.7))
    for t in (0.35,0.7): s.win(AW,t,0.9,10.0,12.0); s.win(AE,t,0.9,10.0,12.0)  # plain auditorium: sparse high windows only (stage5)
    for t in (0.35,0.65): s.win(AS,t,1.0,10.0,12.0)
    CF=((-6.4,12),(-14.8,12)); s.win(CF,0.5,1.1,0.2,3.4,'door')  # 1-story western connector, single door
    for u in (-6.4,-2.2,2.0,6.2,10.4,14.8): s.box(u-0.32,u+0.32,20.35,20.75,0,8.0,mat='trim')
    s.band(-6.4,14.8,4.3,20.4,4.15,4.55,mat='trim',off=0.1); s.band(-6.4,14.8,4.3,20.4,7.45,8.0,mat='trim',off=0.1)
    s.box(2.2,6.2,20.4,20.72,7.55,8.25,mat='trim')
    for u in (-5.2,13.6):
     s.box(u-1.5,u+1.5,19.9,20.75,8.0,9.0,mat='wall'); s.box(u-1.0,u+1.0,19.9,20.75,9.0,9.55,mat='wall')
     s.win(F,(u+6.4)/21.2,0.95,8.25,9.2,'disc')
    for u in (-6.4,-2.2,2.0,6.2,10.4,14.8): s.box(u-0.36,u+0.36,20.3,20.78,0,0.9,mat='accent')  # black-granite pilaster bases
    for u in (0.8,5.0,9.2,13.2): s.box(u-1.7,u+1.7,20.4,21.35,3.72,3.88,mat='accent')  # storefront awnings
    s.box(-6.6,-2.0,20.35,20.8,3.95,4.3,mat='trim')  # theatre entrance lintel over recess
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 14.5m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
