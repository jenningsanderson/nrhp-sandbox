#!/usr/bin/env python3
"""South Wild Rice Church, SE of Galchutt at US 81 and CR 8, Galchutt.
Evidence: South Wild Rice Church (St. John's Lutheran), SE of Galchutt. Section 7 + Photos 1-3: single-story wood frame, 53ft long x 28ft wide, 11x12ft bell tower east facade, gable roof, fieldstone foundation, 4/4 roman-arch windows with paired blinds, paired roman-arch bell turret openings, pent roof/dentilled cornice, broached spire to 50ft weathervane, paired entry doors in tower. Footprint 20.6x9.6m incl. tower, score 36.3.
Match: certain: score 36.3, 3.7m, plan = 53x28ft + tower. GERS 2959f8ce-d1d1-411f-be1f-0f4838c38573 v4, score 36.3, 3.7m from NRHP point, 193.7m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.73640999999999, 46.38369733333334), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='82001345'; NAME='South Wild Rice Church'; GERS='2959f8ce-d1d1-411f-be1f-0f4838c38573'
ANG=0; EAVE=4.8; TOTAL=15.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.55, 0.42, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-96.73640999999999,46.38369733333334)
FOOTPRINTS=[
 {"gersId": '2959f8ce-d1d1-411f-be1f-0f4838c38573', "version": 4, "outline": [[-96.736577, 46.383749], [-96.736577, 46.383662], [-96.736344, 46.383662], [-96.736344, 46.383681], [-96.736309, 46.383681], [-96.736309, 46.383749], [-96.736577, 46.383749]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000177fdb13242f58c0b56feeaf1e314740177fdb13242f58c0e65b1fd61b314740c6a69542202f58c0e65b1fd61b314740c6a69542202f58c05d8c81751c31474008b0c8af1f2f58c05d8c81751c31474008b0c8af1f2f58c0b56feeaf1e314740177fdb13242f58c0b56feeaf1e314740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-12.8,4.2,-4.2,4.2,0,4.8)
    s.roof_gable(-12.8,4.2,-4.2,4.2,4.8,8.4,axis="u",over=0.35)
    s.walls(4.2,7.8,-1.9,1.9,0,10.5)
    s.pyramid(6.0,0,2.3,2.3,10.5,11.6)
    s.cone(6.0,0,1.7,11.6,15.0,mat="roof",seg=8)

def identity(s):
    row(s,((-12.8,-4.2),(4.2,-4.2)),[0.16,0.38,0.6,0.82],1.1,1.7,4.2,"arch")
    row(s,((4.2,4.2),(-12.8,4.2)),[0.18,0.4,0.62,0.84],1.1,1.7,4.2,"arch")
    s.win(((7.8,-1.9),(7.8,1.9)),0.5,1.8,0.3,3.2,"door")
    s.win(((7.8,-1.9),(7.8,1.9)),0.5,1.0,4.6,6.4,"arch")
    s.win(((7.8,-1.9),(7.8,1.9)),0.5,1.5,8.2,10.2,"arch")
    s.win(((4.2,1.9),(7.8,1.9)),0.5,1.5,8.2,10.2,"arch")
    s.win(((-12.8,4.2),(-12.8,-4.2)),0.5,1.2,2.0,4.4,"arch")

def finish(s):
    s.band(4.2,7.8,-1.9,1.9,10.15,10.55,mat="trim",off=0.12)
    s.cone(6.0,0,0.15,15.0,15.7,mat="trim",seg=6)
    s.chimney(-10,0,7.6,9.4,0.6,mat="wall")
    s.steps(((7.8,-1.9),(7.8,1.9)),0.5,w=2.2,top=0.45,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m, ridge 8.4m, spire 15.2m = nomination 50ft to weathervane.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
