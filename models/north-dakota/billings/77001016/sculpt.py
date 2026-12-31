#!/usr/bin/env python3
"""Billings County Courthouse (77001016), 4th St. and 4th Ave., Medora.
Evidence: Oldest part first floor of 2-story frame central portion, clapboard walls, brick chimney at ridge, wood-shingled roofs; 1-story brick wings north and south with hipped roofs, barred windows in south wing/jail; second story 1913, gabled roof hipped at front/rear, courtroom above, BILLINGS COUNTY COURT HOUSE sign in front gable. Section 7 + Photos read/viewed 2026-12-30.
Match: reassignment by name/form: 'Billings County Courthouse Museum' 383.7m2 score 57.5 chosen; larger 'Billings Country Courthouse' 1048.8m2 south is the later courthouse, rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001016'; NAME='Billings County Courthouse'; GERS='02b2bbe1-69f7-4e61-9e9a-90d8a91358b3'
ANG=-90; EAVE=6.8; TOTAL=9.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.62, 0.40, 0.32, 1]; TEXTURE='clapboard'  # muted brick wings (stage-5 desaturation)
ANCHOR=(-103.5227255154, 46.9130543385)
FOOTPRINTS=[
 {"gersId": '02b2bbe1-69f7-4e61-9e9a-90d8a91358b3', "version": 2, "outline": [[-103.5226091, 46.913122], [-103.5226095, 46.9131644], [-103.5227973, 46.9131636], [-103.5227965, 46.913074], [-103.5228499, 46.9130738], [-103.522849, 46.9129753], [-103.5227952, 46.9129755], [-103.5227944, 46.9128892], [-103.5226374, 46.9128898], [-103.5226389, 46.9130678], [-103.5227225, 46.9130674], [-103.5227229, 46.9131216], [-103.5226091, 46.913122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e345706d72e159c00aa1832ee17447400dc51d6f72e159c08cef3092e2744740f97bce8275e159c0e5f27a8be2744740a67d737f75e159c0f969dc9bdf744740e14d6d5f76e159c0cfea2e9adf744740c3efa65b76e159c024c7e75fdc7447405fa0ff7975e159c04e469561dc7447400ba2a47675e159c0916fa58dd9744740a72a23e472e159c00eedad92d974474084c76dea72e159c0ed03da67df7447408998124974e159c09a057f64df744740b317c04a74e159c0b6a2282be1744740e345706d72e159c00aa1832ee1744740',-103.5227255154,46.9130543385)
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
    s.walls(CU-6,CU+6,V0+1,V1-1,0,EAVE)
    s.roof_gable(CU-6,CU+6,V0+1,V1-1,EAVE,TOTAL,axis="v")
    s.walls(U0,U0+8.5,V0+1.5,V1-1.5,0,3.6,mat="accent")
    s.roof_hip(U0,U0+8.5,V0+1.5,V1-1.5,3.6,5.4,3.0)
    s.walls(U1-8.5,U1,V0+1.5,V1-1.5,0,3.6,mat="accent")
    s.roof_hip(U1-8.5,U1,V0+1.5,V1-1.5,3.6,5.4,3.0)

def identity(s):
    s.win(((CU-6,V1-1),(CU+6,V1-1)),0.5,1.6,0.3,2.7,"door")
    for h0,h1 in ((1.0,2.7),(4.2,5.9)):
        for t in (0.18,0.82): s.win(((CU-6,V1-1),(CU+6,V1-1)),t,1.05,h0,h1)
    for seg in (((U0,V1-1.5),(U0+8.5,V1-1.5)),((U1-8.5,V1-1.5),(U1,V1-1.5))):
        for t in (0.25,0.55,0.85): s.win(seg,t,0.95,1.0,2.6)

def finish(s):
    s.box(CU-2.6,CU+2.6,V1-1.15,V1-0.85,6.9,8.1,mat="trim")  # gable sign board
    s.chimney(CU-3.5,CV,7.8,9.7,0.8,mat="accent")
    s.steps(((CU-6,V1-1),(CU+6,V1-1)),0.5,w=2.2,top=0.3,n=2)
    # stage-5 fix: barred jail windows, clapboard courses, gable-sign field, side fenestration
    for t in (0.25,0.55,0.85):  # south (jail) wing barred windows
        u=(U1-8.5)+t*8.5
        for du in (-0.32,-0.11,0.11,0.32): s.box(u+du-0.035,u+du+0.035,V1-1.68,V1-1.42,1.0,2.6,mat="accent")
        s.box(u-0.58,u+0.58,V1-1.68,V1-1.42,1.72,1.84,mat="accent")
    for i in range(6): s.box(CU-6.05,CU+6.05,V1-1.14,V1-0.94,0.75+i*1.02,0.88+i*1.02,mat="trim")  # clapboard shadow courses
    s.box(CU-2.2,CU+2.2,V1-1.28,V1-0.98,7.05,7.95,mat="accent")  # sign lettering field in gable board
    for h0,h1 in ((1.0,2.7),(4.2,5.9)):
        for t in (0.3,0.7):
            s.win(((CU-6,V0+1),(CU-6,V1-1)),t,1.0,h0,h1); s.win(((CU+6,V1-1),(CU+6,V0+1)),t,1.0,h0,h1)
    for seg in (((U0,V0+1.5),(U0,V1-1.5)),((U1,V1-1.5),(U1,V0+1.5))):
        for t in (0.3,0.7): s.win(seg,t,0.95,1.0,2.6)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central eave 6.8m, gable total 9.0m; wings 3.6m eave.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
