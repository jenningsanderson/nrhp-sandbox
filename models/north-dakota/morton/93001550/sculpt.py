#!/usr/bin/env python3
"""Rehm, Louis, Barn (93001550), 2.5 mi. N of Hebron, Hebron.
Evidence: Gothic-arch (arched-roof) dairy barn on concrete foundation, long rectangular plan, side lean-to addition with own gable, large X-braced doors in gable ends, small square windows in rows along sides and ends, two cupolas on ridge, windmill excluded. Section 7 + Photos read/viewed 2026-12-30.
Match: held assumptive nearest: 319.0m2 29.3x13.5m footprint 16.6m from point; barn scale/plan converges. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='93001550'; NAME='Rehm, Louis, Barn'; GERS='6268a437-5bda-43ab-b7a3-76f63b12be8b'
ANG=4; EAVE=4.0; TOTAL=9.2
WALL=[0.5, 0.18, 0.14, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.94, 0.92, 0.88, 1]; TEXTURE='clapboard'
ANCHOR=(-102.0639114077, 46.927021)
FOOTPRINTS=[
 {"gersId": '6268a437-5bda-43ab-b7a3-76f63b12be8b', "version": 4, "outline": [[-102.0638425, 46.9270564], [-102.0638465, 46.9270984], [-102.0641296, 46.927086], [-102.0641195, 46.9269784], [-102.0640714, 46.9269805], [-102.0640701, 46.9269659], [-102.0638991, 46.9269733], [-102.0639015, 46.9269989], [-102.063824, 46.9270023], [-102.0638244, 46.9270059], [-102.0637362, 46.9270098], [-102.063741, 46.9270608], [-102.0638425, 46.9270564]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000001366dafe158459c014c6bbc8a9764740b35da10f168459c043160e29ab76474028ad09b31a8459c02c4a09c1aa7647404ce2ac881a8459c0990c6c3aa7764740f9e6edbe198459c0cec3094ca7764740b1097ab9198459c0ec8090d1a67647409b2f40ec168459c0f2e1a30fa7764740952a51f6168459c0c87663e6a7764740cb2c42b1158459c08ce8e802a8764740f5abefb2158459c07ad91b21a876474090a4ff40148459c02709d341a8764740849a2155148459c0a9b3a4eda97647401366dafe158459c014c6bbc8a9764740',-102.0639114077,46.927021)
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
    s.walls(U0,U1,V0+2.2,V1,0,EAVE)
    s.roof_gable(U0,U1,V0+2.2,V1,EAVE,TOTAL,axis="u")
    s.walls(CU+1,U1-1,V0,V0+2.4,0,2.9)
    s.roof_gable(CU+1,U1-1,V0,V0+2.4,2.9,4.6,axis="u")

def identity(s):
    s.win(SEG_W,0.58,3.2,0.2,3.6,"door")
    s.win(SEG_E,0.58,3.2,0.2,3.6,"door")
    for t in (0.12,0.28,0.44,0.6,0.76,0.9):
        s.win(((U0,V1),(U1,V1)),t,0.8,1.5,2.5)
        s.win(((U0,V0+2.2),(U1,V0+2.2)),t,0.8,1.5,2.5)
    for t in (0.3,0.5,0.7): s.win(SEG_W,t,0.75,5.2,6.2)

def finish(s):
    for du in (-7,7):
        s.cyl(CU+du,CV+1.1,0.55,9.0,10.0,mat="trim",seg=8)
        s.cone(CU+du,CV+1.1,0.85,10.0,10.9,seg=8)
    s.band(U0,U1,V0+2.2,V1,0,0.45,mat="accent",off=0.05)
    # stage-5 fix: Gothic-arch roof profile overlay, X-braced end doors, small-window rows, lean-to
    vm=(V0+2.2+V1)/2
    s.roof_shed_v(U0-0.15,U1+0.15,V0+2.05,vm-2.6,4.05,6.35); s.roof_shed_v(U0-0.15,U1+0.15,vm-2.6,vm,6.35,9.25)
    s.roof_shed_v(U0-0.15,U1+0.15,vm,vm+2.6,9.25,6.35); s.roof_shed_v(U0-0.15,U1+0.15,vm+2.6,V1+0.15,6.35,4.05)
    for u,sgn in ((U0,-1),(U1,1)):
        for i in range(6):  # X brace as stepped diagonal battens on end door
            v=vm-1.55+i*0.62; h=0.45+i*0.52
            s.box(u+sgn*0.22-0.14,u+sgn*0.22+0.14,v-0.3,v+0.3,h,h+0.42,mat="trim")
            s.box(u+sgn*0.22-0.14,u+sgn*0.22+0.14,v-0.3,v+0.3,3.05-i*0.52,3.47-i*0.52,mat="trim")
        for t in (0.22,0.38,0.74,0.88): s.win(SEG_W if sgn<0 else SEG_E,t,0.72,1.6,2.45)
    for t in (0.05,0.2,0.36,0.52,0.68,0.84,0.96):
        s.win(((U0,V1),(U1,V1)),t,0.78,2.75,3.55)  # upper small-square row, north
        s.win(((U0,V0+2.2),(U1,V0+2.2)),t,0.78,2.75,3.55)
    for t in (0.25,0.5,0.75): s.win(((CU+1,V0),(U1-1,V0)),t,0.95,0.9,2.25)  # lean-to windows
    s.band(CU+1,U1-1,V0,V0+2.4,2.55,2.9,mat="trim",off=0.08)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m; arched/gable ridge total 9.2m from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
