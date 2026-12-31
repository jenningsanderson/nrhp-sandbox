#!/usr/bin/env python3
"""US Post Office--New Rockford (89001750), 821 N. First Ave., New Rockford.
Evidence read/viewed 2026-12-30: 1939 Starved Classicism, light tan smooth brick American bond, poured concrete foundation painted beige, wide matte limestone band + molding at top, limestone sills/panels under windows, eagle motif in aluminum over front entry with glass block behind, foursquare plan, dock extends south with long axis N-S, access from west, tall dark windows, flat/composition roof, chimney in rear photo. Lobby along north/west; front entry north. Section 7 + Photos read/viewed.
Match: held assumptive nearest: main block + south dock projection matches nomination plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='89001750'; NAME='US Post Office--New Rockford'; GERS='1c9d184a-4c38-434b-a805-4dcf7cf3ff30'
ANG=0; EAVE=5.2; TOTAL=5.75
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.17, 0.19, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-99.139410275,47.68087525)
FOOTPRINTS=[
 {"gersId": '1c9d184a-4c38-434b-a805-4dcf7cf3ff30', "version": 2, "outline": [[-99.1394502, 47.6808502], [-99.1394502, 47.680787], [-99.1393898, 47.680787], [-99.1393898, 47.6808502], [-99.1392812, 47.6808502], [-99.1392812, 47.6810136], [-99.1395199, 47.6810136], [-99.1395199, 47.6808502], [-99.1394502, 47.6808502]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000ec1a88c0ecc858c0cf3c6f1926d74740ec1a88c0ecc858c05f45460724d74740581932c3ebc858c05f45460724d74740581932c3ebc858c0cf3c6f1926d74740a6bcb1fbe9c858c0cf3c6f1926d74740a6bcb1fbe9c858c0cc1022742bd7474009e9dfe4edc858c0cc1022742bd7474009e9dfe4edc858c0cf3c6f1926d74740ec1a88c0ecc858c0cf3c6f1926d74740',-99.139410275,47.68087525)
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
    s.walls(-8.2,9.7,-2.8,15.3,0,EAVE)  # main foursquare block (local m, ANG=0)
    s.box(-8.2,9.7,-2.8,15.3,EAVE,TOTAL,mat="roof")
    s.walls(-3.0,1.5,-9.8,-2.8,0,3.6)  # south loading dock projection
    s.box(-3.0,1.5,-9.8,-2.8,3.6,3.95,mat="roof")

def identity(s):
    s.win(((9.7,15.3),(-8.2,15.3)),0.52,2.0,0.35,3.25,"door")  # north front entry
    for x in (-6.2,-3.4,3.6,6.6):
        s.win(((9.7,15.3),(-8.2,15.3)),(9.7-x)/17.9,1.25,1.35,4.35)
    for y in (0.5,4.5,8.5,12.5):
        s.win(((9.7,-2.8),(9.7,15.3)),(y+2.8)/18.1,1.25,1.35,4.35)
        s.win(((-8.2,15.3),(-8.2,-2.8)),(15.3-y)/18.1,1.25,1.35,4.35)
    s.win(((-3.0,-9.8),(1.5,-9.8)),0.5,2.6,0.15,2.9,"door")  # dock door
    s.win(((9.7,-2.8),(-8.2,-2.8)),0.18,1.25,1.35,4.35)
    s.win(((9.7,-2.8),(-8.2,-2.8)),0.82,1.25,1.35,4.35)

def finish(s):
    s.band(-8.2,9.7,-2.8,15.3,4.42,5.28,mat="trim",off=0.14)  # wide limestone band
    s.band(-8.2,9.7,-2.8,15.3,5.28,5.52,mat="trim",off=0.2)  # limestone molding
    s.band(-8.2,9.7,-2.8,15.3,4.28,4.46,mat="trim",off=0.18)
    s.band(-8.2,9.7,-2.8,15.3,0.0,0.6,mat="trim",off=0.05)
    for x in (-6.2,-3.4,3.6,6.6): s.box(x-0.85,x+0.85,15.3,15.52,0.62,1.32,mat="trim")  # window panels
    for y in (0.5,4.5,8.5,12.5):
        s.box(9.7,9.92,y-0.85,y+0.85,0.62,1.32,mat="trim")
        s.box(-8.42,-8.2,y-0.85,y+0.85,0.62,1.32,mat="trim")
    s.box(-0.55,2.15,15.3,15.52,3.42,4.62,mat="trim")  # glass-block panel over entry
    for i in range(5): s.box(-0.45+i*0.55,-0.32+i*0.55,15.52,15.58,3.5,4.55,mat="accent")
    s.win(((2.15,15.56),(-0.55,15.56)),0.5,1.05,3.62,4.42,"disc")  # eagle circular background
    for sgn in (-1,1):
        for i in range(3):  # stepped eagle wings, abstracted
            s.box(0.8+sgn*(0.35+i*0.34)-0.2,0.8+sgn*(0.35+i*0.34)+0.2,15.56,15.66,3.95+0.14*i,4.12+0.14*i,mat="accent")
    for x in (-0.85,2.45): s.box(x-0.24,x+0.24,15.28,15.6,0.3,3.45,mat="trim")  # entry surround
    s.chimney(6.8,1.5,5.2,7.0,0.85,mat="wall")
    s.steps(((9.7,15.3),(-8.2,15.3)),0.52,w=2.8,top=0.35,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m one-story post office over foundation; parapet 5.75m; Overture height 4.319m mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
