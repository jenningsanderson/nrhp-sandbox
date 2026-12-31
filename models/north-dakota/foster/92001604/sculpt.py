#!/usr/bin/env python3
"""Putnam, Thomas Nichols, House (92001604), 533 Main St., Carrington.
Evidence read/viewed 2026-12-30: 2.5-story American Foursquare / Neoclassical, faces south to Main, narrow wood clapboard painted light, asphalt shingle hip roof over wood shingles, wrap-around porch south + part east, portico across south porch and smaller east portico, Ionic porch columns, Doric corner pilasters, Palladian dormer windows each side, larger second-story Palladian east, red brick chimney NW corner, cast concrete block rock-face foundation/porch walls, bay windows east/west. Photos: front porch, hip roof, central front dormer, side dormers, chimney. Section 7 + Photos read/viewed.
Match: held assumptive nearest: 190.3m2 house footprint 8.8m from NRHP point, plan/facing converge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='92001604'; NAME='Putnam, Thomas Nichols, House'; GERS='51e21187-32f6-4a38-bb77-2f3e1e96262d'
ANG=0; EAVE=7.0; TOTAL=10.1
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE='clapboard'
ANCHOR=(-99.1193095,47.4498184)
FOOTPRINTS=[
 {"gersId": '51e21187-32f6-4a38-bb77-2f3e1e96262d', "version": 1, "outline": [[-99.1192241, 47.4498849], [-99.1193953, 47.4498846], [-99.1193949, 47.4497519], [-99.1192237, 47.4497522], [-99.1192241, 47.4498849]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000048991e5ea1c758c06c3b12d495b94740f3322f2ca4c758c0adfc8dd195b94740cab3812aa4c758c02de8627891b947401f1a715ca1c758c0eb26e77a91b9474048991e5ea1c758c06c3b12d495b94740',-99.1193095,47.4498184)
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
    s.walls(U0+0.6,U1-1.7,V0+2.3,V1,0,EAVE)  # main foursquare block, porch zone south/east
    s.roof_hip(U0+0.6,U1-1.7,V0+2.3,V1,EAVE,TOTAL,4.3)
    s.walls(U0,U1,V0,V0+2.3,0,0.75,mat="trim")  # south porch rock-face base
    s.walls(U1-1.7,U1,V0,V1-3.4,0,0.75,mat="trim")  # east porch base
    s.box(U0-0.15,U1+0.15,V0-0.15,V0+2.55,3.55,3.9,mat="roof")  # south porch/portico roof
    s.box(U1-1.95,U1+0.15,V0,V1-3.2,3.55,3.9,mat="roof")  # east porch roof

def identity(s):
    s.win(((U0+0.6,V0+2.3),(U1-1.7,V0+2.3)),0.5,1.25,0.8,3.25,"door")
    for t in (0.18,0.82):
        s.win(((U0+0.6,V0+2.3),(U1-1.7,V0+2.3)),t,1.05,1.25,3.15)
        s.win(((U0+0.6,V0+2.3),(U1-1.7,V0+2.3)),t,1.05,4.25,6.35)
    s.win(((U0+0.6,V0+2.3),(U1-1.7,V0+2.3)),0.5,1.35,4.25,6.5,"arch")  # Palladian approx
    for t in (0.3,0.65):
        s.win(SEG_N,t,1.05,1.25,3.15); s.win(SEG_N,t,1.05,4.25,6.35)
        s.win(((U1-1.7,V0+2.3),(U1-1.7,V1)),t,1.05,4.25,6.35)
        s.win(((U0+0.6,V1),(U0+0.6,V0+2.3)),t,1.05,1.25,3.15)
    s.win(((U1-1.7,V0+2.3),(U1-1.7,V1)),0.42,1.7,4.05,6.6,"arch")  # larger east Palladian
    for t in (0.32,0.68):
        s.win(((U0+0.6,V0+2.3),(U1-1.7,V0+2.3)),t,1.0,4.25,6.35)
    for t in (0.22,0.5,0.78):
        s.win(((U1-1.7,V0+2.3),(U1-1.7,V1)),t,1.0,1.25,3.15)
        s.win(((U0+0.6,V1),(U0+0.6,V0+2.3)),t,1.0,4.25,6.35)
    s.dormer(CU-0.55,V0+3.15,"S",6.9,w=2.05,h=1.9)
    s.dormer(U1-2.55,CV+0.8,"E",6.9,w=1.4,h=1.6)
    s.dormer(U0+1.45,CV+0.8,"W",6.9,w=1.7,h=1.75)
    s.dormer(CU-0.55,V1-0.85,"N",6.9,w=1.7,h=1.75)
    s.win(((CU-1.55,V0+3.12),(CU+0.45,V0+3.12)),0.5,0.72,7.05,8.65,"arch")  # Palladian dormer centre
    for du in (-0.72,0.72): s.win(((CU-1.55,V0+3.12),(CU+0.45,V0+3.12)),0.5+du/2.0,0.42,7.05,8.3)
    s.win(((U1-2.52,CV-0.05),(U1-2.52,CV+1.65)),0.5,0.65,7.05,8.5,"arch")
    s.win(((U0+1.48,CV+1.65),(U0+1.48,CV-0.05)),0.5,0.65,7.05,8.5,"arch")
    for du in (-0.78,0.78):
        s.win(((U1-1.7,V0+2.3),(U1-1.7,V1)),0.42+du/(V1-V0-2.3),0.5,4.05,6.25)  # east Palladian lights

def finish(s):
    for i in range(5):
        u=U0+0.45+(WD-0.9)*i/4; s.column(u,V0+0.35,0.75,3.55,r=0.19)  # Ionic columns
        s.box(u-0.3,u+0.3,V0+0.08,V0+0.62,3.28,3.58,mat="trim")  # Ionic capitals
    for v in (V0+2.8,V0+5.2,V0+7.6):
        s.column(U1-0.35,v,0.75,3.55,r=0.19)
        s.box(U1-0.62,U1-0.08,v-0.3,v+0.3,3.28,3.58,mat="trim")
    for u in (U0+0.75,U1-1.85):  # Doric corner pilasters
        s.box(u-0.27,u+0.27,V0+2.12,V0+2.52,0.75,6.9,mat="trim")
        s.box(u-0.36,u+0.36,V0+2.08,V0+2.56,6.55,6.92,mat="trim")
    s.band(U0+0.6,U1-1.7,V0+2.3,V1,0.0,0.75,mat="trim",off=0.06)
    s.chimney(U0+1.35,V1-0.85,7.6,10.65,0.8,mat="accent")  # NW red-brick chimney (accent approx)
    s.steps(SEG_S,0.5,w=2.4,top=0.75,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m (2.5 stories), hip ridge 10.1m from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
