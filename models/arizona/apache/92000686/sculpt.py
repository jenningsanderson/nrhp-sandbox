#!/usr/bin/env python3
"""Butterfly Lodge (92000686), Forest Rd. 245 E of AZ 373, Apache NF, Greer.
Evidence: Butterfly Lodge log cabin, exterior 40 ft 10 in x 32 ft 6 in, shorter front side facing southwest, original 18x24 ft log cabin with inside chimney at east end, bark-on hewn logs, plank/slab shed additions, simple gable roof (tar paper historically, later light covering in photo), front porch with railing, strip of front windows, decorative door trim, deer skull at gable apex historically (not modelled). Photo viewed.
MATCH: score 32.5, dist 7.5 m, area 161.1 m2 (13.7x11.9 m incl. porch/overhang), margin 0.5 over 113.9 m2 rival at 8.0 m; chosen on nearest/top score and plan ratio closer to documented 12.45x9.9 m. Identity_held: near-tied rival footprint NE.
Frame: u width 12.45 m at 44.8 deg, v depth 9.9 m, centre offset (0,0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000686"; NAME="Butterfly Lodge"; GERS="a9175eb2-4985-4d6c-840f-811d20ae8c9c"
ANG=44.8; EAVE=3.1; TOTAL=5.1; W=12.45; D=9.9; OU=0; OV=0
WALL=[0.38, 0.28, 0.2, 1]; ROOF=[0.28, 0.32, 0.28, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="clapboard"  # stage-5 : dark tar/green-asphalt roof
ANCHOR=(-109.449745,34.01878625)
FOOTPRINTS=[
 {'gersId': 'a9175eb2-4985-4d6c-840f-811d20ae8c9c', 'version': 4, 'outline': [[-109.449843, 34.018781], [-109.449752, 34.018705], [-109.449647, 34.018792], [-109.449738, 34.018867], [-109.449843, 34.018781]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000069554b3aca5c5bc0a164726a67024140e1d39cbcc85c5bc0c6a2e9ec64024140a6ef3504c75c5bc095b6b8c6670241402e71e481c85c5bc0a0fcdd3b6a02414069554b3aca5c5bc0a164726a67024140",-109.449745,34.01878625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-3.5,4.5,-D2-2.2,-D2,0,2.6)
    s.roof_shed_v(-3.5,4.5,-D2-2.2,-D2,2.45,3.05,over=0.2)
    # Stage 2: openings/features
    # stage-5: documented front elevation -- door near south corner + row of
    # four horizontal windows (Lf t=0 is the south end)
    s.win(Lf,0.1,0.9,0.15,2.05,'door')
    for t in (0.34,0.52,0.7,0.88): s.win(Lf,t,1.15,1.55,2.35)
    # stage-5: shed addition front no longer blank -- two casements (documented
    # NW-addition front) on its south wall
    shed=(( -3.5,-D2-2.2),(4.5,-D2-2.2))
    s.win(shed,0.3,0.95,1.15,2.35); s.win(shed,0.7,0.95,1.15,2.35)
    for t in (0.25,0.55,0.85):
        s.win(F,t,1.05,1.15,2.55); s.win(Bk,t,1.05,1.15,2.55)
    s.win(Rt,0.5,1.0,1.15,2.55)
    # Stage 3: materials/refinement
    s.box(-W2-1.9,-W2,-D2+0.4,D2-0.4,0.35,0.52,mat='trim')
    s.rail(((-W2-1.8,-D2+0.5),(-W2-1.8,D2-0.5)),0.52,1.35,n=9)
    for dv in (-D2+0.6,0,D2-0.6): s.column(-W2-1.75,dv,0.52,2.95,0.08)
    s.box(-W2-2.0,-W2+0.1,-D2+0.3,D2-0.3,2.95,3.12,mat='roof')
    s.chimney(4.9,0,4.2,6.0,0.75)
    s.steps(Lf,0.1,w=1.5,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1 m/total 5.1 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
