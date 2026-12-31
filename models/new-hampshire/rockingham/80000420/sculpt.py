#!/usr/bin/env python3
"""Parsons Homestead (80000420), 520 Washington Rd., Rye.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 2.5-story frame dwelling, two chimneys, five-bay west front with pedimented central pavilion projecting ~2ft, fanlight doorway flanked by narrow windows, 6/6 sash with blinds, guilloche frieze, fieldstone/granite foundation, rear (southeast, 1860) ell, 19th-c. bay window on south wall. Photo 1 + caption viewed.
MATCH: assumptive (nearest <=25m). Chosen 9d69f092 v4 score21.2 dist18.8m area214.4, 16.4x13.4m rectangle - nearest, assumptive flagged; others >=237m rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -50.7deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000420"; NAME="Parsons Homestead"; GERS="9d69f092-b1e0-4468-ab4a-edc50aa66afc"
ANG=-50.7; EAVE=6.6; TOTAL=9.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.18, 0.18, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-70.77046039999999,43.013469675)
FOOTPRINTS=[
 {'gersId': '9d69f092-b1e0-4468-ab4a-edc50aa66afc', 'version': 4, 'outline': [[-70.7703334, 43.0134507], [-70.77046, 43.0135645], [-70.7705874, 43.0134886], [-70.7704608, 43.0133749], [-70.7703334, 43.0134507]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000e0176244db151c0dd4da6c0b881454013b875374fb151c07cf1457bbc8145406b6dd04d51b151c036ef93feb981454066b6d03a4fb151c02c0bcb44b68145400e0176244db151c0dd4da6c0b8814540",-70.77046039999999,43.013469675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.2,3.5,-6.7,2.5,0,6.6)  # main block, west facade -v
    s.roof_gable(-8.2,3.5,-6.7,2.5,6.6,9.6,axis='u',over=0.35)
    s.walls(-3.6,-1.1,-7.35,-6.7,0,6.6)  # central pavilion projecting 2ft
    s.roof_gable(-3.6,-1.1,-7.35,-6.4,6.6,8.3,axis='v',over=0.2)
    s.walls(3.5,7.6,-1.0,6.7,0,5.0)  # southeast ell (1860), slimmed/lowered; rest of rectangular footprint (shed?) unmodelled
    s.roof_gable(3.5,7.6,-1.0,6.7,5.0,7.2,axis='v',over=0.3)
    s.walls(3.5,5.1,-4.6,-1.4,0,3.4)  # south bay window block
    s.roof_hip(3.5,5.1,-4.6,-1.4,3.4,4.3,0.7,over=0.2)

    F=((-8.2,-6.7),(3.5,-6.7))
    for u in (-6.9,-4.9,0.2,2.2):
        s.win(F,(u+8.2)/11.7,1.0,1.05,3.35); s.win(F,(u+8.2)/11.7,1.0,4.15,6.15)
        for du in (-0.82,0.82):  # prominent black blinds flanking every front window
            s.box(u+du-0.24,u+du+0.24,-6.84,-6.64,1.05,3.35,mat='accent')
            s.box(u+du-0.24,u+du+0.24,-6.84,-6.64,4.15,6.15,mat='accent')
    s.win(((-3.6,-7.35),(-1.1,-7.35)),0.5,1.25,0.2,3.15,'door')
    s.win(((-3.6,-7.35),(-1.1,-7.35)),0.5,1.0,4.15,6.15)
    s.win(((-3.6,-7.35),(-1.1,-7.35)),0.5,1.05,3.25,3.85,'arch')  # fanlight
    for u in (-3.28,-1.42):  # narrow windows flanking the pavilion doorway
        s.win(((-3.6,-7.35),(-1.1,-7.35)),(u+3.6)/2.5,0.42,1.05,3.35)
        s.win(((-3.6,-7.35),(-1.1,-7.35)),(u+3.6)/2.5,0.42,4.15,6.15)
    for seg in (((-3.6,-6.7),(-3.6,-7.35)),((-1.1,-7.35),(-1.1,-6.7))):  # pavilion side windows
        s.win(seg,0.5,0.4,1.05,3.35); s.win(seg,0.5,0.4,4.15,6.15)
    for du in (-0.82,0.82): s.box(-2.35+du-0.24,-2.35+du+0.24,-7.49,-7.29,4.15,6.15,mat='accent')  # pavilion blinds
    for v in (-4.5,-1.5,1.2): s.win(((-8.2,2.5),(-8.2,-6.7)),(2.5-v)/9.2,0.9,1.1,3.3); s.win(((-8.2,2.5),(-8.2,-6.7)),(2.5-v)/9.2,0.9,4.2,6.1)
    s.win(((5.1,-4.6),(5.1,-1.4)),0.5,1.7,0.9,3.15)  # bay window
    for v in (1.0,4.2): s.win(((7.6,-1.0),(7.6,6.7)),(v+1.0)/7.7,0.95,1.1,3.3); s.win(((7.6,-1.0),(7.6,6.7)),(v+1.0)/7.7,0.95,3.8,4.8)
    for u in (4.8,6.6): s.win(((7.6,6.7),(3.5,6.7)),(7.6-u)/4.1,0.95,1.1,3.3)

    s.band(-8.2,3.5,-6.7,2.5,6.15,6.6,mat='trim',off=0.1)  # guilloche frieze band
    s.band(-3.6,-1.1,-7.35,-6.7,3.55,3.9,mat='trim',off=0.08)  # pavilion storey cornice
    s.chimney(-5.8,-2.1,8.4,11.0,w=1.2,mat='roof'); s.chimney(1.2,-2.1,8.4,11.0,w=1.2,mat='roof')  # grey brick, larger
    s.band(-8.2,7.6,-6.7,6.7,0,0.55,mat='roof',off=0.06)  # fieldstone/granite foundation
    s.steps(((-3.6,-7.35),(-1.1,-7.35)),0.5,w=1.9,top=0.4,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.6m 2.5 stories from photo; Overture height 5.35m below eave, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
