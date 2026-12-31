#!/usr/bin/env python3
""" Bartlett, Josiah, House (71000050), Main St., Kingston.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1774 Josiah Bartlett, 2.5-story frame clapboard 49x35ft 5x2 bays, 2 interior chimneys ridge gable, 6/6 sash louvered blinds, early-19th 2-story wing 20x39ft southwest rear + 1-story porch south (outside chosen main footprint, flagged), Greek Revival giant corner pilasters, cornices first-floor front/side, entrance pilasters/cornice center east, square porch columns, attached barn rear wing. Photos viewed east/south: white 5-bay gable, chimneys, wing/barn left rear.
MATCH: assumptive identity_held: REJECTED top f89b1804 421.7m2 score74.2 dist12.5 - oversize merged/east complex crossing toward Main St, not 49x35ft house; chosen fdbd2272 152.9m2 score52.5 dist17.5 rectangle 15.3x9.9m matching 49x35ft main block west of Main St; wing/barn not in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 68deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="71000050"; NAME="Bartlett, Josiah, House"; GERS="fdbd2272-cebb-417c-a0f4-e8378c72aa92"
ANG=68; EAVE=6.4; TOTAL=9.6
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.5, 0.3, 0.24, 1]; TEXTURE="clapboard"  # accent=brick (stage5)
ANCHOR=(-71.0552288750,42.9357872750)
FOOTPRINTS=[{'gersId': 'fdbd2272-cebb-417c-a0f4-e8378c72aa92', 'version': 4, 'outline': [[-71.0551358, 42.9358356], [-71.055248, 42.9358697], [-71.0553219, 42.9357389], [-71.0552098, 42.9357049], [-71.0551358, 42.9358356]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000af754e5887c351c05d370076c9774540d84ae82e89c351c09e680d94ca7745402ad0dd648ac351c0298cd24ac6774540cc5aaf8e88c351c07d1a9c2dc5774540af754e5887c351c05d370076c9774540",-71.0552288750,42.9357872750)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7.6,7.6,-4.9,4.9,0,EAVE)
    s.roof_gable(-7.6,7.6,-4.9,4.9,EAVE,9.6,axis='u',over=0.35)
    # documented complex beyond the main-block footprint (stage5): 20x39 ft 2-story SW wing,
    # attached rear barn, 1-story south porch. Modelled at nomination size; footprint fit stays capped.
    s.walls(-7.4,-1.3,-16.8,-4.9,0,5.8)
    s.roof_gable(-7.4,-1.3,-16.8,-4.9,5.8,8.2,axis='v',over=0.3)
    s.walls(-6.8,-1.9,-24.0,-16.8,0,4.2)
    s.roof_gable(-6.8,-1.9,-24.0,-16.8,4.2,6.8,axis='v',over=0.3)
    s.box(-7.6,-0.5,4.9,6.6,3.05,3.3,mat='roof')  # south porch roof on square columns
    for _u in (-7.2,-5.0,-2.8,-0.9): s.box(_u-0.11,_u+0.11,6.25,6.47,0.3,3.05,mat='trim')

    F=((-7.6,4.9),(7.6,4.9)); Bk=((7.6,-4.9),(-7.6,-4.9)); E=((7.6,-4.9),(7.6,4.9)); W=((-7.6,4.9),(-7.6,-4.9))
    s.win(F,0.5,1.25,0.5,3.0,'door')
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,1.0,1.0,3.3,mat='roof'); s.win(F,t,1.0,3.9,6.0,mat='roof')
    s.win(F,0.5,1.0,3.9,6.0,mat='roof')
    for t in (0.28,0.72):
        s.win(E,t,1.0,1.0,3.3,mat='roof'); s.win(E,t,1.0,3.9,6.0,mat='roof'); s.win(W,t,1.0,1.0,3.3,mat='roof'); s.win(W,t,1.0,3.9,6.0,mat='roof'); s.win(Bk,t,1.0,1.0,3.3,mat='roof')
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(Bk,t,1.0,3.9,6.0,mat='roof')
    for seg in (((-7.4,-16.8),(-7.4,-4.9)),((-1.3,-4.9),(-1.3,-16.8))):  # wing side windows, regular rhythm
        for t in (0.18,0.42,0.66,0.88): s.win(seg,t,0.95,1.0,3.1,mat='roof'); s.win(seg,t,0.95,3.7,5.5,mat='roof')
    s.win(((-6.8,-24.0),(-1.9,-24.0)),0.5,2.4,0.2,3.4,'door')  # barn doors, rear gable
    for t in (0.25,0.75): s.win(((-6.8,-24.0),(-6.8,-16.8)),t,0.85,1.2,2.9,mat='roof')

    s.band(-7.6,7.6,-4.9,4.9,6.05,6.4,mat='trim',off=0.1)
    for u in (-7.45,7.45):
        for v in (-4.75,4.75): s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,6.4,mat='trim')
    for t in (0.1,0.3,0.7,0.9):
        u=-7.6+15.2*t; s.box(u-0.7,u+0.7,4.9,5.18,3.42,3.68,mat='trim')
    s.box(-0.95,0.95,4.9,5.3,3.1,3.5,mat='trim')
    s.chimney(-4.2,0,8.2,10.6,w=1.0,mat='accent'); s.chimney(4.2,0,8.2,10.6,w=1.0,mat='accent')
    s.steps(F,0.5,w=1.9,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
