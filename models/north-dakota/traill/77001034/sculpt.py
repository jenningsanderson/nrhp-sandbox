#!/usr/bin/env python3
"""Mayville Public Library (77001034), Center Ave., N., Mayville.
Evidence read/viewed 2026-12-30: 1-story russet brick library, raised basement, cruciform plan, stone water table/sills, round-arch entrance west with fanlight, Composite columns/architrave, bracketed cornice, quoins, parapet of blind arches with half-sphere pilaster caps, LIBRARY lettering + 1900 date blocks; original dome removed 1933, modelled as nomination-era flat roof behind parapet. Original drawing viewed.
Match: confident: named footprint, score 63.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001034'; NAME='Mayville Public Library'; GERS='b94053b4-739a-4bba-8d6e-1d1388223bb1'
ANG=0; EAVE=5.8; TOTAL=6.8
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.55, 0.52, 1]; TEXTURE='brick'
ANCHOR=(-97.3262712, 47.5010493)
FOOTPRINTS=[
 {"gersId": 'b94053b4-739a-4bba-8d6e-1d1388223bb1', "version": 2, "outline": [[-97.3261853, 47.5011101], [-97.3262272, 47.5010999], [-97.3262456, 47.5011345], [-97.3263721, 47.5011038], [-97.3263538, 47.5010692], [-97.3263929, 47.5010597], [-97.3263553, 47.5009889], [-97.3263161, 47.5009984], [-97.3262978, 47.5009639], [-97.3261712, 47.5009946], [-97.3261896, 47.5010291], [-97.3261477, 47.5010393], [-97.3261853, 47.5011101]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e7fb4e38e05458c0ff98316024c0474034c40ce8e05458c0b243a10a24c04740b09d3935e15458c0db32e02c25c04740ebf4cd47e35458c05f73582b24c04740397b0cfbe25458c03684190923c0474062c90b9fe35458c0fa6b68b922c0474015185701e35458c05b947e6720c04740216aec5ce25458c096ac2fb720c047406ff02a10e25458c0027dc7951fc047406a392bfddf5458c07e3c4f9720c04740e712584ae05458c0126cb7b821c047409a4a9a9adf5458c060c1470e22c04740e7fb4e38e05458c0ff98316024c04740',-97.3262712,47.5010493)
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
    s.walls(X(0.28),X(0.72),Y(0.22),Y(0.78),0,5.8)
    s.box(X(0.28),X(0.72),Y(0.22),Y(0.78),5.8,6.5,mat='roof')
    s.walls(X(0.05),X(0.28),Y(0.34),Y(0.66),0,5.8)
    s.box(X(0.05),X(0.28),Y(0.34),Y(0.66),5.8,6.5,mat='roof')
    s.walls(X(0.72),X(0.95),Y(0.34),Y(0.66),0,5.8)
    s.box(X(0.72),X(0.95),Y(0.34),Y(0.66),5.8,6.5,mat='roof')
    s.walls(X(0.38),X(0.62),Y(0.78),Y(0.95),0,5.8)
    s.box(X(0.38),X(0.62),Y(0.78),Y(0.95),5.8,6.5,mat='roof')
    s.walls(X(0.38),X(0.62),Y(0.05),Y(0.22),0,5.8)
    s.box(X(0.38),X(0.62),Y(0.05),Y(0.22),5.8,6.5,mat='roof')

def identity(s):
    s.win(((X(0.05),Y(0.66)),(X(0.05),Y(0.34))),0.500,1.7,0.8,4.4,"arch")
    s.win(((X(0.28),Y(0.78)),(X(0.72),Y(0.78))),0.167,1.2,1.9,4.9,"arch")
    s.win(((X(0.28),Y(0.78)),(X(0.72),Y(0.78))),0.500,1.2,1.9,4.9,"arch")
    s.win(((X(0.28),Y(0.78)),(X(0.72),Y(0.78))),0.833,1.2,1.9,4.9,"arch")
    s.win(((X(0.72),Y(0.22)),(X(0.28),Y(0.22))),0.167,1.2,1.9,4.9,"arch")
    s.win(((X(0.72),Y(0.22)),(X(0.28),Y(0.22))),0.500,1.2,1.9,4.9,"arch")
    s.win(((X(0.72),Y(0.22)),(X(0.28),Y(0.22))),0.833,1.2,1.9,4.9,"arch")
    s.win(((X(0.95),Y(0.34)),(X(0.95),Y(0.66))),0.250,1.2,1.9,4.9,"arch")
    s.win(((X(0.95),Y(0.34)),(X(0.95),Y(0.66))),0.750,1.2,1.9,4.9,"arch")
    s.win(((X(0.38),Y(0.95)),(X(0.62),Y(0.95))),0.250,1.1,1.9,4.9,"arch")
    s.win(((X(0.38),Y(0.95)),(X(0.62),Y(0.95))),0.750,1.1,1.9,4.9,"arch")
    s.win(((X(0.62),Y(0.05)),(X(0.38),Y(0.05))),0.250,1.1,1.9,4.9,"arch")
    s.win(((X(0.62),Y(0.05)),(X(0.38),Y(0.05))),0.750,1.1,1.9,4.9,"arch")
    s.column(X(0.03),Y(0.40),0.8,5.2,r=0.22)
    s.column(X(0.03),Y(0.60),0.8,5.2,r=0.22)
    s.box(X(0.01),X(0.06),Y(0.34),Y(0.66),5.2,5.8,mat='trim')

def finish(s):
    s.band(X(0.28),X(0.72),Y(0.22),Y(0.78),5.8,6.5,mat='wall',off=0.08)
    s.band(X(0.28),X(0.72),Y(0.22),Y(0.78),0,0.9,mat='trim',off=0.07)
    s.steps(((X(0.05),Y(0.66)),(X(0.05),Y(0.34))),0.5,w=2.6,top=0.9,n=5)
    s.box(X(0.02),X(0.05),Y(0.42),Y(0.58),6.0,6.7,mat='trim')

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.34,0.44,0.56,0.66): s.win(((X(0.28),Y(0.78)),(X(0.72),Y(0.78))),f,0.95,5.85,6.55,'arch')  # blind-arch parapet, north
    for f in (0.34,0.44,0.56,0.66): s.win(((X(0.72),Y(0.22)),(X(0.28),Y(0.22))),f,0.95,5.85,6.55,'arch')  # blind-arch parapet, south
    for x,y in ((0.28,0.22),(0.28,0.78),(0.72,0.22),(0.72,0.78)):
        for h in (1.2,2.4,3.6,4.8): s.box(X(x)-0.30,X(x)+0.30,Y(y)-0.30,Y(y)+0.30,h,h+0.55,mat='trim')  # quoins
    s.box(X(0.015),X(0.055),Y(0.40),Y(0.60),5.85,6.55,mat='trim')  # LIBRARY lettering board over west arch
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m, total 6.8m from Section 7/photo proportions; Overture height 5.318912506103516.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
