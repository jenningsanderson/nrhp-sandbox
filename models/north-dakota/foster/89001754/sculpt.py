#!/usr/bin/env python3
"""US Post Office--Carrington (89001754), 87 N. Ninth Ave., Carrington.
Evidence read/viewed 2026-12-30: Faces east on Ninth Ave, Colonial Revival, one floor over raised basement, red wire-faced brick American bond tapestry, limestone trim/frieze, original slate hipped roof front/east portion, flat rear/west roof, front portico with columns + pediment, granite steps, tall windows limestone lintels/sills, lobby across front, ell south, workroom rear, loading west. Photos confirm east portico and long north/south side elevations. Section 7 + Photos read/viewed.
Match: certain: point-in-footprint, 406.8m2 with east portico projection. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='89001754'; NAME='US Post Office--Carrington'; GERS='d78395f1-4984-4928-9be1-b6a2cd12b27c'
ANG=0; EAVE=5.0; TOTAL=7.4
WALL=[0.56, 0.24, 0.19, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-99.12508695,47.4503143125)
FOOTPRINTS=[
 {"gersId": 'd78395f1-4984-4928-9be1-b6a2cd12b27c', "version": 2, "outline": [[-99.1249985, 47.450339], [-99.1250107, 47.450339], [-99.1250109, 47.4503903], [-99.1253284, 47.4503898], [-99.1253278, 47.4502387], [-99.1250104, 47.4502393], [-99.1250106, 47.4502892], [-99.1249983, 47.4502892], [-99.1249985, 47.450339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000002463b5f9ffc758c0828e56b5a4b947409b09e12c00c858c0828e56b5a4b9474030c9b72d00c858c0c377ac63a6b94740a4d0686105c858c0dbb97a5fa6b94740e591e45e05c858c060f2f56ba1b947403bea9e2b00c858c0dd6ffe70a1b94740d0a9752c00c858c0fade9513a3b947408fa3def8ffc758c0fade9513a3b947402463b5f9ffc758c0828e56b5a4b94740',-99.12508695,47.4503143125)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(-18.2,5.7,-8.4,8.4,0,EAVE)  # main block (local m, ANG=0)
    s.roof_hip(-4.0,5.7,-8.4,8.4,EAVE,TOTAL,4.2)  # slate hip, front/east portion
    s.box(-18.2,-4.0,-8.4,8.4,EAVE,EAVE+0.4,mat="roof")  # flat rear/west roof
    s.walls(5.7,6.7,-2.8,2.7,0,4.55)  # east entry/portico base projection
    s.box(5.55,7.55,-3.5,3.4,4.55,4.95,mat="trim")  # portico entablature

def identity(s):
    s.win(((6.7,-2.8),(6.7,2.7)),0.5,1.9,0.65,3.55,"door")
    for y in (-6.4,-4.4,4.3,6.3):
        s.win(((5.7,-8.4),(5.7,8.4)),(y+8.4)/16.8,1.2,1.55,4.35)
    for x in (-15.5,-11.5,-7.5,-3.5,0.5,3.8):
        s.win(((-18.2,-8.4),(5.7,-8.4)),(x+18.2)/23.9,1.2,1.55,4.35)
        s.win(((5.7,8.4),(-18.2,8.4)),(5.7-x)/23.9,1.2,1.55,4.35)
    s.win(((-18.2,8.4),(-18.2,-8.4)),0.5,2.5,0.3,3.1,"door")  # west loading

def finish(s):
    s.band(-18.2,5.7,-8.4,8.4,4.55,5.02,mat="trim",off=0.09)  # limestone frieze
    s.band(-18.2,5.7,-8.4,8.4,0.0,0.85,mat="trim",off=0.06)  # raised basement
    for y in (-3.15,-1.05,1.05,3.05): s.column(7.25,y,0.65,4.55,r=0.19)
    s.prism([(7.55,-3.5),(7.55,3.4),(7.55,-0.05)],4.95,6.15,mat="trim")  # pediment approx
    s.steps(((6.7,-2.8),(6.7,2.7)),0.5,w=2.8,top=0.65,n=3)  # granite steps
    s.chimney(-12.5,3.5,5.2,6.9,0.85,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m over raised basement, slate hip ridge 7.4m; Overture height 3.524m mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
