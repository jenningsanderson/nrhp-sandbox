#!/usr/bin/env python3
"""Porterville General Store (06000195), Old MS 45, Porterville.
Evidence: 1913 wood-frame general store, brick foundation, corrugated-tin gable roof, full-width west porch/porte-cochere on wood posts, central double-leaf 10-light doors flanked by paired 18-pane windows, two-story rear bank/post-office section, one-story rear storage with shed roof. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, area 551.3 m2; 47.7 m long footprint spans store+rear sections. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 90deg, +v toward front (180deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 14, 13, 18, 4.6, 'gable_v'), (0, -2, 12, 14, 6.8, 'gable_v'), (0, -16, 12, 14, 3.8, 'shed')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='06000195'; NAME='Porterville General Store'; GERS='76bb7ffb-f3d0-4222-9d2b-8f9422aeb808'
ANG=90; EAVE=4.6; TOTAL=8.4; W=13; D=18
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-88.4718105,32.6880400)
FOOTPRINTS=[
 {'gersId': '76bb7ffb-f3d0-4222-9d2b-8f9422aeb808', 'version': 4, 'outline': [[-88.472065, 32.687996], [-88.471561, 32.687979], [-88.471556, 32.688084], [-88.47206, 32.688101], [-88.472065, 32.687996]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000085251e50361e56c0b0e3bf40105840406b44300e2e1e56c0daaa24b20f584040e38e37f92d1e56c05073f22213584040fc6f253b361e56c026ac8db11358404085251e50361e56c0b0e3bf4010584040',-88.4718105,32.6880400)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-6.5,6.5,5.0,23.0,0,4.6)
    s.roof_gable(-6.5,6.5,5.0,23.0,4.6,8.4,axis='v',over=0.35)
    s.walls(-6.0,6.0,-9.0,5.0,0,6.8)
    s.roof_gable(-6.0,6.0,-9.0,5.0,6.8,9.0,axis='v',over=0.35)
    s.walls(-6.0,6.0,-23.0,-9.0,0,3.8)
    s.roof_shed_v(-6.0,6.0,-23.0,-9.0,3.0,4.3999999999999995,over=0.3)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-6.5,23.0),(6.5,23.0)); Bk=((6.5,5.0),(-6.5,5.0))
    Lf=((-6.5,5.0),(-6.5,23.0)); Rt=((6.5,23.0),(6.5,5.0))
    s.win(F,0.5,1.9,0.15,2.9,"door")  # central double-leaf doors
    for t in (0.125,0.21,0.79,0.875): s.win(F,t,0.95,0.9,3.6)  # paired 18-pane storefront windows
    # Stage-5: documented small high transom/breeze windows, five one side, six the other
    for t in [0.1,0.3,0.5,0.7,0.9]: s.win(Lf,t,0.9,3.35,4.25)
    for t in [0.083,0.25,0.417,0.583,0.75,0.917]: s.win(Rt,t,0.9,3.35,4.25)
    s.win(Lf,0.5,1.1,0.15,2.5,"door"); s.win(Rt,0.5,1.1,0.15,2.5,"door")  # side doors
    s.box(-7.0,-6.5,11.5,16.5,2.65,2.82,mat="roof"); s.box(6.5,7.0,11.5,16.5,2.65,2.82,mat="roof")  # door awnings
    for t in [0.167, 0.5, 0.833]: s.win(((-6.0,5.0),(6.0,5.0)),t,1.0,1.0,6.00)
    for t in [0.167, 0.5, 0.833]: s.win(((-6.0,-9.0),(6.0,-9.0)),t,1.0,1.0,3.00)
    # Details (porch, chimneys, documented features)
    s.box(-6.5,6.5,23.0,25.0,0.25,0.5,mat="trim")  # porch deck
    s.roof_shed_v(-6.5,6.5,23.0,25.0,3.6,2.7,over=0.3)
    for i in range(5): s.column(-6.5+13*i/4,24.75,0.5,3.1,0.15)
    for b in range(4):  # X-braced porte-cochere bays (stepped diagonals)
        u0=-6.5+13*b/4
        for k in range(4):
            s.box(u0+0.35+k*0.62,u0+0.62+k*0.62,24.66,24.84,0.75+k*0.52,1.05+k*0.52,mat="trim")
            s.box(u0+0.35+k*0.62,u0+0.62+k*0.62,24.66,24.84,2.55-k*0.52,2.85-k*0.52,mat="trim")
    for u in (-4.2,4.2):  # gas pumps under the porte-cochere
        s.box(u-0.28,u+0.28,23.9,24.35,0.5,1.85,mat="accent"); s.cyl(u,24.12,0.2,1.85,2.15,mat="trim")
    s.steps(((-6.5,25.0),(6.5,25.0)),0.5,w=2.4,top=0.5,n=3)
    s.chimney(-6,-2,5.2,7.6,0.8,mat="accent"); s.chimney(0,14,7.4,9.2,0.8,mat="accent")  # both chimneys
    s.box(-2.2,2.2,23.0,23.12,3.5999999999999996,4.1499999999999995,mat="accent")  # sign band, lettering not modelled
    s.brackets(((-6.5,23.0),(6.5,23.0)),4.449999999999999,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
