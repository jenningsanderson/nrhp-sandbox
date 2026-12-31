#!/usr/bin/env python3
"""O'Connor House, Off US 81, St. Thomas.
Evidence: O'Connor House (1898), St. Thomas. Section 7 + Photos 1-3: 2.5-story Queen Anne wood frame, steep gabled/hipped roofs, octagonal corner turret with bellcast roof/metal cap/finial, wrap-around hipped porch south+west on wooden columns, semi-hexagonal bay south, overhanging gables with fishscale shingles south+west, narrow lath siding. Footprint point-in, long E-W incl. porch/rear; house modelled west/central, front south-west.
Match: certain: point-in-footprint score 90. GERS fc3a3109-2975-4f1a-8680-97dc93a6d823 v2, score 90.0, 0.0m from NRHP point, 276.3m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.4485257375, 48.615855425), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='80004544'; NAME="O'Connor House"; GERS='fc3a3109-2975-4f1a-8680-97dc93a6d823'
ANG=0; EAVE=7.6; TOTAL=13.5
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.24, 0.3, 0.36, 1]; TEXTURE='clapboard'
ANCHOR=(-97.4485257375,48.615855425)
FOOTPRINTS=[
 {"gersId": 'fc3a3109-2975-4f1a-8680-97dc93a6d823', "version": 2, "outline": [[-97.4483358, 48.6158621], [-97.448337, 48.6159088], [-97.4487853, 48.6159038], [-97.4487831, 48.6158169], [-97.4486007, 48.615819], [-97.448601, 48.6158344], [-97.4483812, 48.6158368], [-97.4483818, 48.6158616], [-97.4483358, 48.6158621]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000010a8a388b15c58c0462cbd91d44e48408d25ac8db15c58c0c8a87c19d64e48403c9bfae5b85c58c0b63d8befd54e4840d75fc0dcb85c58c07ce99216d34e48409dddb5dfb55c58c0b2a03028d34e4840fcfcf7e0b55c58c03ae05fa9d34e48400a890f47b25c58c02ed681bdd34e4840c9c79349b25c58c05e6e8b8dd44e484010a8a388b15c58c0462cbd91d44e4840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-17,2,-4,5.5,0,7.6)
    s.roof_hip(-17,2,-4,5.5,7.6,11.2,6)
    s.walls(-17,-8,-4,5.5,0,8.2)
    s.roof_gable(-17,-8,-4,5.5,8.2,11.8,axis="v",over=0.35)
    s.cyl(-15.5,-3.2,2.1,0,10.2,mat="wall",seg=8)
    s.cone(-15.5,-3.2,2.5,10.2,13.2,mat="roof",seg=8)
    s.walls(2,13,-2,5.5,0,4.6)
    s.roof_gable(2,13,-2,5.5,4.6,7.0,axis="u",over=0.3)

def identity(s):
    row(s,((-17,-4),(2,-4)),[0.22,0.42,0.62,0.82],1.2,1.6,4.2)
    row(s,((-17,-4),(2,-4)),[0.22,0.42,0.62,0.82],1.2,5.0,7.2)
    row(s,((2,5.5),(-17,5.5)),[0.2,0.45,0.7,0.9],1.2,1.6,4.2)
    row(s,((2,5.5),(-17,5.5)),[0.2,0.45,0.7,0.9],1.2,5.0,7.2)
    s.win(((-17,5.5),(-17,-4)),0.5,1.3,5.2,7.6)
    s.win(((-17,-4),(2,-4)),0.32,1.7,0.3,3.4,"door")
    row(s,((2,-2),(13,-2)),[0.3,0.6,0.88],1.1,1.6,4.0)

def finish(s):
    s.box(-18.5,0,-6.2,-4,3.55,3.8,mat="roof")
    for u in (-18,-14,-10,-6,-2): s.column(u,-5.9,0.3,3.55,0.13)
    s.box(-18.5,-17,-6.2,3,3.55,3.8,mat="roof")
    for v in (-4,0,3): s.column(-18.2,v,0.3,3.55,0.13)
    s.cone(-15.5,-3.2,0.16,13.2,13.9,mat="trim",seg=6)
    s.chimney(-4,2,10.2,12.4,0.7,mat="wall")
    s.band(-17,2,-4,5.5,7.25,7.65,mat="trim",off=0.1)

def refine(s):
    # Semi-hexagonal south bay, fishscale gables, bellcast turret cap; rear block lowered
    s.prism([(-9.2,-3.9),(-7.8,-5.7),(-5.2,-5.7),(-3.8,-3.9)],0,7.0,mat="wall",cap="roof")
    s.win(((-7.8,-5.7),(-5.2,-5.7)),0.5,1.5,1.6,4.4)
    s.win(((-7.8,-5.7),(-5.2,-5.7)),0.5,1.3,5.0,6.6)
    s.win(((-9.2,-3.9),(-7.8,-5.7)),0.5,0.9,1.6,4.4)
    s.win(((-5.2,-5.7),(-3.8,-3.9)),0.5,0.9,1.6,4.4)
    for v,sgn in ((-4.15,-1),(5.65,1)):
        for i in range(5):
            w=4.2-i*0.75; h=8.35+i*0.62
            s.box(-12.5-w,-12.5+w,min(v,v+0.18*sgn),max(v,v+0.18*sgn),h,h+0.34,mat="accent" if i%2 else "trim")
        s.win(((-14.5,v+0.2*sgn),(-10.5,v+0.2*sgn)),0.5,0.95,9.0,10.5)
    s.cone(-15.5,-3.2,2.95,9.55,11.05,mat="roof",seg=8)
    s.cone(-15.5,-3.2,2.3,10.85,12.65,mat="roof",seg=8)
    s.cone(-15.5,-3.2,1.15,12.45,13.55,mat="roof",seg=8)
    s.band(2,13,-2,5.5,4.25,4.65,mat="trim",off=0.1)
    row(s,((13,5.5),(2,5.5)),[0.25,0.55,0.85],1.1,1.6,4.0)
    s.win(((13,-2),(13,5.5)),0.5,1.1,1.6,4.0)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, main ridge 11.5m, turret 13.5m from Photos; Overture height 4.88m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
