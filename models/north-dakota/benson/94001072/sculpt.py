#!/usr/bin/env python3
"""Grace Episcopal Church (94001072), 210 C Ave. S., Minnewaukan.
Evidence read/viewed 2026-12-30: c.1903-05 Late Gothic Revival dressed granite fieldstone, rectangular one-story, fieldstone foundation/full basement, steep wood-shingle gable roof E-W, paired lancet windows north/south nearly under eaves, west triple pointed-arch windows with elongated center, east round window, southern gable-roofed vestry, brick chimney at vestry ridge, crenelated SW belfry/tower with paired pointed openings on three sides, main wooden doors + pointed overlight, six buttresses north wall + one SE corner, decorative shingles/bargeboard gable ends. Section 7 + Photos read/viewed.
Match: certain: point-in-footprint, 180.6m2 rotated church rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='94001072'; NAME='Grace Episcopal Church'; GERS='516848af-65e8-46b4-97ad-a4b6fd785b89'
ANG=8; EAVE=3.9; TOTAL=11.4
WALL=[0.56, 0.53, 0.49, 1]; ROOF=[0.38, 0.32, 0.27, 1]; ACCENT=[0.24, 0.3, 0.42, 1]; TEXTURE='stone'
ANCHOR=(-99.24787205,48.0706029)
FOOTPRINTS=[
 {"gersId": '516848af-65e8-46b4-97ad-a4b6fd785b89', "version": 2, "outline": [[-99.247756, 48.0706579], [-99.248007, 48.0706329], [-99.2479881, 48.0705479], [-99.2477371, 48.0705729], [-99.247756, 48.0706579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d158fb3bdbcf58c01eda6c510b094840768bc058dfcf58c0c5c2b57f0a09484005d37a09dfcf58c097a6adb60709484060a0b5ecdacf58c0f0bd648808094840d158fb3bdbcf58c01eda6c510b094840',-99.24787205,48.0706029)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,7.8,axis="u",over=0.35)
    s.walls(U0,U0+3.1,V0,V0+3.1,0,10.3)  # crenelated SW belfry/tower
    s.box(U0-0.15,U0+3.25,V0-0.15,V0+3.25,10.3,10.75,mat="wall")
    s.walls(CU+1.2,CU+5.2,V0-0.15,V0+2.7,0,3.1)  # southern vestry
    s.roof_gable(CU+1.2,CU+5.2,V0-0.15,V0+2.7,3.1,4.7,axis="v",over=0.25)

def identity(s):
    for t in (0.24,0.42,0.6,0.78):
        s.win(SEG_N,t,0.62,1.15,3.55,"gothic")
        s.win(SEG_N,t+0.055,0.62,1.15,3.55,"gothic")  # paired lancets
    for t in (0.16,0.86):
        s.win(SEG_S,t,0.62,1.15,3.55,"gothic"); s.win(SEG_S,t+0.055,0.62,1.15,3.55,"gothic")
    s.win(SEG_W,0.5,0.95,1.0,4.5,"gothic")  # west triple, elongated center
    s.win(SEG_W,0.3,0.65,1.15,3.6,"gothic"); s.win(SEG_W,0.7,0.65,1.15,3.6,"gothic")
    s.win(SEG_E,0.5,1.5,3.4,5.0,"disc")  # east round window
    s.win(((U0,V0),(U0+3.1,V0)),0.5,1.6,0.15,2.9,"door")  # main doors in tower base
    for seg in (((U0,V0),(U0+3.1,V0)),((U0+3.1,V0),(U0+3.1,V0+3.1)),((U0,V0+3.1),(U0,V0))):
        s.win(seg,0.36,0.55,7.9,9.9,"gothic"); s.win(seg,0.64,0.55,7.9,9.9,"gothic")

def finish(s):
    for i in range(6):  # six north buttresses
        u=U0+WD*(0.14+0.14*i); s.box(u-0.32,u+0.32,V1-0.1,V1+0.55,0,2.9,mat="wall")
    s.box(U1-0.55,U1+0.1,V0-0.45,V0+0.2,0,2.9,mat="wall")  # SE corner buttress
    for i in range(4):  # crenellation
        u=U0+3.1*i/3; s.box(u-0.3,u+0.3,V0-0.28,V0+0.12,10.7,TOTAL,mat="wall")
        v=V0+3.1*i/3; s.box(U0-0.28,U0+0.12,v-0.3,v+0.3,10.7,TOTAL,mat="wall")
    s.band(U0,U1,V0,V1,0.0,0.65,mat="trim",off=0.06)
    s.chimney(CU+3.2,V0+1.3,4.35,5.7,0.7,mat="accent")  # vestry ridge chimney
    s.steps(SEG_S,0.085,w=2.2,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m, steep ridge c.7.8m, SW belfry total 11.4m from photos; Overture height 4.958m mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
