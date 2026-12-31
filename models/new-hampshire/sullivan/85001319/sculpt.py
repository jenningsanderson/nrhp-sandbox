#!/usr/bin/env python3
"""Purnell House (85001319), NH 10, Goshen.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. c.1830 1.5-story cape 38x28ft 5x2 bays, clapboard, fieldstone foundation, granite steps, 6/6 sash plain surrounds, central door 4-light transom, brick chimney south ridge end; ell+garage 27x22ft 3x2 bays 2/2 sash, diamond bow window south side. Photo: front+south/north side, steep gable, shutters.
MATCH: Chosen 03ee1f78 score28.6 dist11.4m area155.2m2: nomination main+ell area 99+55=154m2 exact convergence, west side NH10; assumptive identity_held (score<34). Next candidate 28.7m rejected (no size/road convergence).
Frame: u at 40.0deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001319"; NAME="Purnell House"; GERS="03ee1f78-5dbe-418c-9fc7-982ec99a9b60"
ANG=40.0; EAVE=3.3; TOTAL=6.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1588723,43.3086780)
FOOTPRINTS=[{'gersId': '03ee1f78-5dbe-418c-9fc7-982ec99a9b60', 'version': 1, 'outline': [[-72.1588147, 43.3087685], [-72.1589163, 43.3087197], [-72.1588695, 43.3086768], [-72.1589671, 43.3086235], [-72.1589305, 43.3085851], [-72.1587354, 43.3086945], [-72.1588147, 43.3087685]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f0a721052a0a52c07ac4e8b985a7454049d345af2b0a52c0c2908b2084a745403db5faea2a0a52c05884acb882a74540f5e857842c0a52c077a38ff980a7454090f5d4ea2b0a52c0364470b77fa74540ebed85b8280a52c040fa264d83a74540f0a721052a0a52c07ac4e8b985a74540",-72.1588723,43.3086780)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10,1.6,-4.8,3.7,0,3.3); s.roof_gable(-10,1.6,-4.8,3.7,3.3,6.2,axis='u',over=.35)
    s.walls(1.6,9.8,-5.5,1.2,0,2.9); s.roof_gable(1.6,9.8,-5.5,1.2,2.9,5.2,axis='u',over=.3)
    F=((-10,-4.8),(1.6,-4.8))
    for u in (-8.8,-6.5,-1.9,0.4): s.win(F,(u+10)/11.6,.85,.9,2.45)
    s.win(F,5.8/11.6,1.0,0,2.35,'door'); s.win(F,5.8/11.6,1.0,2.4,2.75)
    for t in (.3,.7):
        s.win(((-10,3.7),(-10,-4.8)),t,.8,.9,2.4); s.win(((-10,3.7),(-10,-4.8)),t,.7,3.7,5.0)
        s.win(((1.6,-4.8),(1.6,3.7)),t,.8,.9,2.4)
    E=((1.6,-5.5),(9.8,-5.5))
    s.win(E,(3.2-1.6)/8.2,.8,.9,2.3)  # ell front window; bay at u=8.2 replaced by bow below
    s.win(E,4.1/8.2,.95,0,2.2,'door')
    for t in (.25,.5,.75): s.win(((-10,3.7),(1.6,3.7)),t,.85,.9,2.45)
    s.chimney(-9.3,-0.55,5.2,7.0,.8,mat='accent')
    s.band(-10,1.6,-4.8,3.7,0,.55,mat='accent',off=.07)
    s.steps(F,5.8/11.6,w=1.7,top=.45,n=3)
    # Stage 5: diamond bow window moved to ell south/front side (was box on main south end), faceted projection
    s.prism([(7.4,-5.5),(9.0,-5.5),(8.7,-6.05),(7.7,-6.05)],0.75,2.35,mat='accent',cap='trim')
    s.win(((7.7,-6.05),(8.7,-6.05)),.5,.7,.95,2.15)
    s.win(E,(8.2-1.6)/8.2,.4,2.42,2.78,'disc')  # diamond light above bow
    for t in (.3,.7):  # ell end/rear rhythm, regular (was sparse)
        s.win(((9.8,-5.5),(9.8,1.2)),t,.8,.9,2.3); s.win(((9.8,1.2),(1.6,1.2)),t,.8,.9,2.3)
    for u in (-8.8,-6.5,-1.9,0.4):
        s.box(u-.68,u-.45,-4.95,-4.8,.9,2.45,mat='accent'); s.box(u+.45,u+.68,-4.95,-4.8,.9,2.45,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5-story cape eave/ridge from photo proportion + 28ft depth; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
