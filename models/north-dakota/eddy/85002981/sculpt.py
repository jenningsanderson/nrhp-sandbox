#!/usr/bin/env python3
"""Eddy County Courthouse (85002981), 524 Central Ave., New Rockford.
Evidence read/viewed 2026-12-30: 1899-1900, two stories above cut-stone basement, brick, hipped roof with four small dormer gables one per side, central lantern tower with pendentive/four-webbed domical vault, multipaned tower windows, nonfunctional oculus each side, paired two-story pilasters bracketing entry, stone course separating base, main-floor tall windows, upper windows with added pane in arched brick surround. Photo from southwest; entrance centered on south front, steps. Section 7 + Photos read/viewed.
Match: certain: point-in-footprint, 375.2m2, 22.9x16.3m courthouse block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002981'; NAME='Eddy County Courthouse'; GERS='283c9385-bd99-4c2b-ac85-9d8802c99e1e'
ANG=0; EAVE=8.6; TOTAL=15.2
WALL=[0.6, 0.3, 0.22, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-99.13447070000001,47.680417250000005)
FOOTPRINTS=[
 {"gersId": '283c9385-bd99-4c2b-ac85-9d8802c99e1e', "version": 2, "outline": [[-99.1343178, 47.6803437], [-99.1343178, 47.6804908], [-99.1346236, 47.6804908], [-99.1346236, 47.6803437], [-99.1343178, 47.6803437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005391afa998c858c013c59a8015d747405391afa998c858c04c9d91521ad7474044d14dac9dc858c04c9d91521ad7474044d14dac9dc858c013c59a8015d747405391afa998c858c013c59a8015d74740',-99.13447070000001,47.680417250000005)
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
    s.roof_hip(U0,U1,V0,V1,EAVE,11.0,5.2)
    s.cyl(CU,CV,2.35,10.2,12.7,mat="wall",seg=8)  # central lantern tower
    s.cone(CU,CV,2.75,12.7,14.7,seg=8)  # domical vault approx
    s.cyl(CU,CV,0.16,14.6,TOTAL,mat="trim",seg=8)

def identity(s):
    s.win(SEG_S,0.5,2.0,0.9,3.6,"door")
    for t in (0.13,0.27,0.38,0.62,0.73,0.87):
        s.win(SEG_S,t,1.05,1.7,4.3); s.win(SEG_S,t,1.05,5.1,7.6,"arch")
        s.win(SEG_N,t,1.05,1.7,4.3); s.win(SEG_N,t,1.05,5.1,7.6,"arch")
    for t in (0.18,0.38,0.62,0.82):
        s.win(SEG_E,t,1.05,1.7,4.3); s.win(SEG_E,t,1.05,5.1,7.6,"arch")
        s.win(SEG_W,t,1.05,1.7,4.3); s.win(SEG_W,t,1.05,5.1,7.6,"arch")
    for t in (0.2,0.4,0.6,0.8): s.win(SEG_S,t,0.85,0.25,1.15)
    s.dormer(CU,V0+1.15,"S",8.55,w=1.5,h=1.7)
    s.dormer(CU,V1-1.15,"N",8.55,w=1.5,h=1.7)
    s.dormer(U1-1.15,CV,"E",8.55,w=1.5,h=1.7)
    s.dormer(U0+1.15,CV,"W",8.55,w=1.5,h=1.7)

def finish(s):
    s.band(U0,U1,V0,V1,0.0,1.35,mat="trim",off=0.07)  # cut-stone basement
    s.band(U0,U1,V0,V1,1.35,1.62,mat="trim",off=0.09)  # stone course
    s.band(U0,U1,V0,V1,8.15,8.6,mat="trim",off=0.09)
    for du in (-2.15,-1.55,1.55,2.15):  # paired pilasters bracketing entry
        s.box(CU+du-0.24,CU+du+0.24,V0-0.22,V0+0.05,1.35,8.3,mat="trim")
    s.steps(SEG_S,0.5,w=3.0,top=0.9,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m (basement+2 stories), lantern/dome total 15.2m from photos; Overture height 6.759m is a mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
