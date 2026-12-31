#!/usr/bin/env python3
"""Dey Building (99000448), 3 N. Glasgow, Rico.
Evidence: Two-story two-part commercial block, Romanesque Revival, 25x82ft rectangular plan, basement rear access; asphalt flat roof pitches slightly rear; rubble sandstone foundation/basement/north/west/south walls, east facade coursed rough-faced red sandstone; east parapet rises to central open gable carved 1892 flanked by gable shoulders/cornice projections; second floor two sets paired semicircular-arched windows radiating voussoirs 1/1; first floor recessed entry storefront angled windows (rebuilt).
MATCH: nearest score24.3 dist15.7m area157m2 19.6x8.0m; width matches 25ft, length short of 82ft (25m) so footprint truncated/partial; 959m2 candidate south rejected merged. Assumptive <=25m, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.6m at 90deg, v depth 19.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000448"; NAME="Dey Building"; GERS="eb934fcc-6fef-4f17-a9aa-4124096f260b"
ANG=90; EAVE=7.6; TOTAL=8.8; W=7.6; D=19.0; CX=0; CY=0
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.8, 0.7, 0.58, 1]; TEXTURE="stone"
ANCHOR=(-108.031814,37.692491000000004)
FOOTPRINTS=[
 {'gersId': 'eb934fcc-6fef-4f17-a9aa-4124096f260b', 'version': 2, 'outline': [[-108.031703, 37.692527], [-108.031925, 37.692527], [-108.031925, 37.692455], [-108.031703, 37.692455], [-108.031703, 37.692527]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d80b056c07025bc06a4c88b9a4d8424030bb270f0b025bc06a4c88b9a4d8424030bb270f0b025bc0d1798d5da2d84240d80b056c07025bc0d1798d5da2d84240d80b056c07025bc06a4c88b9a4d84240",-108.031814,37.692491000000004)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,7.6)
    s.box(X0-0.12,X1+0.12,Y0-0.12,Y1+0.12,7.6,7.88,mat='roof')
    s.band(X0,X1,Y0,Y1,7.25,7.85,mat='wall',off=0.07)
    # Stage 2: openings/features
    for t in (0.28,0.42,0.58,0.72): s.win(F,t,0.95,4.3,6.9,'arch')
    s.win(F,0.5,1.7,0.2,3.2,'door')
    for t in (0.18,0.82): s.win(F,t,1.9,0.7,3.2)
    for seg in (Lf,Rt):
        for t in (0.2,0.45,0.7,0.9): s.win(seg,t,0.95,4.3,6.7,'arch')
    s.win(Bk,0.5,1.3,0.2,2.8,'door'); s.win(Bk,0.25,1.0,4.3,6.7,'arch'); s.win(Bk,0.75,1.0,4.3,6.7,'arch')
    # Stage 3: materials/refinement
    s.box(X0-0.1,X1+0.1,Y1-0.35,Y1+0.1,7.6,8.15,mat='wall')
    s.prism([(X0+1.2,Y1-0.3),(X1-1.2,Y1-0.3),(CX,Y1-0.3)],8.15,8.8,mat='wall')
    s.band(X0,X1,Y0,Y1,3.7,4.0,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.8m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
