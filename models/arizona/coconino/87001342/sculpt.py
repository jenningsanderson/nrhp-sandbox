#!/usr/bin/env python3
"""South Beaver School (87001342), 506 S. Beaver St., Flagstaff.
Evidence (text+photos): Section 7 + photo viewed: South Beaver School, 2-story volcanic malpais stone, approx 132x59 ft main, concrete sill courses both floors, multipaned steel casements inset with concrete lintels, gable roof asphalt shingles ridge N-S, front double door + large window above, 1946 1-story gym + primary wing at north forming L, boiler flue on north wall.
MATCH: Score 51.6, dist 5.0 m, name 'Beaver Street School', area 1458.8 m2 = main+gym/wing L. Margin large. GERS 36d40a63-ec95-43b2-a802-2e5aa2a3a33a v2 score 51.6 dist 5.0m area 1458.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -110.84deg (footprint longest edge),
u -26.1..34.4m, v -19.0..20.0m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001342"; NAME="South Beaver School"; GERS="36d40a63-ec95-43b2-a802-2e5aa2a3a33a"
ANG=-110.84; EAVE=7.0; TOTAL=10.0
WALL=[0.2, 0.18, 0.17, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.55, 0.62, 0.66, 1]; TEXTURE="stone"
ANCHOR=(-111.65244210,35.19197997)
FOOTPRINTS=[
 {'gersId': '36d40a63-ec95-43b2-a802-2e5aa2a3a33a', 'version': 2, 'outline': [[-111.6521371, 35.1921373], [-111.6525363, 35.1922594], [-111.6527719, 35.1917501], [-111.6525841, 35.1916928], [-111.6524194, 35.192053], [-111.6522038, 35.1919872], [-111.6521371, 35.1921373]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000088403f9dbce95bc0beeb7df497984140fbfc9c27c3e95bc09eacbdf49b984140dc8fca03c7e95bc09b406c448b984140efd819f0c3e95bc07870c16389984140a9914c3dc1e95bc0a20c553195984140ecd401b5bde95bc014a05c099398414088403f9dbce95bc0beeb7df497984140",-111.65244210,35.19197997)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.5,34.4,-19.0,-0.9,0,7.0)         # main 132x59ft block
    s.roof_gable(-8.5,34.4,-19.0,-0.9,7.0,10.0,axis='u',over=0.5)
    s.walls(-26.1,-8.5,-19.0,20.0,0,4.6)        # 1946 gym/primary wing L
    s.roof_gable(-26.1,-8.5,-19.0,20.0,4.6,7.2,axis='v',over=0.45)
    return s
def stage2(s):
    F=((-8.5,-19.0),(34.4,-19.0)); Bk=((34.4,-0.9),(-8.5,-0.9))
    for t in (0.08,0.20,0.32,0.68,0.80,0.92):
        s.win(F,t,1.7,1.1,3.1); s.win(F,t,1.7,4.3,6.4)
        s.win(Bk,t,1.7,1.1,3.1); s.win(Bk,t,1.7,4.3,6.4)
    s.win(F,0.5,1.9,0.15,2.9,'door'); s.win(F,0.5,1.9,4.1,6.6)  # front door + large window above
    G=((34.4,-19.0),(34.4,-0.9)); s.win(G,0.5,1.2,4.3,6.4); s.win(G,0.5,1.6,7.6,8.7,'arch')
    s.win(G,0.5,1.4,0.15,2.7,'door')
    WF=((-26.1,-19.0),(-8.5,-19.0))
    for t in (0.25,0.55,0.85): s.win(WF,t,1.6,1.2,3.4)
    WE=((-8.5,-0.9),(-8.5,20.0))
    for t in (0.2,0.45,0.7,0.9): s.win(WE,t,1.5,1.2,3.4)
def stage3(s):
    s.band(-8.5,34.4,-19.0,-0.9,0.95,1.15,mat='trim',off=0.08)  # concrete sill courses
    s.band(-8.5,34.4,-19.0,-0.9,4.15,4.35,mat='trim',off=0.08)
    s.chimney(-7.2,-10,8.6,11.0,0.8,mat='wall')  # boiler flue, north end
    s.steps(((-8.5,-19.0),(34.4,-19.0)),0.5,w=3.0,top=0.45,n=3)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.0/total 10.0 m two-story school + photo; Overture 6.30 m is below ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
