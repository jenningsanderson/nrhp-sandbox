#!/usr/bin/env python3
"""Meetinghouse, The (82001683), Monument Sq., Hollis.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). L-shaped 2.5-story saltbox, clapboard, symmetrical center entry south lane facade, 6/6 sash, two chimneys at rear wall of front rooms, rear roof slopes to 1 story, early west/Square ell with bow shop windows and porch, small east additions. Photo: southern facade, long 2-story block, center-left entry hood, bow window.
MATCH: score 34.0, dist 6.0m, 311m2 L-plan matches text; 596m2 candidate at 11.8m is named Hollis Town Hall, rejected. Identity: confident (score>=34, Town Hall rejected). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 8deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001683"; NAME="Meetinghouse, The"; GERS="01738ab9-9c66-40bd-8708-8d842e752bf9"
ANG=8; EAVE=5.4; TOTAL=8.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.587795975, 42.739765975)
FOOTPRINTS=[{'gersId': '01738ab9-9c66-40bd-8708-8d842e752bf9', 'version': 4, 'outline': [[-71.5879655, 42.7398023], [-71.5879433, 42.7396796], [-71.5877693, 42.7396966], [-71.5877772, 42.7397399], [-71.5875953, 42.7397577], [-71.5876086, 42.7398313], [-71.5878538, 42.7398073], [-71.5878548, 42.7398131], [-71.5879655, 42.7398023]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000486b0c3aa1e551c0b7007ed7b15e4540c059efdca0e551c05ac235d2ad5e4540f14520039ee551c030fbd060ae5e454068d542249ee551c0ed050bccaf5e4540223251299be551c06a3b5c61b05e45404bf619619be551c05107c3cab25e454014758b659fe551c0c96b6f01b25e4540fc32bd699fe551c081d31632b25e4540486b0c3aa1e551c0b7007ed7b15e4540",-71.587795975,42.739765975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-13.3,1.1,-7.9,5.9,0,EAVE); s.roof_gable(-13.3,1.1,-7.9,1.5,EAVE,8.0,axis="u")
    s.roof_shed_v(-13.3,1.1,1.5,5.9,8.0,3.2)  # saltbox rear slope approx
    s.walls(1.1,13.6,-2.4,4.4,0,4.2); s.roof_gable(1.1,13.6,-2.4,4.4,4.2,6.1,axis="u")  # east ell, lowered/shortened (stage 5)
    s.walls(13.6,16.2,-1.6,3.6,0,2.7); s.roof_shed_u(13.6,16.2,-1.6,3.6,3.5,2.7,over=0.2)  # small east addition, 1 story
#STAGE2
    for u in (-11,-8.5,-3.5,-1): s.win(((-13.3,-7.9),(1.1,-7.9)),(u+13.3)/14.4,.85,1.0,2.9); s.win(((-13.3,-7.9),(1.1,-7.9)),(u+13.3)/14.4,.85,3.6,5.1)
    s.win(((-13.3,-7.9),(1.1,-7.9)),.5,1.1,0,2.7,'door')
    for u in (4,7,10): s.win(((1.1,-2.4),(13.6,-2.4)),(u-1.1)/12.5,.85,.9,2.6); s.win(((1.1,-2.4),(13.6,-2.4)),(u-1.1)/12.5,.85,3.0,4.05)
    s.win(((13.6,-1.6),(16.2,-1.6)),.5,.8,.8,2.3)
    s.walls(5,8,-3.3,-2.4,.7,2.9)  # bow shop window approx
    for t in (.25,.5,.75): s.win(((-13.3,5.9),(-13.3,-7.9)),t,.85,1.0,2.9)
#STAGE3
    s.chimney(-9,1.5,7,9.0,.9,mat='accent'); s.chimney(-3,1.5,7,9.0,.9,mat='accent')
    s.box(-7.2,-5,-8.7,-7.9,2.9,3.15,mat='trim'); s.steps(((-13.3,-7.9),(1.1,-7.9)),.5,w=1.8,top=.45,n=3)
    s.band(-13.3,1.1,-7.9,5.9,5.15,5.4,mat='trim',off=.08)
    # stage 5: rear dormer removed so saltbox rear slope reads cleanly (no silhouette fin)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
