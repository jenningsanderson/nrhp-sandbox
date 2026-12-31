#!/usr/bin/env python3
"""Hotel Berry (82001343), 100 W. Central Ave., Velva.
Evidence: Three-story six-by-four-bay rectangular brick hotel fronting two streets; hard-brick front facades divided by pilasters (three east, four south), brick corbelling, stone lintels/flat jack arches upper, large single-pane first-floor windows with stained/leaded transoms, decorative wood cornice on brackets at parapet, four brick chimneys, sandstone foundation, canted main entrance SE corner behind square brick column. Section 7 + Photos read/viewed 2026-12-30.
Match: held assumptive nearest: 206.7m2 18.6x11.0m footprint 7.8m from point; six-by-four bay hotel form converges, rival footprint NE noted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='82001343'; NAME='Hotel Berry'; GERS='0f2e79ec-bf8f-4ce7-b108-90ad40aad16b'
ANG=-14; EAVE=10.8; TOTAL=11.6
WALL=[0.42, 0.2, 0.15, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-100.93215512, 48.06014942)
FOOTPRINTS=[
 {"gersId": '0f2e79ec-bf8f-4ce7-b108-90ad40aad16b', "version": 1, "outline": [[-100.9320435, 48.0601716], [-100.9322856, 48.0602129], [-100.9323226, 48.0601161], [-100.9320804, 48.0600749], [-100.9320435, 48.0601716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c3bcc799a63b59c0f112f7b3b307484008a23891aa3b59c00f266a0eb50748409714692cab3b59c046bb65e2b107484087cf8c34a73b59c0bd67c988b0074840c3bcc799a63b59c0f112f7b3b3074840',-100.93215512,48.06014942)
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
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat="roof")

def identity(s):
    for h0,h1 in ((4.4,6.7),(7.9,10.2)):
        for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(SEG_S,t,1.05,h0,h1)
        for t in (0.16,0.38,0.62,0.84): s.win(SEG_E,t,1.0,h0,h1)
    for t in (0.14,0.32,0.5,0.68): s.win(SEG_S,t,1.9,0.7,3.4)
    s.win(SEG_S,0.9,1.6,0.3,3.1,"door")
    for t in (0.3,0.65): s.win(SEG_E,t,1.7,0.7,3.4)

def finish(s):
    s.band(U0,U1,V0,V1,10.35,10.8,mat="trim",off=0.12)
    s.brackets(SEG_S,10.35,n=12); s.brackets(SEG_E,10.35,n=8)
    for du in (-6,-2,2,6): s.chimney(CU+du,CV,11.2,12.4,0.75)
    s.band(U0,U1,V0,V1,0,0.7,mat="accent",off=0.06)
    # stage-5 fix: pilasters, bracketed cornice, leaded transoms, canted corner entrance
    for i in range(5):
        u=U0+WD*i/4; s.box(u-0.3,u+0.3,V0-0.2,V0+0.12,3.6,10.35,mat="wall")  # south pilasters (4 bays divisions)
    for i in range(4):
        v=V0+DP*i/3; s.box(U1-0.12,U1+0.2,v-0.3,v+0.3,3.6,10.35,mat="wall")  # east pilasters
    s.brackets(SEG_S,10.35,n=16); s.brackets(SEG_E,10.35,n=10)
    s.band(U0,U1,V0,V1,10.72,11.05,mat="trim",off=0.18)  # decorative wood cornice cap
    for t in (0.14,0.32,0.5,0.68):
        u=U0+WD*t; s.box(u-0.95,u+0.95,V0-0.17,V0+0.03,2.95,3.45,mat="trim")  # stained/leaded transom
        for du in (-0.48,0,0.48): s.box(u+du-0.04,u+du+0.04,V0-0.2,V0,2.95,3.45,mat="accent")
    s.prism([(U1-1.7,V0),(U1,V0+1.7),(U1,V0)],0,3.7,mat="wall",cap="trim")  # canted SE corner, no protruding column
    s.win(((U1-1.7,V0),(U1,V0+1.7)),0.5,1.35,0.3,3.15,"door")
    s.steps(((U1-1.7,V0),(U1,V0+1.7)),0.5,w=1.9,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8m three stories; parapet/cornice total 11.6m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
