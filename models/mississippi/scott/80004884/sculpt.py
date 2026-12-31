#!/usr/bin/env python3
"""US Post Office--Forest (80004884), 119 Second St., Forest.
Evidence: Colonial Revival brick post office, raised basement, one full story with wooden frieze and denticulated cornice, standing-seam metal hip roof over lobby (flat rear), square two-stage wooden cupola with circular openings, pilasters, peaked metal roof and weathervane, five-bay facade window-window-door-window-window, Tuscan-column doorway, 12/12 sash with limestone lintels/sills. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, area 365.4 m2, OSM+ML sources. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 19, 17, 5.6, 'hip')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='80004884'; NAME='US Post Office--Forest'; GERS='58f4f808-f4de-4808-a16b-5bc33b33e1a0'
ANG=0; EAVE=5.6; TOTAL=9.7; W=19; D=17
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE='brick'  # dark glass
ANCHOR=(-89.4727699,32.3628414)
FOOTPRINTS=[
 {'gersId': '58f4f808-f4de-4808-a16b-5bc33b33e1a0', 'version': 2, 'outline': [[-89.4726556, 32.3629154], [-89.4728621, 32.3629349], [-89.4728842, 32.3627674], [-89.4726777, 32.362748], [-89.4726556, 32.3629154]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005c1146fd3f5e56c07d1b0703742e404025c1655f435e56c0dc099ba6742e4040e37217bc435e56c0098783296f2e40401bc3f759405e56c03f58c6866e2e40405c1146fd3f5e56c07d1b0703742e4040',-89.4727699,32.3628414)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-9.5,9.5,-8.5,8.5,0,5.6)
    # Stage-5: hip roof over the lobby only; flat rear work area with parapet
    s.roof_hip(-9.5,9.5,0.5,8.5,5.6,7.9,inset=4.0,over=0.4)
    s.box(-9.35,9.35,-8.35,0.65,5.6,5.9,mat="roof"); s.band(-9.5,9.5,-8.5,0.5,5.6,6.05,mat="wall",off=0.08)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-9.5,8.5),(9.5,8.5)); Bk=((9.5,-8.5),(-9.5,-8.5))
    Lf=((-9.5,-8.5),(-9.5,8.5)); Rt=((9.5,8.5),(9.5,-8.5))
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,1.0,1.25,4.65,'rect')  # tall 12/12 sash, dark glass
    for t in [0.14,0.38,0.62,0.86]: s.win(Lf,t,0.95,1.25,4.65); s.win(Rt,t,0.95,1.25,4.65)
    for t in [0.25,0.5,0.75]: s.win(Bk,t,0.95,1.6,4.2)
    # Details (porch, chimneys, documented features)
    s.box(-0.85,0.85,3.6,5.3,7.35,8.7,mat="trim")  # smaller, raised two-stage cupola
    s.win(((-0.85,5.3),(0.85,5.3)),0.5,0.52,7.85,8.5,"disc")
    s.win(((0.85,3.6),(0.85,5.3)),0.5,0.52,7.85,8.5,"disc"); s.win(((-0.85,5.3),(-0.85,3.6)),0.5,0.52,7.85,8.5,"disc")
    s.pyramid(0,4.45,1.02,1.02,8.7,9.7,mat="roof")
    s.column(0,4.45,9.7,10.35,0.04,mat="accent")  # weathervane
    s.band(-9.5,9.5,-8.5,8.5,0,0.95,mat="trim",off=0.13)  # raised basement
    s.band(-9.5,9.5,-8.5,8.5,5.12,5.6,mat="trim",off=0.15)  # frieze/cornice
    s.brackets(((-9.5,8.5),(9.5,8.5)),5.14,n=18)  # denticulation
    s.column(-1.15,8.95,0.7,3.25,0.17); s.column(1.15,8.95,0.7,3.25,0.17)  # Tuscan doorway
    s.box(-1.55,1.55,8.5,9.2,3.25,3.55,mat="trim")
    s.steps(((-9.5,8.5),(9.5,8.5)),0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
