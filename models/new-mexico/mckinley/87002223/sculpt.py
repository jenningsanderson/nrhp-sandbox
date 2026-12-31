#!/usr/bin/env python3
"""Chief Theater (87002223), 228 W. Coal Ave., Gallup.
Evidence: 1936 Pueblo Deco facade, stucco, stepped setbacks vertical emphasis, zigzag string courses coral/blue, four bays vertical metal strips, marquee across facade, recessed double-door/show windows. Photo viewed.
MATCH: score 41.5 named 'Chief Theater' 23.5m; nearest unnamed 497m2 at 8.1m rejected (overlapping Grand-area duplicate), name+size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.9m at -160deg, v depth 30m, front facade at +v, centre offset (-0.8,0.2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002223"; NAME='Chief Theater'; GERS="ab9fc577-7521-4915-ba38-2b50b55c5ef7"
ANG=-160; EAVE=10.0; TOTAL=12.0; W=11.9; D=30; CU=-0.8; CV=0.2
WALL=[0.9, 0.85, 0.74, 1]; ROOF=[0.78, 0.4, 0.3, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='stucco'
ANCHOR=(-108.7439159,35.52708172)
FOOTPRINTS=[
 {'gersId': 'ab9fc577-7521-4915-ba38-2b50b55c5ef7', 'version': 2, 'outline': [[-108.7439028, 35.526904], [-108.7437831, 35.5269402], [-108.7438679, 35.5271257], [-108.7439066, 35.5272104], [-108.7440263, 35.5271742], [-108.7440087, 35.5271358], [-108.7439028, 35.526904]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000c8597d1a9c2f5bc0d8101c9771c3414052746e249a2f5bc04ef9c6c672c34140d4c21b889b2f5bc0c830ddda78c34140d4916d2a9c2f5bc0380e61a17bc341404a777c209e2f5bc0c125b6717ac34140209caad69d2f5bc081c6962f79c34140c8597d1a9c2f5bc0d8101c9771c34140',-108.7439159,35.52708172)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 5 fix round (judge HELD): coral confined to thin zigzag/strips/marquee letters (windows/marquee dark/trim), stepped setback masses + stepped parapet, marquee within facade, party sides blank
    s=UVSculptor(PTS,T,_th)
    # stepped setbacks: centre tower mass taller/narrower, side masses lower
    s.walls(U0,U1,V0,V1,0,8.6)
    s.walls(CU-3.4,CU+3.4,V0,V1,8.6,11.6)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,8.6,8.95,mat='wall')
    s.box(CU-3.55,CU+3.55,V0-0.15,V1+0.15,11.6,11.95,mat='wall')
    for i,h in enumerate((12.35,12.85,12.35)):  # stepped centre parapet
        s.box(CU-3.4+i*2.27,CU-1.13+i*2.27,V1-0.3,V1+0.16,11.95,h,mat='wall')
    # coral/blue zigzag string courses: thin coral strips + dark diamonds (detail only)
    for h in (5.15,8.15):
        s.box(U0+0.25,U1-0.25,V1,V1+0.14,h,h+0.3,mat='roof')
        for i in range(7):
            u=U0+1.0+i*(W-2)/6; s.box(u-0.2,u+0.2,V1+0.14,V1+0.22,h+0.03,h+0.27,mat='accent')
    for i in range(4):  # four vertical metal strips, thin coral
        u=U0+1.7+i*2.85; s.box(u-0.13,u+0.13,V1,V1+0.13,5.45,8.55,mat='roof')
    for t in (0.2,0.4,0.6,0.8): s.win(F,t,0.85,6.1,7.9,'rect')  # dark windows, not coral
    # recessed double doors + show windows; marquee WITHIN facade width
    s.win(F,0.5,2.6,0.12,3.3,'door')
    for t in (0.18,0.82): s.win(F,t,2.5,0.55,3.3,'rect')
    s.box(U0+0.35,U1-0.35,V1,V1+2.3,3.85,4.1,mat='trim')
    s.box(U0+0.35,U1-0.35,V1+2.05,V1+2.32,4.1,4.95,mat='trim')
    for i in range(7): s.box(CU-4.2+i*1.4-0.42,CU-4.2+i*1.4+0.42,V1+2.32,V1+2.41,4.32,4.75,mat='roof')
    for u in (U0+1.0,U1-1.0): s.box(u-0.06,u+0.06,V1+0.15,V1+2.1,4.85,4.98,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 12.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
