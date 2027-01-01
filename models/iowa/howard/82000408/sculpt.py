#!/usr/bin/env python3
"""South Ward School, 500 S. Elm St., Cresco (82000408). 1896, James Byrne,
2.5-storey brick on raised limestone basement, hipped roof, Late Victorian/
Romanesque, stone string courses, brick arcades, sets of five windows
(nomination text via NPS search index; pdfhost 503 on 2026-12-31).
DEMOLISHED mid-1980s, removed from NRHP 2019, replaced by Elm St Apartments
(photo viewed). REASSIGNED from index match 153cfafb (106 m2 house) to
370b73e9 (201 m2, 10x20 m successor apartment on the site); documented school
modelled on that anchor. footprintProblem: demolished. Held pending judge.
u east-ish, v north-ish (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '370b73e9-a212-412a-b2f5-da5eacc79007', 'version': 4, 'outline': [[-92.1172451, 43.3671388], [-92.1172407, 43.3673231], [-92.1173625, 43.3673247], [-92.1173669, 43.3671403], [-92.1172451, 43.3671388]]},
]
import math, sys
from pathlib import Path
REF="82000408"; NAME="South Ward School"; GERS="370b73e9-a212-412a-b2f5-da5eacc79007"
ANG=0; EAVE=9.0; TOTAL=14.2
WALL=[0.5, 0.27, 0.19, 1]; ROOF=[0.24, 0.24, 0.26, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-92.1173038, 43.36723172)
WKB="01030000000100000005000000718797f1800757c0dd8b7967feae4540a61023df800757c05dc87e7104af4540b7d100de820757c0aac1ea7e04af4540814875f0820757c096c50e74feae4540718797f1800757c0dd8b7967feae4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-5,5,-9.5,9.5,0,1.7,mat="trim")                   # raised limestone basement
    s.walls(-5,5,-9.5,9.5,1.7,9.0)
    s.roof_hip(-5,5,-9.5,9.5,9.0,11.3,3.6)  # lower hip (photo)
    s.walls(-6.4,-5,-3.0,3.0,0,9.6)                          # projecting entrance pavilion
    s.roof_hip(-6.4,-5,-3.0,3.0,9.6,10.7,1.2)
    s.walls(-6.2,-4.6,-1.5,1.5,9.6,12.4,mat="trim")          # enclosed clapboard bell tower
    s.pyramid(-5.4,0,1.05,1.75,12.4,13.9,mat="roof")
    s.cyl(-5.4,0,0.12,13.8,14.2,mat="trim",seg=8)
    s.chimney(0,5.5,10.5,12.6,w=0.9); s.chimney(0,-5.5,10.5,12.6,w=0.9)
def openings(s):
    W=((-5,9.5),(-5,-9.5)); E=((5,-9.5),(5,9.5))
    for seg in (W,E):                                         # sets of five windows
        for v in (-7.6,-6.4,-5.2,-4.0,-2.8,2.8,4.0,5.2,6.4,7.6):
            t=(9.5-v)/19 if seg is W else (v+9.5)/19
            s.win(seg,t,0.85,5.7,8.3,kind="rect"); s.win(seg,t,0.85,2.5,4.9,kind="rect")
            s.win(seg,t,0.7,0.45,1.35)
    for seg in (((-5,9.5),(5,9.5)),((5,-9.5),(-5,-9.5))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,0.95,5.7,8.3,kind="rect"); s.win(seg,t,0.95,2.5,4.9,kind="rect")
    P=((-6.4,3.0),(-6.4,-3.0))
    s.win(P,0.5,2.6,1.2,4.8,kind="door")                      # wide Romanesque entrance arch (regularised)
    for seg in (((-6.2,1.5),(-6.2,-1.5)),((-4.6,-1.5),(-4.6,1.5)),((-6.2,1.5),(-4.6,1.5)),((-4.6,-1.5),(-6.2,-1.5))):
        s.win(seg,0.5,0.95,10.7,12.0)                         # belfry openings, regular
    for t in (0.3,0.5,0.7): s.win(P,t,0.85,5.7,8.3,kind="rect")
    s.dormer(-3.4,-5.2,"W",9.6,w=1.1,h=1.3); s.dormer(-3.4,5.2,"W",9.6,w=1.1,h=1.3)
    s.dormer(3.4,-5.2,"E",9.6,w=1.1,h=1.3); s.dormer(3.4,5.2,"E",9.6,w=1.1,h=1.3)
def refine(s):
    s.band(-5,5,-9.5,9.5,1.55,1.85,mat="trim"); s.band(-5,5,-9.5,9.5,5.15,5.45,mat="trim")
    s.band(-5,5,-9.5,9.5,8.55,9.0,mat="trim")                 # stone string courses/cornice
    s.band(-6.4,-5,-3.0,3.0,9.1,9.6,mat="trim"); s.brackets(((-5,9.5),(-5,-9.5)),9.0,n=14); s.brackets(((5,-9.5),(5,9.5)),9.0,n=14)  # corbelled cornice
    s.steps(((-6.4,3.0),(-6.4,-3.0)),0.5,w=3.2,top=1.2,n=5)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF / Wikimedia Commons")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
