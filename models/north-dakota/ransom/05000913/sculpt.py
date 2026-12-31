#!/usr/bin/env python3
"""Mizpah Lodge Building (05000913), 260 Front St., Sheldon.
Evidence: Two-story salmon-brick block c.30x80ft over granite cellar, common wall west with single-story brick block; facade three bays between corner pilasters, center four-light deadlight flanked by 1/1 sash, flanking larger 1/1 sash, red sandstone sill/lintel bands, keystone/name block, stepped corbeled cornice, altered storefront with glass-block transom. Section 7 + Photos read/viewed 2026-12-30.
Match: held assumptive nearest: 311.7m2 footprint 10.9m from NRHP point; long axis and 24m length converge with 80ft nomination length, width includes west strip. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='05000913'; NAME='Mizpah Lodge Building'; GERS='17164c5a-6037-44c2-8e53-36ea1d18bd85'
ANG=-70; EAVE=7.2; TOTAL=7.8
WALL=[0.72, 0.45, 0.32, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-97.49217348, 46.58921136)
FOOTPRINTS=[
 {"gersId": '17164c5a-6037-44c2-8e53-36ea1d18bd85', "version": 2, "outline": [[-97.4921518, 46.5893086], [-97.492311, 46.58927], [-97.492206, 46.5890655], [-97.4920468, 46.5891041], [-97.4921518, 46.5893086]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b96a436a7f5f58c03320d6766e4b4740821dff05825f58c0c84109336d4b47404739984d805f58c0d7d9907f664b47407e86dcb17d5f58c042b85dc3674b4740b96a436a7f5f58c03320d6766e4b4740',-97.49217348,46.58921136)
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
    s.walls(U0,U1,V0,V0+9.3,0,EAVE)
    s.box(U0,U1,V0,V0+9.3,EAVE,TOTAL,mat="roof")
    s.walls(U0,U1,V0+9.3,V1,0,3.6,sides="NESW")
    s.box(U0,U1,V0+9.3,V1,3.6,3.95,mat="roof")

def identity(s):
    for t in (0.13,0.36,0.59): s.win(SEG_E,t,1.15,4.15,6.35)
    s.win(SEG_E,0.36,1.7,0.35,3.0,"door")
    s.win(SEG_E,0.13,2.0,0.7,2.9); s.win(SEG_E,0.59,2.0,0.7,2.9)
    for t in (0.2,0.45,0.7,0.9): s.win(SEG_S,t,0.95,4.15,6.1)

def finish(s):
    s.band(U0,U1,V0,V0+9.3,6.75,7.2,mat="trim",off=0.1)
    s.band(U0,U1,V0,V0+9.3,3.95,4.18,mat="trim",off=0.06)
    s.box(U1-0.25,U1+0.05,V0+3.9,V0+5.4,6.25,6.85,mat="trim")
    s.steps(SEG_E,0.36,w=2.0,top=0.35,n=2)
    # stage-5 fix: legible 3-bay facade, stepped corbeled cornice, glass-block storefront
    for i,off in enumerate((0.08,0.16,0.24)): s.band(U0,U1,V0,V0+9.3,6.5+i*0.24,6.74+i*0.24,mat="trim",off=off)
    for v in (V0+0.35,V0+8.95): s.box(U1-0.12,U1+0.22,v-0.32,v+0.32,0.35,6.55,mat="trim")  # corner pilasters
    s.box(U1-0.1,U1+0.3,V0+3.75,V0+5.55,6.1,6.95,mat="accent")  # keystone/name block, enlarged
    s.win(SEG_E,0.36,1.05,4.15,6.35)  # centre four-light deadlight, regular rect
    for v in (V0+4.35,V0+4.95): s.box(U1-0.02,U1+0.14,v-0.05,v+0.05,4.15,6.35,mat="trim")
    for v0,v1 in ((V0+0.7,V0+3.3),(V0+6.0,V0+8.6)):  # glass-block transom bands over storefront
        s.box(U1-0.05,U1+0.2,v0,v1,2.95,3.6,mat="trim")
        for i in range(1,5): s.box(U1+0.05,U1+0.24,v0+(v1-v0)*i/5-0.04,v0+(v1-v0)*i/5+0.04,2.95,3.6,mat="accent")
    for t in (0.8,0.93): s.win(SEG_E,t,1.5,0.7,2.75)  # west single-story strip storefront, not a shed
    s.box(U1-0.08,U1+0.2,V0+9.3,V1,3.15,3.65,mat="trim")  # strip parapet/sign band
    for t in (0.2,0.45,0.7): s.win(SEG_S,t,0.95,0.8,2.9)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m two-story block from photos; parapet total 7.8m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
