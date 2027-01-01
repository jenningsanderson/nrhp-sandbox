#!/usr/bin/env python3
"""District No. 1 School (80002078), Off Co. Hwy. 7, Isanti, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1874 one-story gable-roofed school approx 26x32ft facing north, square bell tower at north end with brackets, overhanging hip roof, sawn arched trim/pendants on louvered belfry, two four-panel doors with transoms on north facade, concrete steps full width, plaque between doors, fanlight in gable, evenly spaced double-hung windows east/west/south with green shutters, chimney at south gable end (photo).
MATCH: score 38.4 dist 1.6m, margin 35.1; 8.9x9.6m vs documented 7.9x9.8m. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 8.9m, v north depth 9.6m, rooted in Overture footprint bbox 8.9x9.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002078"; NAME='District No. 1 School'; GERS="1b542cde-f432-4edc-86a7-99f181307ec6"
ANG=0.0; EAVE=3.8; TOTAL=6.2; W=8.91; D=9.57
U0=-4.46; U1=4.46; V0=-4.79; V1=4.79
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.38, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-93.44395317,45.52178910)
FOOTPRINTS=[
 {'gersId': '1b542cde-f432-4edc-86a7-99f181307ec6', 'version': 4, 'outline': [[-93.443896, 45.5217469], [-93.4438977, 45.5218324], [-93.4440103, 45.5218313], [-93.4440087, 45.5217458], [-93.443896, 45.5217469]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d0b4c4ca685c57c00a25389ac8c246404111e6d1685c57c021ff7167cbc2464094652daa6a5c57c0bcc3375ecbc24640ed6877a36a5c57c0a5e9fd90c8c24640d0b4c4ca685c57c00a25389ac8c24640",-93.44395317,45.52178910)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    s.box(-1.35,1.35,V1-2.7,V1,4.9,8.15,mat='wall'); s.pyramid(0,V1-1.35,1.75,1.75,8.15,9.55)
    # STAGE2 openings/features
    Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0)); Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0))
    for t in (0.28,0.72): s.win(Nf,t,1.05,0.35,2.75,'door')
    for f in (Ef,Wf):
     for t in (0.25,0.5,0.75): s.win(f,t,0.95,1.15,2.95)
    for t in (0.3,0.7): s.win(Sf,t,0.95,1.15,2.95)
    s.win((( -1.35,V1),(1.35,V1)),0.5,1.5,6.15,7.85,'arch')
    # STAGE3 materials/refinement
    s.win(Nf,0.5,0.7,4.35,5.05,'disc')
    s.box(-0.45,0.45,V1-0.08,V1+0.08,1.35,2.05,mat='accent')
    s.chimney(0,V0+0.75,5.5,7.2,0.65)
    s.steps(Nf,0.5,w=W-0.6,top=0.4,n=3)
    s.column(2.6,V1+1.2,0,8.8,0.04,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
