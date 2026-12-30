#!/usr/bin/env python3
"""Lisbon Opera House (79003727), 413 Main Ave., Lisbon.
Evidence: Three-story bearing-wall brick opera house, basement, fieldstone foundation, flat tin roof between stepped low parapet lateral walls, brick corbeling and window arches; facade 3-1-3 fenestration all stories, 1/1 sash upper, altered tile storefront with plate glass; stage at far east end, horseshoe balcony. Section 7 + Photos read/viewed 2026-12-30; ghost sign on long north wall.
Match: score 37.0 >=34, 3.0m from NRHP point, 549.2m2; long block between one-story commercial neighbors as described. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='79003727'; NAME='Lisbon Opera House'; GERS='cf8151dd-fe88-4dbb-b482-f3a6fce773bd'
ANG=0; EAVE=11.0; TOTAL=11.8
WALL=[0.55, 0.26, 0.18, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-97.6810476333, 46.4423568)
FOOTPRINTS=[
 {"gersId": 'cf8151dd-fe88-4dbb-b482-f3a6fce773bd', "version": 2, "outline": [[-97.6808735, 46.4424259], [-97.681341, 46.4424251], [-97.6813405, 46.4422875], [-97.6809843, 46.4422881], [-97.680873, 46.4422883], [-97.6808735, 46.4424259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000a3cd716e936b58c0a2b37169a1384740221b48179b6b58c0fbb6bb62a13847402e3c2f159b6b58c0fdf675e09c384740ba652c3f956b58c07a747ee59c384740afee586c936b58c0a4f32be79c384740a3cd716e936b58c0a2b37169a1384740',-97.6810476333,46.4423568)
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
    s.box(U0+0.4,U1-0.4,V0+0.4,V1-0.4,EAVE,TOTAL-0.35,mat="roof")
    s.box(U0,U0+1.2,V0,V1,EAVE,TOTAL,mat="wall")
    s.box(U1-1.2,U1,V0,V1,EAVE,TOTAL,mat="wall")

def identity(s):
    for h0,h1 in ((4.3,6.6),(7.8,10.1)):
        for t in (0.16,0.34,0.5,0.66,0.84): s.win(SEG_E,t,1.05,h0,h1,"arch")
        for t in (0.12,0.24,0.36,0.48,0.6,0.72,0.84): s.win(SEG_N,t,1.0,h0,h1,"arch")
    for t in (0.25,0.5,0.75): s.win(SEG_E,t,2.4,0.5,3.2)
    s.win(SEG_N,0.08,1.2,0.3,2.8,"door")

def finish(s):
    s.band(U0,U1,V0,V1,10.45,11.0,mat="trim",off=0.1)
    s.band(U0,U1,V0,V1,3.55,3.9,mat="trim",off=0.07)
    s.box(CU-6,CU+6,V1-0.08,V1+0.12,8.6,10.3,mat="trim")  # ghost-sign board, lettering not modelled
    # stage-5 fix: 3-1-3 grouping piers, corbeling, storefront, long-wall fenestration
    for v in (V0+4.6,V0+6.9,V0+8.4,V0+10.7): s.box(U1-0.1,U1+0.2,v-0.28,v+0.28,3.9,10.45,mat="wall")  # group piers
    s.brackets(SEG_E,10.45,n=9); s.brackets(SEG_N,10.45,n=18); s.brackets(SEG_S,10.45,n=18)
    for h0,h1 in ((4.3,6.6),(7.8,10.1)):
        for t in (0.12,0.24,0.36,0.48,0.6,0.72,0.84): s.win(SEG_S,t,1.0,h0,h1,"arch")
        for t in (0.2,0.4,0.6,0.8): s.win(SEG_W,t,1.0,h0,h1,"arch")
    s.box(U1-0.06,U1+0.18,V0+0.6,V1-0.6,3.15,3.75,mat="accent")  # altered tile storefront band
    for t in (0.25,0.5,0.75): s.box(U1+0.02,U1+0.2,V0+DP*t-0.07,V0+DP*t+0.07,0.5,3.2,mat="trim")  # plate-glass dividers
    s.box(CU-5.4,CU+5.4,V1+0.02,V1+0.2,8.85,10.05,mat="wall")  # ghost-sign field inset in trim board
    s.band(U0,U1,V0,V1,0,0.8,mat="accent",off=0.07)  # fieldstone foundation

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m three stories from photos; stepped parapet total 11.8m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
