#!/usr/bin/env python3
"""Glick, Levi, Round Barn (86002760), ND 38, Surrey.
Evidence read/viewed 2026-12-30: Levi Glick Round Barn 1923 masonry blue-glazed clay tile, 60ft diameter, interior concrete stave silo projecting through roof center as cap, parabolic/hemispherical arched roof replaced lower 1949, glass-block windows replacing 2/2, ventilation holes, 10x18ft brick milkhouse addition NW metal siding. Section 7 read; Photos PDF fetched.
Match: reassigned: 248m2 20x19m outline at nomination coords matches 60ft-diameter round barn; smaller fragments rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='86002760'; NAME='Glick, Levi, Round Barn'; GERS='16a45da2-f534-4e5c-8bca-8267e5333c78'
ANG=-43.5; EAVE=5.5; TOTAL=10.5
WALL=[0.38, 0.46, 0.58, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.7, 0.68, 0.62, 1]; TEXTURE='brick'
ANCHOR=(-101.17202345454547,48.224614045454544)
FOOTPRINTS=[
 {"gersId": '16a45da2-f534-4e5c-8bca-8267e5333c78', "version": 1, "outline": [[-101.1719324, 48.2245512], [-101.1719316, 48.2245517], [-101.1718946, 48.2246111], [-101.1719316, 48.2246706], [-101.1720129, 48.224695], [-101.1720208, 48.2246952], [-101.17211, 48.2246706], [-101.1721464, 48.2246192], [-101.1721469, 48.2246111], [-101.17211, 48.2245517], [-101.1720208, 48.2245271], [-101.1719324, 48.2245512]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000dcc7c0f0004b59c08723fe17be1c484088c965ed004b59c06fe12f1cbe1c4840fa563552004b59c0c768780ec01c484088c965ed004b59c0b5af9701c21c48405eff6442024b59c0904946cec21c4840d58e8763024b59c0bac8f3cfc21c48402254a9d9034b59c0b5af9701c21c4840f2875572044b59c0df066b52c01c4840e6666e74044b59c0c768780ec01c48402254a9d9034b59c06fe12f1cbe1c4840d58e8763024b59c06ac8d34dbd1c4840dcc7c0f0004b59c08723fe17be1c4840',-101.17202345454547,48.224614045454544)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.cyl(X(0.5),Y(0.5),min(WD,DP)/2-0.3,0,5.5,mat="wall",seg=28)
    s.cyl(X(0.5),Y(0.5),2.2,0,11.7,mat="accent",seg=16)
    s.walls(X(0.02),X(0.2),Y(0.78),Y(0.96),0,3.2)
    s.box(X(0.02),X(0.2),Y(0.78),Y(0.96),3.2,3.6,mat="roof")

def identity(s):
    s.win(((X(0.38),Y(0.06)),(X(0.62),Y(0.06))),0.5,2.6,0.15,3.6,"door")
    s.win(((X(0.16),Y(0.2)),(X(0.3),Y(0.08))),0.5,1.0,2.2,3.4,"rect")
    s.win(((X(0.7),Y(0.08)),(X(0.84),Y(0.2))),0.5,1.0,2.2,3.4,"rect")

def finish(s):
    pass  # stage-5: stray eave frame band removed

def stage5(s):
# stepped parabolic dome profile, glass-block windows + vents around drum
    R=min(WD,DP)/2
    for i in range(7):
        t0=i/7; t1=(i+1)/7
        r=R*math.sqrt(max(0.08,1-t0*t0))
        s.cyl(X(0.5),Y(0.5),r,5.5+4.6*t0,5.5+4.6*t1+0.06,mat="roof",seg=28)
    for k in range(8):
        a=math.radians(22.5+k*45); cx,cy=X(0.5)+math.cos(a)*(R-0.25),Y(0.5)+math.sin(a)*(R-0.25)
        tx,ty=-math.sin(a),math.cos(a)
        s.win(((cx-tx*0.85,cy-ty*0.85),(cx+tx*0.85,cy+ty*0.85)),0.5,1.25,2.3,3.9,"rect",mat="accent")
        s.win(((cx-tx*0.4,cy-ty*0.4),(cx+tx*0.4,cy+ty*0.4)),0.5,0.55,4.55,5.15,"disc")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5m, total 10.5m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
