#!/usr/bin/env python3
"""Candler County Courthouse (80000984), Courthouse Sq., Metter.
Evidence: Text-only (Photos PDF not digitized): two-story rectangular cream-brick Neoclassical courthouse on town square, projecting Doric tetrastyle portico, oculus in pediment, four entrances open with bracketed broken pediments + center cartouche over each, small domed rectangular clock tower from center of hipped roof, cross plan/rotunda inside.
MATCH: Chosen score 90 point-in-footprint, dist 0, area 570.6m2, margin 73. Rectangle 32.6x17.6m; portico projection not in footprint, modelled projecting from front. Anchor = footprint ring vertex-mean, never NRHP point [-82.06245906399994, 32.396821302000035].
Frame: u at -3.4deg (front-facade direction), v depth; main rect u -16.3..16.3, v -8.8..8.8 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000984"; NAME='Candler County Courthouse'; GERS="50a6b84a-b6a0-4754-bce0-f8035b018992"
ANG=-3.4; EAVE=8.6; TOTAL=15.6
WALL=[0.84, 0.76, 0.6, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.32, 0.32, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-82.06245212,32.39676890)
FOOTPRINTS=[{'gersId': '50a6b84a-b6a0-4754-bce0-f8035b018992', 'version': 2, 'outline': [[-82.0622734, 32.3968392], [-82.0626197, 32.3968566], [-82.0626309, 32.3966986], [-82.0622845, 32.3966812], [-82.0622734, 32.3968392]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000491a9249fc8354c0aae27ca0cb32404076e50ef6018454c0d3197332cc32404005ce0825028454c03baf0c05c73240400ea32078fc8354c012781673c6324040491a9249fc8354c0aae27ca0cb324040",-82.06245212,32.39676890)
T,_th=uv_transform(ANG)
F=((-16.3, -8.8), (16.3, -8.8)); Bk=((16.3, 8.8), (-16.3, 8.8)); Lf=((-16.3, -8.8), (-16.3, 8.8)); Rt=((16.3, 8.8), (16.3, -8.8))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-16.3,16.3,-8.8,8.8,0,EAVE); s.roof_hip(-16.3,16.3,-8.8,8.8,EAVE,11.6,7.5,over=0.4)
    # Stage 2: openings/features
    for t in (0.10,0.24,0.76,0.90):
        s.win(F,t,1.3,1.2,3.9); s.win(F,t,1.3,5.1,7.9); s.win(Bk,t,1.3,1.2,3.9); s.win(Bk,t,1.3,5.1,7.9)
    s.win(F,0.5,2.1,0.3,4.0,'door'); s.win(Bk,0.5,2.1,0.3,4.0,'door')
    for t in (0.25,0.75): s.win(Lf,t,1.3,1.2,3.9); s.win(Lf,t,1.3,5.1,7.9); s.win(Rt,t,1.3,1.2,3.9); s.win(Rt,t,1.3,5.1,7.9)
    s.win(Lf,0.5,1.9,0.3,4.0,'door'); s.win(Rt,0.5,1.9,0.3,4.0,'door')
    # Stage 3: materials/refinement
    s.band(-16.3,16.3,-8.8,8.8,8.1,8.6,mat='trim',off=0.12)
    for u in (-5.7,-1.9,1.9,5.7): s.column(u,-11.9,0.5,8.0,0.4)
    s.box(-7.6,7.6,-12.6,-8.6,8.0,8.65,mat='trim'); s.roof_gable(-7.6,7.6,-12.6,-8.6,8.65,10.8,axis='v',over=0.25)
    s.win(((-7.6,-12.6),(7.6,-12.6)),0.5,1.45,8.85,10.3,'disc')  # pediment oculus; s.steps(F,0.5,w=5.4,top=0.5,n=3)
    for seg in (F,Bk,Lf,Rt):  # bracketed broken pediment + cartouche over each entrance
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,3.1,[(-.5,4.15),(.5,4.15),(.5,4.55),(-.5,4.55)],"trim",0.16)
        s.win(seg,0.5,0.72,4.62,5.34,'disc',mat='trim')
    s.box(-2.5,2.5,-2.1,2.1,10.5,12.9,mat='wall')  # rectangular clock tower
    s.cyl(0,0,2.25,12.9,14.05,mat='wall',seg=12); s.cyl(0,0,2.5,14.05,14.3,mat='trim',seg=12)
    s.cone(0,0,2.65,14.3,TOTAL,mat='roof',seg=12)  # dome (cone approx.)
    s.column(0,0,TOTAL,TOTAL+0.5,0.06,mat='trim')
    for seg in (((-1.4,-2.15),(1.4,-2.15)),((1.4,2.15),(-1.4,2.15)),((-2.55,1.4),(-2.55,-1.4)),((2.55,-1.4),(2.55,1.4))):
        s.win(seg,0.5,1.35,11.25,12.6,'disc')  # clock faces
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 15.6m from nomination form, photo proportion and footprint height 6.831969261169434; see README.",photo_credit="NRHP nomination Photos PDF" if "80000984" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
