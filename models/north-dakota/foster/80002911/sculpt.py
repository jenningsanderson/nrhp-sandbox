#!/usr/bin/env python3
"""Foster County Courthouse (80002911), In Carrington, Carrington.
Evidence read/viewed 2026-12-30: 1909 brown brick, brown-brick basement, stately dome over octagonal brick tower, round windows below pediments in cardinal directions, rectangular windows intermediate faces, bull's-eye apertures in dome, crown + ball finial, front/south single columns flanked by brick pilasters, simple arched entry, metal surround central bay, original stained glass second floor front, rectangular windows keystoned arches first floor and stone lintels between pilasters second. Photos: south front pediment/portico, dome center, two main floors + basement. Courthouse only modelled.
Match: certain: point-in-footprint detailed courthouse outline 689.7m2; sheriff residence/jail north (separate contributing building) not modelled, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='80002911'; NAME='Foster County Courthouse'; GERS='6471ed83-0aaa-4fc4-ae11-ab9a0d385970'
ANG=0; EAVE=9.2; TOTAL=21.5
WALL=[0.5, 0.28, 0.2, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.2, 0.28, 0.36, 1]; TEXTURE='brick'
ANCHOR=(-99.12631555,47.45506404)
FOOTPRINTS=[
 {"gersId": '6471ed83-0aaa-4fc4-ae11-ab9a0d385970', "version": 1, "outline": [[-99.1262476, 47.4549487], [-99.1262476, 47.4549692], [-99.126125, 47.4549694], [-99.1261252, 47.455019], [-99.1261005, 47.455019], [-99.1261008, 47.4551108], [-99.1261255, 47.4551108], [-99.1261256, 47.4551604], [-99.1262483, 47.4551602], [-99.1262484, 47.4551752], [-99.1263806, 47.455175], [-99.1263805, 47.45516], [-99.1265072, 47.4551598], [-99.126507, 47.4551102], [-99.1265343, 47.4551101], [-99.126534, 47.4550183], [-99.1265067, 47.4550184], [-99.1265065, 47.4549688], [-99.1263799, 47.454969], [-99.1263798, 47.4549485], [-99.1262476, 47.4549487]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000b44cd07014c858c0caed4dc23bba4740b44cd07014c858c0f957456e3cba4740508d976e12c858c023d7f26f3cba4740e54c6e6f12c858c0810706103eba474098e0d40712c858c0810706103eba4740f7ff160912c858c03807191241ba4740446cb07012c858c03807191241ba47400ecc1b7112c858c096372cb242ba47403debbf7314c858c06db87eb042ba4740074b2b7414c858c0a2f9522e43ba474054f6a79e16c858c0787aa52c43ba474089963c9e16c858c04339d1ae42ba474059ada7b118c858c019ba23ad42ba4740c4edd0b018c858c0bb89100d41ba4740a014522319c858c026ca390c41ba474041f50f2219c858c06fca260a3eba474064ce8eaf18c858c0048afd0a3eba4740d00eb8ae18c858c0a659ea6a3cba4740cb57b89b16c858c0cfd8976c3cba474000f84c9b16c858c0a06ea0c03bba4740b44cd07014c858c0caed4dc23bba4740',-99.12631555,47.45506404)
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
    s.walls(-14.4,14.3,-10.5,10.6,0,EAVE)  # main block (local m, ANG=0)
    s.walls(-4.9,5.1,-12.8,-10.5,0,EAVE)  # south central projection
    s.walls(-4.9,5.1,10.6,12.3,0,EAVE)  # north central projection
    s.roof_hip(-14.4,14.3,-10.5,10.6,EAVE,12.6,6.0)
    s.cyl(0.1,0.05,3.4,11.6,15.4,mat="wall",seg=8)  # octagonal brick tower
    s.cyl(0.1,0.05,3.72,15.4,15.95,mat="trim",seg=16)  # light dome cornice
    s.cone(0.1,0.05,3.62,15.9,18.15,mat="trim",seg=16)  # stately light dome, lower tier
    s.cone(0.1,0.05,2.35,18.0,19.85,mat="trim",seg=16)  # dome upper tier
    s.cyl(0.1,0.05,0.85,19.7,20.55,mat="trim",seg=10)  # crown
    s.cone(0.1,0.05,0.95,20.5,21.05,mat="trim",seg=10)
    s.cyl(0.1,0.05,0.3,20.95,21.3,mat="trim",seg=10)  # ball finial
    s.cyl(0.1,0.05,0.1,21.25,TOTAL,mat="trim",seg=8)

def identity(s):
    s.win(((-4.9,-12.8),(5.1,-12.8)),0.5,2.1,0.8,3.9,"arch")  # arched south entry
    for x in (-11.5,-8.5,-2.6,2.8,8.5,11.5):
        s.win(((-14.4,-10.5),(14.3,-10.5)),(x+14.4)/28.7,1.15,1.9,4.8,"arch")
        s.win(((-14.4,-10.5),(14.3,-10.5)),(x+14.4)/28.7,1.15,5.7,8.5)
        s.win(((14.3,10.6),(-14.4,10.6)),(14.3-x)/28.7,1.15,1.9,4.8,"arch")
        s.win(((14.3,10.6),(-14.4,10.6)),(14.3-x)/28.7,1.15,5.7,8.5)
    s.win(((-4.9,-12.8),(5.1,-12.8)),0.5,2.0,5.5,8.7,"arch")  # stained glass, 2nd floor front
    for y in (-6.5,-2.5,2.5,6.5):
        s.win(((14.3,-10.5),(14.3,10.6)),(y+10.5)/21.1,1.15,1.9,4.8,"arch")
        s.win(((14.3,-10.5),(14.3,10.6)),(y+10.5)/21.1,1.15,5.7,8.5)
        s.win(((-14.4,10.6),(-14.4,-10.5)),(10.6-y)/21.1,1.15,1.9,4.8,"arch")
        s.win(((-14.4,10.6),(-14.4,-10.5)),(10.6-y)/21.1,1.15,5.7,8.5)
    for seg in (((-3.3,-3.35),(3.5,-3.35)),((3.5,3.45),(-3.3,3.45)),((3.5,-3.35),(3.5,3.45)),((-3.3,3.45),(-3.3,-3.35))):
        s.win(seg,0.5,1.35,13.05,14.4,"disc")  # round tower windows, cardinal faces

def finish(s):
    s.band(-14.4,14.3,-10.5,10.6,0.0,1.5,mat="wall",off=0.07)  # brown-brick basement
    s.band(-14.4,14.3,-10.5,10.6,1.5,1.78,mat="trim",off=0.1)  # stone water table
    s.band(-14.4,14.3,-10.5,10.6,5.25,5.6,mat="trim",off=0.08)
    s.band(-14.4,14.3,-10.5,10.6,8.75,9.2,mat="trim",off=0.1)
    s.column(-3.4,-13.25,0.8,8.7,r=0.4); s.column(3.6,-13.25,0.8,8.7,r=0.4)  # portico columns
    for x in (-3.4,3.6): s.box(x-0.55,x+0.55,-13.8,-12.7,8.35,8.75,mat="trim")  # capitals
    for x in (-4.75,4.95): s.box(x-0.42,x+0.42,-13.35,-12.7,0.8,8.7,mat="wall")  # pilasters
    for i in range(5):  # stepped south pediment
        wdt=5.6-1.05*i; s.box(0.1-wdt,0.1+wdt,-13.55,-12.65,8.75+0.34*i,9.12+0.34*i,mat="trim")
    s.win(((-2.0,-13.62),(2.2,-13.62)),0.5,1.15,8.95,10.1,"disc")  # pediment round window
    s.steps(((-4.9,-12.8),(5.1,-12.8)),0.5,w=3.4,top=0.8,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m (basement+2 floors), dome/finial total 21.5m estimated from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
