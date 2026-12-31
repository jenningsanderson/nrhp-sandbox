#!/usr/bin/env python3
"""Willows Hotel (96000522), 112 S. Broadway, Linton.
Evidence read/viewed 2026-12-30: 1922-23 three-story reinforced concrete, brick veneer east front, stucco rear/side walls, flat tar roof, concrete penthouse, light court 13ft6in x 6ft along north wall of front volume, two contiguous volumes: front N-S Broadway block + rear E-W theater block, six load-bearing pilasters east front trimmed red brick on sandstone bases, central slender bay flanked by wider bays, upper windows two center / three flanking / two outer, 9-over-1 double-hung, street storefronts/display windows/recessed entrances, parapet sign represented as sign board only, one-story late-1940s NW addition 30x26ft. Photos: east front three stories, rear/side plain stucco, chimney/penthouse. Section 7 + Photos read/viewed.
Match: certain: point-in-footprint L/T merged hotel/theater outline 1135.8m2; volumes modelled within footprint, merged outline flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='96000522'; NAME='Willows Hotel'; GERS='9b35ffce-7aa9-4a5e-a5af-b32182543612'
ANG=0; EAVE=11.2; TOTAL=12.1
WALL=[0.62, 0.36, 0.27, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-100.23339582222222,46.266454644444444)
FOOTPRINTS=[
 {"gersId": '9b35ffce-7aa9-4a5e-a5af-b32182543612', "version": 1, "outline": [[-100.2336757, 46.2663483], [-100.2334009, 46.2663493], [-100.2334004, 46.2662782], [-100.2331245, 46.2662791], [-100.233127, 46.2666204], [-100.2333522, 46.2666196], [-100.233403, 46.2666194], [-100.233402, 46.2664892], [-100.2336767, 46.2664883], [-100.2336757, 46.2663483]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a000000ad57ec8af40e59c02fec7ab317224740d916540af00e59c00068debb17224740e4373b08f00e59c0a2517067152247405ed90583eb0e59c0dd0dfd6e152247402234828deb0e59c02539059e20224740c7dc103eef0e59c07e3c4f972022474073f22213f00e59c055bda195202247408b34f10ef00e59c05d5e6f511c22474095151e8ff40e59c021a2e2491c224740ad57ec8af40e59c02fec7ab317224740',-100.23339582222222,46.266454644444444)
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
    s.walls(-0.5,20.7,-19.4,18.2,0,EAVE)  # front Broadway block, east front x=20.7 (local m)
    s.box(-0.5,20.7,-19.4,18.2,EAVE,TOTAL,mat="roof")
    s.walls(-21.5,-0.4,-11.7,3.7,0,8.4,mat="trim")  # rear theater block, stucco approx
    s.box(-21.5,-0.4,-11.7,3.7,8.4,8.95,mat="roof")
    s.walls(-21.5,-12.5,3.7,11.5,0,3.8,mat="trim")  # late-1940s NW addition approx within outline zone
    s.box(5.0,14.0,-5.0,5.0,EAVE,13.6,mat="trim")  # concrete penthouse, enlarged
    s.box(4.8,14.2,-5.2,5.2,13.6,13.85,mat="roof")

def identity(s):
    for y in (-15.5,-9.5,-3.5,2.5,8.5,14.5):
        s.win(((20.7,-19.4),(20.7,18.2)),(y+19.4)/37.6,2.5,0.55,3.55)  # storefronts
    s.win(((20.7,-19.4),(20.7,18.2)),0.5,2.1,0.15,3.55,"door")
    for y in (-16.5,-13.0,-9.5,-4.8,-1.6,1.6,4.8,9.5,13.0,16.5):
        s.win(((20.7,-19.4),(20.7,18.2)),(y+19.4)/37.6,1.15,4.65,7.15)
        s.win(((20.7,-19.4),(20.7,18.2)),(y+19.4)/37.6,1.15,7.95,10.45)
    for x in (3.5,8.5,13.5,18.0):
        s.win(((-0.5,-19.4),(20.7,-19.4)),(x+0.5)/21.2,1.1,4.65,7.15)
        s.win(((20.7,18.2),(-0.5,18.2)),(20.7-x)/21.2,1.1,4.65,7.15)
        s.win(((20.7,18.2),(-0.5,18.2)),(20.7-x)/21.2,1.1,7.95,10.45)
    for y in (-8.5,-4.0,0.5):
        s.win(((-21.5,3.7),(-21.5,-11.7)),(3.7-y)/15.4,1.2,2.2,5.6)

def finish(s):
    for y in (-18.2,-11.2,-5.9,5.9,11.2,17.0):  # six east pilasters
        s.box(20.6,21.18,y-0.48,y+0.48,0,EAVE,mat="wall")
        s.box(20.56,21.26,y-0.62,y+0.62,0,0.9,mat="trim")  # sandstone bases
        s.box(20.56,21.26,y-0.62,y+0.62,10.55,11.2,mat="trim")  # capitals
    s.band(-0.5,20.7,-19.4,18.2,10.72,11.22,mat="trim",off=0.08)
    for h in (3.95,7.3): s.box(20.68,20.92,-19.2,18.0,h,h+0.3,mat="trim")  # floor bands
    s.box(20.72,21.05,-5.2,5.0,11.22,12.55,mat="accent")  # parapet sign board
    s.box(20.68,21.1,-5.4,5.2,12.55,12.75,mat="trim")
    for y in (-15.5,-9.5,-3.5,2.5,8.5,14.5):  # storefront bulkheads/transoms
        s.box(20.68,20.95,y-1.35,y+1.35,0.05,0.55,mat="trim")
        s.box(20.68,20.95,y-1.35,y+1.35,3.55,3.9,mat="trim")
    s.seg((-0.5,-19.4),(20.7,-19.4),0,EAVE,"trim",0.04)  # stucco south side
    s.seg((20.7,18.2),(-0.5,18.2),0,EAVE,"trim",0.04)  # stucco north side
    s.chimney(-14.0,-6.0,8.6,11.4,1.0,mat="accent")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.2m three stories, parapet total 12.1m from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
