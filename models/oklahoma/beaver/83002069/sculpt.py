#!/usr/bin/env python3
"""Knowles Grain Elevator (83002069), U.S. 64, Knowles.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1913 wooden-frame grain elevator, corrugated sheet metal, extended stepped gabled loft roof, north loft open loading-bay window, north door/metal loading spout/window at loft base, single windows E/W/S loft, south lean-to unloading shed, open double doors E+W, east single-story machinery lean-to, horizontal support planks bolted to walls; photo: tall headhouse, stepped roofs, round bin east, spout.
MATCH: exact-name candidate 'Knowles Grain Elevator' score 25 (name-sim 1.00) but 247.6 m NW of NRHP point (point apparently town/road location); no nearer named candidate; identity_held name-reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 13.0m, v north depth 9.0m, centre offset (0.0,0.0) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002069"; NAME="Knowles Grain Elevator"; GERS="a05f6b8f-174a-4030-a55d-6be716db26ff"
ANG=0.0; EAVE=9.0; TOTAL=15.5; W=13.0; D=9.0; CU=0.0; CV=0.0
WALL=[0.68, 0.64, 0.58, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-100.19451265,36.87565858)
FOOTPRINTS=[
 {'gersId': 'a05f6b8f-174a-4030-a55d-6be716db26ff', 'version': 1, 'outline': [[-100.1946528, 36.875658], [-100.194505, 36.8755786], [-100.194477, 36.8756121], [-100.1944718, 36.8756093], [-100.1944325, 36.875656], [-100.1944038, 36.8756406], [-100.194381, 36.8756678], [-100.1945049, 36.8757343], [-100.1945523, 36.8756778], [-100.1945727, 36.8756888], [-100.1945803, 36.8756798], [-100.1946177, 36.8756999], [-100.1946528, 36.875658]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ca840431750c59c08a3db48f15704240257a19c5720c59c0ea09a6f512704240c0b4a84f720c59c0aebdaa0e14704240a23fd939720c59c067c92df713704240e4310395710c59c0e945ed7e15704240f6cda21c710c59c06006befd14704240af7d01bd700c59c08494e9e1157042405a1aaec4720c59c0233ec10f1870424024777d8b730c59c0a76acc351670424071cc0de1730c59c09bbc129216704240893cee00740c59c04862934616704240412ecc9d740c59c024ce2fef16704240ca840431750c59c08a3db48f15704240",-100.19451265,36.87565858)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,11.2,axis='u',over=0.3)
    s.box(CU-4.2,CU+0.5,CV-3.2,CV+3.2,9.0,14.2,mat='wall')
    s.roof_gable(CU-4.2,CU+0.5,CV-3.2,CV+3.2,14.2,TOTAL,axis='v',over=0.25)
    # loft windows on the narrower headhouse faces themselves (not floating on main plane)
    HF=((CU-4.2,CV-3.2),(CU+0.5,CV-3.2)); HB=((CU+0.5,CV+3.2),(CU-4.2,CV+3.2))
    s.win(HF,0.5,1.1,10.6,12.2); s.win(HB,0.5,1.1,10.6,12.2)
    s.win(((CU-4.2,CV+3.2),(CU-4.2,CV-3.2)),0.5,0.9,10.6,12.0)
    s.win(F,0.42,1.0,0.05,2.3,'door'); s.win(F,0.42,0.9,7.4,8.6)
    s.win(Bk,0.42,1.0,0.05,2.3,'door'); s.win(Bk,0.42,0.9,7.4,8.6)
    for seg in (Lf,Rt): s.win(seg,0.5,2.2,0.05,3.0,'door'); s.win(seg,0.5,0.9,7.4,8.6)
    # east round bin pulled in/smaller so it attaches within footprint bbox
    s.cyl(U1+0.7,CV,1.9,0,9.6,mat='wall',seg=14)
    s.cone(U1+0.7,CV,2.05,9.6,11.0,mat='roof',seg=14)
    s.box(U0+1.5,U1-2.0,V0-1.4,V0,0,3.2,mat='wall'); s.roof_shed_v(U0+1.5,U1-2.0,V0-1.4,V0,2.7,3.5)
    s.win(((U0+1.5,V0-1.4),(U1-2.0,V0-1.4)),0.5,1.6,0.05,2.4,'door')
    s.box(U1,U1+1.1,CV-2.6,CV+0.2,0,3.0,mat='wall')
    for h in (2.4,4.8,7.2): s.band(U0,U1,V0,V1,h,h+0.18,mat='accent',off=0.06)
    # loading spout on north face below loft loading-bay window/door
    s.box(CU-2.1,CU-1.6,V1,V1+1.7,4.4,4.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 15.5m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
