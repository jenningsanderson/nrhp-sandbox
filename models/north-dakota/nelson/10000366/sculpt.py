#!/usr/bin/env python3
"""Old Settler's Pavilion (10000366), 63 Pavilion Rd, Pekin.
Evidence read/viewed 2026-12-30: Stucco walls, concrete foundation, standing-seam metal roof; taller central ballroom 57ft9in x 116ft10in; 80 clerestory fixed windows around raised roof; lower enclosed veranda with 28 large operating windows and double-hip roof; chamfered roof corners with a door at each corner; door middle of each side; stage SW end, fireplace NE end; dance floor 55x110ft; SE ADA ramp 2006. Photos PDF not digitized; Text PDF read 2026-12-30.
Match: held reassignment: 1033.6m2 chamfered footprint vs nomination overall 23.0x42.9m (c.986m2); nearest candidates at NRHP point are small park buildings, rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='10000366'; NAME="Old Settler's Pavilion"; GERS='1b7b8ae9-fe63-4a8c-9e40-1d26601e63a7'
ANG=51; EAVE=3.6; TOTAL=8.1
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.45, 0.48, 0.5, 1]; ACCENT=[0.2, 0.24, 0.26, 1]; TEXTURE='stucco'
ANCHOR=(-98.3554873875,47.8703475)
FOOTPRINTS=[
 {"gersId": '1b7b8ae9-fe63-4a8c-9e40-1d26601e63a7', "version": 2, "outline": [[-98.3552128, 47.8704542], [-98.3553895, 47.8705481], [-98.3554713, 47.87054], [-98.3557624, 47.8702935], [-98.3557567, 47.8702371], [-98.35558, 47.8701432], [-98.3555087, 47.8701587], [-98.3552177, 47.8704052], [-98.3552128, 47.8704542]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000b8c777cebb9658c03ad5100b6bef4740e0f599b3be9658c0278cc11e6eef4740aa0ab20ac09658c00feeceda6def47406049a8cfc49658c0f03504c765ef47404ef5bfb7c49658c00822e6ed63ef474026c79dd2c19658c01c6b35da60ef474062fc8fa7c09658c0396a3b5c61ef4740761d05e3bb9658c05922067069ef4740b8c777cebb9658c03ad5100b6bef4740',-98.3554873875,47.8703475)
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
    s.walls(U0,U1,V0,V1,0,EAVE)  # enclosed veranda
    s.roof_hip(U0,U1,V0,V1,EAVE,4.45,3.4)  # double-hip veranda roof, lower tier
    s.walls(U0+2.1,U1-2.1,V0+1.7,V1-1.7,4.3,4.75,mat="roof")
    s.roof_hip(U0+2.1,U1-2.1,V0+1.7,V1-1.7,4.7,5.25,3.2)  # double-hip upper tier
    s.walls(U0+3.2,U1-3.2,V0+2.6,V1-2.6,3.4,6.1)  # raised central ballroom
    s.roof_hip(U0+3.2,U1-3.2,V0+2.6,V1-2.6,6.1,TOTAL,5.0)

def identity(s):
    for i in range(10):
        t=0.06+0.88*i/9
        s.win(SEG_S,t,1.7,0.8,3.1); s.win(SEG_N,t,1.7,0.8,3.1)
    for i in range(4):
        t=0.14+0.72*i/3
        s.win(SEG_E,t,1.7,0.8,3.1); s.win(SEG_W,t,1.7,0.8,3.1)
    s.win(SEG_S,0.5,1.8,0.1,2.6,"door"); s.win(SEG_N,0.5,1.8,0.1,2.6,"door")
    s.win(SEG_E,0.5,1.8,0.1,2.6,"door"); s.win(SEG_W,0.5,1.8,0.1,2.6,"door")
    for i in range(20):  # clerestory windows, long sides (toward documented 80)
        t=0.04+0.92*i/19
        s.win(((U0+3.2,V0+2.6),(U1-3.2,V0+2.6)),t,0.95,4.55,5.85)
        s.win(((U1-3.2,V1-2.6),(U0+3.2,V1-2.6)),t,0.95,4.55,5.85)
    for i in range(10):
        t=0.06+0.88*i/9
        s.win(((U1-3.2,V0+2.6),(U1-3.2,V1-2.6)),t,0.95,4.55,5.85)
        s.win(((U0+3.2,V1-2.6),(U0+3.2,V0+2.6)),t,0.95,4.55,5.85)

def finish(s):
    s.band(U0,U1,V0,V1,0.0,0.55,mat="trim",off=0.06)  # concrete foundation
    s.band(U0,U1,V0,V1,3.35,3.62,mat="trim",off=0.07)
    s.band(U0+3.2,U1-3.2,V0+2.6,V1-2.6,5.95,6.18,mat="trim",off=0.07)
    s.chimney(U1-4.6,CV,6.4,8.5,0.9,mat="accent")  # NE fireplace chimney (approx)
    for a,b in (((U0+2.4,V0),(U0,V0+2.4)),((U1,V0+2.4),(U1-2.4,V0)),((U1-2.4,V1),(U1,V1-2.4)),((U0,V1-2.4),(U0+2.4,V1))):
        s.seg(a,b,0,EAVE,"wall",0.03)  # chamfered corner faces
        s.win((a,b),0.5,1.25,0.08,2.6,"door")  # door at each chamfered corner
    for i in range(6):  # SE ADA ramp, stepped slope with rails (approx. side)
        s.box(U0+0.4+i*1.15,U0+1.6+i*1.15,V0-1.5,V0-0.25,0,0.62-0.09*i,mat="trim")
    s.box(U0+0.3,U0+7.6,V0-1.62,V0-1.48,0.75,0.88,mat="accent")
    s.box(U0+0.3,U0+7.6,V0-0.38,V0-0.24,0.75,0.88,mat="accent")
    s.box(CU-9.0,CU+9.0,CV-0.18,CV+0.18,TOTAL-0.12,TOTAL+0.08,mat="trim")  # ridge cap

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Veranda eave 3.6m, raised ballroom roof total 8.1m (Overture height 8.096m).',photo_credit='NRHP nomination Text PDF (Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
