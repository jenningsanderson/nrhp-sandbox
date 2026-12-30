#!/usr/bin/env python3
"""Von Hoffman House (77001018), Broadway and 5th St., Medora.
Evidence: 1.5-story common-bond brick residence c.38x48ft, wood-shingled hip-gabled roof over broad fascia, 1-story front porch with hipped roof and pierced wooden posts, double-leaf front/rear doors, 2/2 double-hung sash with double brick-header arches, brick chimney. Section 7 + Photos read/viewed 2026-12-30.
Match: certain: point-in-footprint, name-sim 1.00 'Von Hoffman House', score 115.0, 192.8m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001018'; NAME='Von Hoffman House'; GERS='58810346-bc6b-4c96-9fa2-18e53e7ce01b'
ANG=-90; EAVE=4.2; TOTAL=7.4
WALL=[0.55, 0.26, 0.18, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-103.52176486, 46.91398516)
FOOTPRINTS=[
 {"gersId": '58810346-bc6b-4c96-9fa2-18e53e7ce01b', "version": 3, "outline": [[-103.5217029, 46.9139258], [-103.5217029, 46.9140725], [-103.5218584, 46.9140742], [-103.5218572, 46.9139275], [-103.5217029, 46.9139258]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009d6e8f9463e159c03efc4685fb7447409d6e8f9463e159c024d6e253007547402549c62066e159c0068f256200754740a8cbbd1b66e159c020b58993fb7447409d6e8f9463e159c03efc4685fb744740',-103.52176486,46.91398516)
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
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4)

def identity(s):
    s.win(SEG_E,0.5,1.7,0.35,2.7,"door")
    for t in (0.16,0.84): s.win(SEG_E,t,1.05,1.0,2.8)
    for t in (0.2,0.5,0.8): s.win(SEG_S,t,1.0,1.0,2.8); s.win(SEG_N,t,1.0,1.0,2.8)
    s.win(SEG_W,0.5,1.4,0.35,2.7,"door")

def finish(s):
    s.box(U1-0.1,U1+2.0,V0+2.2,V1-2.2,2.95,3.2,mat="roof")
    for dv in (-3.2,0,3.2): s.column(U1+1.75,CV+dv,0,2.95,r=0.1)
    s.chimney(CU-3,CV,6.2,8.1,0.85)
    s.dormer(CU,V1-2.6,"E",4.6,w=1.3,h=1.3,depth=1.6)
    # stage-5 fix: hip-gable gablet, double-header arches, pierced porch posts, 2/2 sash bars
    s.walls(U1-2.6,U1+0.15,CV-1.7,CV+1.7,4.0,5.9,sides="NESW")
    s.roof_gable(U1-2.6,U1+0.15,CV-1.7,CV+1.7,5.9,7.15,axis="u",over=0.18)  # front hip-gable gablet
    s.win(((U1+0.15,CV-1.7),(U1+0.15,CV+1.7)),0.5,0.95,4.45,5.65)
    for t in (0.16,0.84): s.win(SEG_E,t,1.28,0.95,3.05,"arch")  # double-header arch emphasis
    for t in (0.2,0.5,0.8):
        s.win(SEG_S,t,1.22,0.95,3.05,"arch"); s.win(SEG_N,t,1.22,0.95,3.05,"arch")
    for dv in (-3.2,0,3.2):  # pierced porch posts: paired slender columns + brackets
        s.column(U1+1.75,CV+dv-0.22,0,2.95,r=0.065); s.column(U1+1.75,CV+dv+0.22,0,2.95,r=0.065)
        s.box(U1+1.5,U1+2.0,CV+dv-0.42,CV+dv+0.42,2.62,2.95,mat="trim")
    s.rail(((U1+1.75,V0+2.4),(U1+1.75,CV-0.9)),0.1,0.95,n=8)
    s.rail(((U1+1.75,CV+0.9),(U1+1.75,V1-2.4)),0.1,0.95,n=8)
    s.band(U0,U1,V0,V1,3.85,4.2,mat="trim",off=0.14)  # broad fascia

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m 1.5 stories; hip-gable ridge total 7.4m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
