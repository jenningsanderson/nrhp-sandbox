#!/usr/bin/env python3
"""Burmister/Timerhoff House (78003219), 116 S. Mt. Vernon, Prescott.
Evidence: 1899 Queen Anne/Neoclassical wood house ~30x50ft, asymmetrical, central hipped roof with secondary gables/dormers, full front porch with pediment over entry and classical columns, horizontal siding, tall windows, brick chimney. Inventory text + front photo viewed.
MATCH: Rejected nearest 196.2m2 north neighbour (Hawkins claim/size); chose 116.4m2 candidate whose 14.2x8.5m plan matches 30x50ft and latitude ordering vs 122 S Mt Vernon. identity_held reassigned. GERS e15724dd-0330-44c7-b0fe-9b41571038c8 v1 score 28.0 dist 12.0m area 116.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=9.1m at 180deg, v depth 15.2m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003219"; NAME='Burmister/Timerhoff House'; GERS="e15724dd-0330-44c7-b0fe-9b41571038c8"
ANG=180; EAVE=6.2; TOTAL=9.8; W=9.1; D=15.2; CU=0; CV=0
WALL=[0.76, 0.72, 0.64, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.22, 0.24, 0.22, 1]; TEXTURE="siding"
ANCHOR=(-112.46349750,34.54141950)
FOOTPRINTS=[{'gersId': 'e15724dd-0330-44c7-b0fe-9b41571038c8', 'version': 1, 'outline': [[-112.463422, 34.541381], [-112.46342, 34.541456], [-112.463573, 34.541458], [-112.463575, 34.541383], [-112.463422, 34.541381]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cd8fbfb4a81d5cc080d6fcf84b454140fd135caca81d5cc08a1c226e4e454140c093162eab1d5cc02b14e97e4e454140910f7a36ab1d5cc021cec3094c454140cd8fbfb4a81d5cc080d6fcf84b454140",-112.46349750,34.54141950)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,2.8,over=0.55)
    # Stage 2 openings/features on modelled walls
    for t in (0.22,0.78): s.win(F,t,1.25,1.1,3.0); s.win(F,t,1.25,4.2,6.0)
    s.win(F,0.5,1.2,0.25,2.95,'door')
    for t in (0.25,0.55,0.85): s.win(Lf,t,1.1,1.1,3.0); s.win(Rt,t,1.1,1.1,3.0)
    # Stage 3 materials/refinement
    # full front porch attached to front wall, pediment over entry
    s.box(u0,u1,v1,v1+2.4,0,0.45,mat='trim')
    for u in (u0+0.4,-1.6,1.6,u1-0.4): s.column(u,v1+2.1,0.45,3.5,0.13)
    s.roof_shed_v(u0-0.3,u1+0.3,v1-0.2,v1+2.7,4.0,3.5,over=0.2)
    s.roof_gable(-1.8,1.8,v1,v1+2.7,4.0,5.1,axis='v',over=0.2)  # entry pediment
    s.rail(((u0+0.3,v1+2.25),(u1-0.3,v1+2.25)),0.45,1.25,n=11)
    s.dormer(0,v1-1.0,'N',7.0,w=1.7,h=1.5,depth=1.5)
    s.roof_gable(1.8,u1,v1-6,v1,EAVE,TOTAL-0.7,axis='v',over=0.4)  # secondary front gable
    s.chimney(-2.5,-3,7.6,10.3,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
