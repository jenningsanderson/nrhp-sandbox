#!/usr/bin/env python3
"""S.P.M.D.T.U. Concilio Superior (01000322), 603 Main St., Antonito.
Evidence (text+photos): 1925 Hispano fraternal hall 54x127ft, 20ft adobe stucco walls, concrete foundation, parapet obscuring gabled east facade, metal Pro-Panel front-gable roof exposed rafters, 2 adobe chimneys, east facade 4 pilasters ball finials 3 bays recessed entry, painted lettering (not modelled). Photo 1 viewed: white hall, parapet front, long side.
MATCH: nearest 7.8m; Palace Hotel same candidate rejected for Palace (named footprint used there); chosen GERS a6cf7122-0eb5-4b03-95dd-00bfc57302bc v4 score32.2 dist7.8m area436.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.5m at 89.4deg, v depth 34.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01000322'; NAME='S.P.M.D.T.U. Concilio Superior'; GERS='a6cf7122-0eb5-4b03-95dd-00bfc57302bc'
ANG=89.4; EAVE=6.1; TOTAL=8.5; W=12.5; D=34.7
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.35, 0.35, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe/stucco'
ANCHOR=(-106.009186525, 37.0764512)
FOOTPRINTS=[{"gersId":'a6cf7122-0eb5-4b03-95dd-00bfc57302bc',"version":4,"outline":[[-106.0089921, 37.0763929], [-106.0089907, 37.0765063], [-106.0093809, 37.0765095], [-106.0093824, 37.0763961], [-106.0089921, 37.0763929]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000008db995393805ac0c492173ec7894240f69dba4d93805ac00f385cf5ca89424040ad58b299805ac0aa2a3410cb8942401d4aa3b899805ac05e85ef58c789424008db995393805ac0c492173ec7894240',-106.009186525,37.0764512)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.5,axis="v",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,5.65,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,5.65,"rect")
    s.win(Bk,0.12,1.05,0.9,5.65,"rect")
    s.win(Bk,0.88,1.05,0.9,5.65,"rect")
    s.win(Lf,0.18,1.0,0.9,5.65,"rect"); s.win(Rt,0.18,1.0,0.9,5.65,"rect")
    s.win(Lf,0.308,1.0,0.9,5.65,"rect"); s.win(Rt,0.308,1.0,0.9,5.65,"rect")
    s.win(Lf,0.436,1.0,0.9,5.65,"rect"); s.win(Rt,0.436,1.0,0.9,5.65,"rect")
    s.win(Lf,0.564,1.0,0.9,5.65,"rect"); s.win(Rt,0.564,1.0,0.9,5.65,"rect")
    s.win(Lf,0.692,1.0,0.9,5.65,"rect"); s.win(Rt,0.692,1.0,0.9,5.65,"rect")
    s.win(Lf,0.82,1.0,0.9,5.65,"rect"); s.win(Rt,0.82,1.0,0.9,5.65,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(4.5,-0.4),(5.2,-0.4),(5.2,0.4),(4.5,0.4)],6.3,9.1,mat="wall",cap="trim")  # chimney
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 8.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
