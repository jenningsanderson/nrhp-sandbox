#!/usr/bin/env python3
"""Standifird, Aquilla, House (04000138), 306 S. Main St., Taylor.
Evidence: 1.5-story Hall-and-Parlor red-sandstone farmhouse, L plan, side-gable over 2-story front, shed over rear ell, 1924 one-story shed/hip addition wrapping south+west, symmetrical facade 2/2 windows flanking central transomed door, gable-end windows, terraces. Photo 1 viewed.
MATCH: score29.6 dist10.4m area135.0, nearest <=25m on Main St, assumptive, margin 13.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.8m at 0deg, v depth 10.6m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="04000138"; NAME="Standifird, Aquilla, House"; GERS="331fe7bb-4e73-4ad7-a256-f589510dbfb7"
ANG=0; EAVE=5.8; TOTAL=8.2; W=12.8; D=10.6
WALL=[0.6, 0.42, 0.34, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-110.09145247,34.4607016)
FOOTPRINTS=[{'gersId': '331fe7bb-4e73-4ad7-a256-f589510dbfb7', 'version': 1, 'outline': [[-110.0913853, 34.4607516], [-110.0915239, 34.4607475], [-110.0915196, 34.4606516], [-110.0913811, 34.4606557], [-110.0913853, 34.4607516]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000073b5ba41d9855bc033ca8ee8f93a41405a530f87db855bc05c1b2ac6f93a41405a3c0675db855bc0cf6cb2a1f63a41403efe1c30d9855bc0a51b17c4f63a414073b5ba41d9855bc033ca8ee8f93a4140",-110.09145247,34.4607016)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: L plan legible - 2-story side-gable front block, lower
    # shed-roof rear ell to the east, 1-story 1924 addition wrapping W+S.
    s.walls(-2.5,2.5,-3.6,D2,0,EAVE)                        # front block
    s.roof_gable(-2.5,2.5,-3.6,D2,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(2.5,W2,-3.6,3.5,0,4.2)                          # rear ell
    s.roof_shed_u(2.5,W2,-3.6,3.5,5.7,4.5)                  # shed over ell
    s.walls(-W2,-2.5,-D2,D2,0,3.1)                          # west addition
    s.roof_shed_u(-W2,-2.5,-D2,D2,3.0,3.9)
    s.walls(-2.5,W2,-D2,-3.6,0,3.1)                         # south addition
    s.roof_shed_v(-2.5,W2,-D2,-3.6,3.0,3.9)
    # symmetrical west facade of the addition: door flanked by windows
    s.win(Lf,0.5,1.15,0.2,2.9,'door')
    s.win(Lf,0.22,0.95,1.0,2.9); s.win(Lf,0.78,0.95,1.0,2.9)
    # gable-end upper windows on the front block (local segments)
    s.win(((-2.5,D2),(2.5,D2)),0.5,0.9,4.0,5.5)
    s.win(((2.5,-3.6),(-2.5,-3.6)),0.5,0.9,4.0,5.5)
    # north front-block + ell windows, east ell end, south addition
    for t in (0.3,0.7): s.win(((-2.5,D2),(2.5,D2)),t,0.9,1.0,2.8)
    s.win(((2.5,3.5),(W2,3.5)),0.5,0.9,1.0,2.8)
    for t in (0.3,0.7): s.win(((W2,3.5),(W2,-3.6)),t,0.9,1.0,2.8)
    for t in (0.25,0.55,0.85): s.win(((W2,-D2),(-2.5,-D2)),t,0.9,1.0,2.7)
    s.box(-W2-1.2,-W2,-3,3,0,0.35,mat='trim')  # terrace
    s.steps(Lf,0.5,w=2.0,top=0.35,n=2)
    s.band(-2.5,2.5,-3.6,D2,5.55,5.8,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.2m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
