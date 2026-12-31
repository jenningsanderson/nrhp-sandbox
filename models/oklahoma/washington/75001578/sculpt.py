#!/usr/bin/env python3
"""Dewey Hotel (75001578), Delaware and Don Tyler Ave., Dewey.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1899-1900 Dewey Hotel: 35x85ft three-story Victorian frame, shallow NE extension 50ft Delaware frontage, double porches gingerbread posts/railings south+east first two floors, third-story dormers, pair small ornamental towers NE/SW, larger elaborate SE corner tower with weathervane over entrance. Photo viewed.
MATCH: chosen cand2 name 'Dewey Hotel Museum' score 19 dist 54.4m area 496.8 over nearer fragments - identity_held, footprint too-big/complex; model 26x11m documented size inside footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 26.0m, v north depth 11.0m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001578"; NAME="Dewey Hotel"; GERS="5a34d914-9ecb-464c-bd72-5ce0f3ac3cde"
ANG=0; EAVE=7.8; TOTAL=11.8; W=26.0; D=11.0
WALL=[0.76, 0.72, 0.66, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.4, 0.35, 1]; TEXTURE="wood"
ANCHOR=(-95.93857212,36.79936855)
FOOTPRINTS=[
 {'gersId': '5a34d914-9ecb-464c-bd72-5ce0f3ac3cde', 'version': 2, 'outline': [[-95.9383813, 36.799268], [-95.9383848, 36.799429], [-95.9384107, 36.7994283], [-95.9384111, 36.7994364], [-95.9385511, 36.7994361], [-95.93855, 36.7993917], [-95.9386979, 36.7993875], [-95.9386977, 36.7993957], [-95.9387958, 36.7993954], [-95.9387955, 36.7993435], [-95.9386905, 36.7993439], [-95.9386898, 36.7992677], [-95.9383813, 36.799268]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000064ab70700efc57c0a25ef0694e66424010c41e7f0efc57c0ac3c81b053664240dbadc0eb0efc57c09affa1aa53664240042d6eed0efc57c0b19d94ee53664240fd07a23811fc57c0f35e10ec536642404bea043411fc57c0d0189c7752664240ba545ba013fc57c065aa6054526642402695849f13fc57c011082a9952664240d1a7fa3a15fc57c053c9a596526642407288b83915fc57c0956247e35066424038a4518113fc57c0e860a2e650664240af05627e13fc57c0e41f6c674e66424064ab70700efc57c0a25ef0694e664240",-95.93857212,36.79936855)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,10.2,inset=6,over=0.5)
    #STAGE2
    for i in range(9):
        t=(i+0.5)/9; s.win(F,t,1.1,1.1,3.2); s.win(F,t,1.1,4.6,6.9); s.win(Bk,t,1.1,4.6,6.9)
    for t in (.3,.7): s.win(Lf,t,1.1,1.1,3.2); s.win(Lf,t,1.1,4.6,6.9); s.win(Rt,t,1.1,4.6,6.9)
    s.win(F,0.92,1.6,0.25,3.2,'door')
    #STAGE3
    for lvl in (3.55,7.05):
        s.box(-W2,W2+2.0,-D2-2.0,-D2,lvl,lvl+0.28,mat='roof'); s.box(W2,W2+2.0,-D2,D2,lvl,lvl+0.28,mat='roof')
    for u in range(-12,14,3): s.column(u,-D2-1.85,0.25,7.05,0.11)
    for v in range(-5,6,3): s.column(W2+1.85,v,0.25,7.05,0.11)
    s.rail(((-W2,-D2-1.85),(W2+1.85,-D2-1.85)),3.83,4.65,n=17); s.rail(((W2+1.85,-D2),(W2+1.85,D2)),3.83,4.65,n=7)
    s.cyl(W2-0.5,-D2+0.5,2.3,0,9.2,mat='wall',seg=8); s.cone(W2-0.5,-D2+0.5,2.7,9.2,13.2,mat='roof',seg=8)
    s.column(W2-0.5,-D2+0.5,13.2,14.6,0.05,mat='accent')
    s.cyl(-W2+0.5,D2-0.5,1.5,0,8.6,mat='wall',seg=8); s.cone(-W2+0.5,D2-0.5,1.8,8.6,11.4,mat='roof',seg=8)
    s.dormer(-6,-D2+2.6,'S',8.4,w=1.4,h=1.5,depth=1.7); s.dormer(2,-D2+2.6,'S',8.4,w=1.4,h=1.5,depth=1.7)

    #STAGE5 fix: gingerbread porch detail, NE extension, third dormer
    for lvl in (3.83,7.33):
        s.rail(((-W2,-D2-1.85),(W2+1.85,-D2-1.85)),lvl-0.85,lvl,n=25); s.brackets(((-W2,-D2-1.85),(W2,-D2-1.85)),lvl-0.05,n=17)
    for u in range(-12,14,3): s.column(u,-D2-1.85,0.25,7.05,0.15); s.box(u-0.28,u+0.28,-D2-2.1,-D2-1.6,3.3,3.6,mat='trim')
    s.walls(2,W2,D2,D2+4.2,0,6.4); s.roof_hip(2,W2,D2,D2+4.2,6.4,8.2,inset=3.4,over=0.4)  # NE extension
    for t in (.3,.55,.8): s.win(((2,D2+4.2),(W2,D2+4.2)),t,1.05,1.1,3.1); s.win(((2,D2+4.2),(W2,D2+4.2)),t,1.05,4.2,6.0)
    s.dormer(-10,-D2+2.6,'S',8.4,w=1.4,h=1.5,depth=1.7)
    for h0 in (2.0,5.2): s.win(((W2+1.85,-D2-1.4),(W2+1.85,-D2+2.4)),0.5,1.0,h0,h0+1.7)  # SE tower lights

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 11.8m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
