#!/usr/bin/env python3
"""Covit House (85001311), Goshen Center Rd., Goshen. Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF p.1. c.1800 1.5-story plank/clapboard cape; main 28x24ft 5x2 bays gable, central chimney just front of ridge, 4-pane transom entry, 9/6 sash plain surrounds, granite foundation; ell 26x15ft 5x2 recessed 9ft, chimney back of ridge; utility SW/barn SE separate. Photo: dark clapboard, white trim/eave band, main left taller, ell right lower recessed, 2 brick chimneys.
MATCH: Chosen ae1b65f5 137.0m2 13.9x9.9m dist19.1 score50.9 polygon-overlap1.00; REJECTED b9fa25ba 251m2 score47.1 dist22.9 as barn/complex (2.5x nomination main+ell ~98m2, SE barn). Margin small and footprint enlarged/merged, so assumptive identity_held despite score>=34. Ell width compressed to footprint. Anchor=footprint ring vertex-mean, never NRHP point [-72.11454886433137, 43.29544378423103].
Frame: u at 1.9deg, explicit blocks in build(); front/openings per evidence. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001311"; NAME="Covit House"; GERS="ae1b65f5-a12f-4b75-ad6b-76c470c04017"
ANG=1.9; EAVE=3.3; TOTAL=6.5
WALL=[0.4, 0.25, 0.2, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.55, 0.28, 0.2, 1]; TEXTURE="clapboard"  # brick-red (chimneys); sash uses trim
ANCHOR=(-72.114644475, 43.295224)
FOOTPRINTS=[{"gersId": "ae1b65f5-a12f-4b75-ad6b-76c470c04017", "version": 4, "outline": [[-72.1145608, 43.2952709], [-72.1147322, 43.2952668], [-72.1147282, 43.2951771], [-72.1145567, 43.2951812], [-72.1145608, 43.2952709]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d559d2f6540752c0f17ad56fcba5454015b3b9c5570752c01bcc704dcba5454074bbf2b4570752c09983fb5cc8a545406902a0e5540752c07032607fc8a54540d559d2f6540752c0f17ad56fcba54540",-72.114644475,43.295224)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Main cape 28x24ft, ell 26x15ft recessed; ell length compressed to footprint.
    s.walls(-6.9,1.5,-2.6,4.9,0,3.3)
    s.roof_gable(-6.9,1.5,-2.6,4.9,3.3,6.5,axis="u",over=0.32)
    s.walls(1.5,6.9,-2.6,2.2,0,3.0)
    s.roof_gable(1.5,6.9,-2.6,2.2,3.0,5.7,axis="u",over=0.32)
    MF=((-6.9,4.9),(1.5,4.9)); EF=((1.5,2.2),(6.9,2.2))
    # Main documented 5-bay front, central entry with 4-pane transom
    for t in (0.12,0.31,0.69,0.88): s.win(MF,t,0.85,1.0,2.6,'rect','trim')
    s.win(MF,0.5,1.05,0.25,2.5,'door','trim'); s.win(MF,0.5,1.05,2.55,2.9,'rect','trim')
    # Ell 5-bay front: entry + 4 sash
    s.win(EF,0.14,1.0,0.25,2.5,'door','trim')
    for t in (0.36,0.58,0.8,0.95): s.win(EF,t,0.8,1.0,2.5,'rect','trim')
    # Gable ends + documented 2-bay backs
    s.win(((-6.9,4.9),(-6.9,-2.6)),0.5,0.85,1.0,2.6,'rect','trim')
    s.win(((-6.9,4.9),(-6.9,-2.6)),0.5,0.7,3.8,4.9,'rect','trim')
    s.win(((6.9,-2.6),(6.9,2.2)),0.5,0.85,1.0,2.5,'rect','trim')
    for t in (0.3,0.7): s.win(((1.5,-2.6),(-6.9,-2.6)),t,0.85,1.0,2.55,'rect','trim')
    for t in (0.3,0.7): s.win(((6.9,-2.6),(1.5,-2.6)),t,0.85,1.0,2.5,'rect','trim')
    # Brick-red chimneys, smaller (were oversize white accent stacks)
    s.chimney(-2.7,1.55,3.2,6.9,w=0.65,mat='accent')  # main, just front of ridge
    s.chimney(4.2,-0.55,3.0,6.1,w=0.6,mat='accent')  # ell, back of ridge
    s.band(-6.9,1.5,-2.6,4.9,0,0.55,mat='roof',off=0.07)  # granite foundation
    s.band(1.5,6.9,-2.6,2.2,0,0.55,mat='roof',off=0.07)
    s.band(-6.9,1.5,-2.6,4.9,3.0,3.3,mat='trim',off=0.09)  # white eave band
    s.band(1.5,6.9,-2.6,2.2,2.72,3.0,mat='trim',off=0.09)
    s.steps(MF,0.5,w=1.7,top=0.25,n=2)
    s.steps(EF,0.14,w=1.6,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.5m from 1.5-story (Giffin 1-story) form, nomination dimensions and photo roof pitch; Overture height not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
