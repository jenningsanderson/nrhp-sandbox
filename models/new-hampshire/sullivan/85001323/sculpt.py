#!/usr/bin/env python3
"""Welcome Acres (85001323), NH 10, Goshen.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. c.1835 only 2.5-story Goshen plank house, 30x25ft 5x2 bays, clapboard, brick foundation cement-faced front, asphalt gable, central brick chimney corbelled cap, central entry triangular pediment, front 6/6, gable-end 2/2; south ell 22x18ft recessed 13ft from front. Barn across NH10 west. Photo: tall main, lower ell right/south, shutters, porch steps at ell junction.
MATCH: Chosen 0c5ec19d score38.9 dist1.1m area130.7m2 east of NH10 (house side); rejected 39aa94c0 score35.3 dist4.7m 195.5m2 west = barn across road per nomination. Margin small so identity_held assumptive despite top score.
Frame: u at 50.0deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001323"; NAME="Welcome Acres"; GERS="0c5ec19d-9b26-4d21-a9ec-a7fa36dbf7a1"
ANG=50.0; EAVE=7.2; TOTAL=10.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.35, 0.38, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1533342,43.3044368)
FOOTPRINTS=[{'gersId': '0c5ec19d-9b26-4d21-a9ec-a7fa36dbf7a1', 'version': 2, 'outline': [[-72.1533993, 43.3045], [-72.1534655, 43.3044372], [-72.1533623, 43.3043879], [-72.1533361, 43.3044092], [-72.1532806, 43.3043856], [-72.1532252, 43.3044439], [-72.1532945, 43.3044742], [-72.1533099, 43.3044562], [-72.1533993, 43.3045]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ad2e4c4bd10952c0e5d022dbf9a645401de4f560d20952c0c9d754ccf7a645401ebc1bb0d00952c029e6c52ef6a64540f5b23742d00952c0ff4c73e1f6a645401f076f59cf0952c0caaf7a1bf6a6454013bb1171ce0952c0bdfb8804f8a64540070abc93cf0952c0e6bcb502f9a64540cba953d4cf0952c03f08b76bf8a64540ad2e4c4bd10952c0e5d022dbf9a64540",-72.1533342,43.3044368)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,3.5,0,8.3,0,7.2); s.roof_gable(-5.5,3.5,0,8.3,7.2,10.0,axis='u',over=.35)
    s.walls(0.5,6.3,-6.5,0.5,0,3.4); s.roof_gable(0.5,6.3,-6.5,0.5,3.4,5.8,axis='v',over=.3)
    F=((-5.5,8.3),(3.5,8.3))
    for u in (-4.2,-2.6,0.6,2.2):
        s.win(F,(u+5.5)/9,.85,1.0,2.7); s.win(F,(u+5.5)/9,.85,4.2,6.2)
    s.win(F,4.5/9,1.05,0,2.6,'door'); s.win(F,4.5/9,.85,4.2,6.2)
    for seg in (((-5.5,8.3),(-5.5,0)),((3.5,0),(3.5,8.3))):
        for t in (.3,.7):
            s.win(seg,t,.62,1.0,2.7); s.win(seg,t,.62,4.2,6.2)  # Stage 5: narrower gable-end 2/2 vs front 6/6
        s.win(seg,.5,.7,7.6,9.0)
    E=((0.5,-6.5),(6.3,-6.5))
    for u in (1.8,5.0): s.win(E,(u-.5)/5.8,.85,.9,2.5)
    s.win(((6.3,-6.5),(6.3,0.5)),.5,.95,0,2.4,'door')
    R=((-5.5,0),(0.5,0))  # stage6: exposed main rear, front 6/6 rhythm mirrored (was blank; ell covers u>0.5)
    for u in (-4.2,-2.6):
        s.win(R,(u+5.5)/6,.85,1.0,2.7); s.win(R,(u+5.5)/6,.85,4.2,6.2)
        for h0,h1 in ((1.0,2.7),(4.2,6.2)):
            s.box(u-.68,u-.45,-0.15,0,h0,h1,mat='accent'); s.box(u+.45,u+.68,-0.15,0,h0,h1,mat='accent')
    for t in (.3,.7): s.win(((0.5,0.5),(0.5,-6.5)),t,.8,.9,2.5)  # stage6: ell side rhythm
    s.chimney(-1.0,4.15,9.2,11.0,.85,mat='accent')
    s.band(-5.5,3.5,0,8.3,0,.7,mat='accent',off=.07)
    # Stage 5: triangular entry pediment on pilasters/entablature (was slab)
    s.box(-1.85,-1.6,8.3,8.55,0,2.62,mat='trim'); s.box(-0.4,-0.15,8.3,8.55,0,2.62,mat='trim')
    s.box(-1.95,-0.05,8.3,8.8,2.62,2.78,mat='trim')
    s.roof_gable(-1.9,-0.1,8.3,8.85,2.78,3.48,axis='v',over=0.05)
    for u in (-4.2,-2.6,0.6,2.2):  # front shutters, regular both floors
        for h0,h1 in ((1.0,2.7),(4.2,6.2)):
            s.box(u-.68,u-.45,8.3,8.45,h0,h1,mat='accent'); s.box(u+.45,u+.68,8.3,8.45,h0,h1,mat='accent')
    s.steps(F,4.5/9,w=1.8,top=.55,n=3)
    # ell-junction porch: deck, steps, brackets added to roof/columns
    s.box(3.5,6.3,-0.2,1.4,0,0.35,mat='trim'); s.box(3.5,6.3,-0.2,1.4,2.9,3.15,mat='trim')
    s.column(6.0,1.15,0.35,2.9,.09); s.column(3.8,1.15,0.35,2.9,.09)
    s.brackets(((3.5,1.4),(6.3,1.4)),2.9,n=5); s.steps(((3.5,1.4),(6.3,1.4)),.5,w=1.6,top=.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5-story eave/ridge from photo + 25ft depth; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
