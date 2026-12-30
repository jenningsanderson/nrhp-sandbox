#!/usr/bin/env python3
"""Ophaug, Nels, Barn (100010902), 3087 116th Ave NE, McVille.
Evidence read/viewed 2026-12-30: Text and Photos PDFs not digitized (labelled); listed 2024-10-24, Common Farm and Ranch Barns in ND MPS. Web photo summary 2026-12-30: large red gambrel-roof bank barn, white trim, white lower doors, small windows, silo to left, cut into hill; silo outside footprint not modelled. Mapillary panorama search 500m: none. Unverified comment about barn removal not treated as demolition.
Match: certain: point-in-footprint, 383.1m2 rotated barn rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='100010902'; NAME='Ophaug, Nels, Barn'; GERS='f9871d1a-678b-4b7c-80b3-0e7422886e73'
ANG=-7; EAVE=5.4; TOTAL=8.6
WALL=[0.62, 0.16, 0.13, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.25, 0.2, 0.18, 1]; TEXTURE='clapboard'
ANCHOR=(-98.09987125,47.8581585)
FOOTPRINTS=[
 {"gersId": 'f9871d1a-678b-4b7c-80b3-0e7422886e73', "version": 4, "outline": [[-98.09968, 47.85811], [-98.099702, 47.858236], [-98.100063, 47.858207], [-98.10004, 47.858081], [-98.09968, 47.85811]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000050000002e043928618658c06f2f698cd6ed474021567f84618658c0fb1f60addaed47408a22a46e678658c061191bbad9ed4740ae122c0e678658c0d4282499d5ed47402e043928618658c06f2f698cd6ed4740',-98.09987125,47.8581585)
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
    s.walls(U0,U1,V0,V1,0,3.3)  # lower bank level
    s.roof_shed_v(U0,U1,V0,V0+2.05,3.3,5.75,over=0.32)  # steep lower gambrel slopes
    s.roof_shed_v(U0,U1,V1-2.05,V1,5.75,3.3,over=0.32)
    s.roof_gable(U0,U1,V0+2.05,V1-2.05,5.75,TOTAL,axis="u",over=0.32,gable="wall")
    for u in (U0+0.04,U1-0.04):  # gambrel-profile red end walls
        prof=[(V0,3.3),(V0+2.05,5.75),(CV,TOTAL),(V1-2.05,5.75),(V1,3.3)]
        for i in range(1,4):
            s.B.g.triangle("wall",P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))

def identity(s):
    for t in (0.22,0.5,0.78):
        s.win(SEG_S,t,2.4,0.1,2.9,"door")
        u=U0+WD*t; s.box(u-1.15,u+1.15,V0-0.16,V0-0.04,0.12,2.88,mat="trim")  # white door leaves
        s.box(u-1.15,u+1.15,V0-0.2,V0-0.14,1.42,1.6,mat="accent")
        s.box(u-0.09,u+0.09,V0-0.2,V0-0.14,0.12,2.88,mat="accent")
    for t in (0.14,0.36,0.64,0.86): s.win(SEG_S,t,0.8,3.8,4.9)
    for t in (0.2,0.5,0.8): s.win(SEG_N,t,0.8,1.4,2.5)
    s.win(SEG_E,0.5,1.6,3.6,5.6,"door")  # hay door, east gable
    s.win(SEG_W,0.5,1.2,0.2,2.6,"door")
    s.win(SEG_E,0.5,0.8,6.2,7.3)

def finish(s):
    s.band(U0,U1,V0,V1,3.18,3.48,mat="trim",off=0.1)  # white trim at gambrel break
    for u in (U0+0.1,U1-0.1):
        for v in (V0+0.1,V1-0.1): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,3.3,mat="trim")  # corner boards
    s.box(U0-0.1,U1+0.1,V0+1.9,V0+2.2,5.62,5.88,mat="trim")  # white gambrel-break trim
    s.box(U0-0.1,U1+0.1,V1-2.2,V1-1.9,5.62,5.88,mat="trim")
    s.band(U0,U1,V0,V1,0.0,0.5,mat="trim",off=0.05)  # bank foundation
    s.box(CU-1.4,CU+1.4,V0-0.35,V0-0.05,3.45,3.65,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Bank-barn eave 5.4m, gambrel ridge 8.6m estimated from footprint span and photo summary; no digitized nomination dims.',photo_credit='Web photo summary 2026-12-30 (NPS Text/Photos not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
