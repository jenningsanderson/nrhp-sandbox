#!/usr/bin/env python3
"""Coal Creek School (14000421), 617 Cty. Rd. 6, Meeker.
Evidence: Single-story rectangular 23x39ft stone foundation, locally quarried sandstone largely stucco-covered patches; steep gable metal roof (orig wood shingle), brick chimney at peak north; south front two doors transoms, arched window between extending into gable (1/1 with colored-glass small lights, missing), decorative ledge/brackets, south gable decorative scallop/diamond wood shingles; east/west identical three double-hung each; north two 2/2, clapboard gable. Privy/horse shed not modelled. Photos in Text PDF.
MATCH: score39.5 dist0.5m area102m2 12.7x8.0m vs text 11.9x7.0m margin30.1. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.9m at 90deg, v depth 7.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000421"; NAME="Coal Creek School"; GERS="96bb6b24-bba5-45a0-aecb-a5b25bf498af"
ANG=90; EAVE=3.7; TOTAL=6.4; W=11.9; D=7.0; CX=0; CY=0
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.48, 0.44, 0.4, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-107.817374,40.0312415)
FOOTPRINTS=[
 {'gersId': '96bb6b24-bba5-45a0-aecb-a5b25bf498af', 'version': 1, 'outline': [[-107.817327, 40.031299], [-107.817421, 40.031299], [-107.817421, 40.031184], [-107.817327, 40.031184], [-107.817327, 40.031299]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d2c8e7154ff45ac0e1b20a9b0104444012842ba050f45ac0e1b20a9b0104444012842ba050f45ac049145ad6fd034440d2c8e7154ff45ac049145ad6fd034440d2c8e7154ff45ac0e1b20a9b01044440",-107.817374,40.0312415)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,3.7)
    s.roof_gable(X0,X1,Y0,Y1,3.7,6.4,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.28,1.15,0.25,2.8,'door'); s.win(F,0.72,1.15,0.25,2.8,'door'); s.win(F,0.5,1.0,1.6,4.3,'arch')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.95,1.1,3.0)
    s.win(Bk,0.35,0.95,1.1,3.0); s.win(Bk,0.65,0.95,1.1,3.0)
    # Stage 3: materials/refinement
    s.chimney(CX,Y0+1.2,5.6,7.2,0.65)
    s.box(X0-0.4,X1+0.4,Y1,Y1+1.6,0.1,0.28,mat='trim')
    s.brackets(F,3.55,n=6)
    s.band(X0,X1,Y0,Y1,3.45,3.7,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.4m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos(in text)"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
