#!/usr/bin/env python3
"""Dorroh-Trent House (79002026), 11th and Conley Sts., Hammon.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1910 two-story eight-room wood-frame house, milled clapboard painted white, Tuscan-order unfluted porch columns, compound crossed-gable roof asphalt shingles, sash windows with two large lights, bay window with three sash windows on east side, attached garage NW, north stoop addition; diamond window east replaced by double-hung sash. Photos 1-2 viewed (1979 and c.1910, wraparound porch, steep front gable + cross gable).
MATCH: score 90.0 point-in-footprint, margin 80.3; 14.4x14.1m near-square footprint includes house+porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 87.7deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79002026"; NAME='Dorroh-Trent House'; GERS="1909bec5-9700-4571-a189-32c1d6811b89"
ANG=87.7; EAVE=5.7; TOTAL=9.2
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.25, 0.3, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-99.37725645,35.63517125)
FOOTPRINTS=[
 {'gersId': '1909bec5-9700-4571-a189-32c1d6811b89', 'version': 4, 'outline': [[-99.3771774, 35.6352339], [-99.3773313, 35.6352372], [-99.3773355, 35.6351086], [-99.3771816, 35.6351053], [-99.3771774, 35.6352339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009472adac23d858c0c0e72c584fd1414075502e3226d858c0ef99db734fd14140ab07cc4326d858c04534153d4bd14140ca294bbe23d858c0158266214bd141409472adac23d858c0c0e72c584fd14140",-99.37725645,35.63517125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-5.6,5.6,-4.6,6.2,0,5.7)
    s.roof_gable(-5.6,5.6,-4.6,6.2,5.7,9.2,axis='v',over=0.4)
    s.walls(1.2,6.6,-0.6,5.4,0,5.2); s.roof_gable(1.2,6.6,-0.6,5.4,5.2,8.2,axis='u',over=0.35)
    # openings/features
    s.win(((5.6,-4.6),(-5.6,-4.6)),0.62,1.15,0.35,2.9,'door')
    for t in (0.14,0.66,0.88):
        s.win(((5.6,-4.6),(-5.6,-4.6)),t,1.05,1.0,3.0); s.win(((5.6,-4.6),(-5.6,-4.6)),t,1.05,3.7,5.35)
    s.win(((5.6,-4.6),(-5.6,-4.6)),0.5,1.7,6.3,8.0)
    for t in (0.3,0.62,0.88):
        s.win(((6.6,-0.6),(6.6,5.4)),t,1.0,1.0,3.0); s.win(((6.6,-0.6),(6.6,5.4)),t,0.95,3.6,5.0)
    for t in (0.25,0.55,0.85):
        s.win(((-5.6,6.2),(-5.6,-4.6)),t,1.0,1.0,3.0); s.win(((-5.6,6.2),(5.6,6.2)),t,1.0,1.2,3.1)
    # materials/refinement
    s.box(-6.9,6.9,-7.0,-4.6,0.25,0.55,mat='trim'); s.box(5.6,6.9,-4.6,3.4,0.25,0.55,mat='trim')
    s.roof_shed_v(-6.9,6.9,-7.1,-4.5,3.35,3.95,over=0.15,mat='roof')
    for u in (-6.4,-3.2,0,3.2,6.4): s.column(u,-6.65,0.55,3.45,0.14)
    s.column(6.55,0.5,0.55,3.45,0.14); s.column(6.55,3.1,0.55,3.45,0.14)
    s.box(6.35,7.05,1.2,4.2,0.55,3.3,mat='wall')
    s.chimney(-3.4,3.8,7.6,9.5,0.65)
    s.steps(((5.6,-4.6),(-5.6,-4.6)),0.62,w=1.9,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.7m/total 9.2m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
