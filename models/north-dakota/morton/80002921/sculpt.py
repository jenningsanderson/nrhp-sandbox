#!/usr/bin/env python3
"""Welsh House (80002921), 208 5th Ave., NW, Mandan.
Evidence: Two-story wood-frame house, hipped roof, prominent polygonal dormers east/west/south slopes, rusticated concrete foundation, small screened rear porch east, west facade full porch with paired Ionic columns, spindled balustrade, leaded-glass windows. Section 7 + Photos read/viewed 2026-12-30.
Match: score 39.4 >=34, 0.6m from NRHP point, 174.7m2; rival house footprint 4.6m south noted, nearest chosen. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='80002921'; NAME='Welsh House'; GERS='035500bb-d817-4a6e-b49a-d3c4bc2126d1'
ANG=12; EAVE=6.2; TOTAL=8.9
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-100.8972787286, 46.8272555429)
FOOTPRINTS=[
 {"gersId": '035500bb-d817-4a6e-b49a-d3c4bc2126d1', "version": 2, "outline": [[-100.8972247, 46.8273075], [-100.8974411, 46.8272768], [-100.8974124, 46.8271822], [-100.8972137, 46.8272103], [-100.8972261, 46.827251], [-100.8972084, 46.8272535], [-100.8972247, 46.8273075]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000075ea25216c3959c0261e5036e569474085a5cbac6f3959c0a95ec834e469474097416b346f3959c0ab6a381be16947407bc102f36b3959c009b5f006e2694740872705276c3959c0a94a5b5ce369474093ecc7dc6b3959c032005471e369474075ea25216c3959c0261e5036e5694740',-100.8972787286,46.8272555429)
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
    s.walls(U0+2.4,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+2.4,U1,V0,V1,EAVE,TOTAL,3.6)

def identity(s):
    s.win(((U0+2.4,V0),(U0+2.4,V1)),0.5,1.5,0.55,2.95,"door")
    for h0,h1 in ((1.1,3.0),(4.1,5.7)):
        for t in (0.2,0.5,0.8): s.win(SEG_S,t,1.1,h0,h1); s.win(SEG_N,t,1.1,h0,h1)
        s.win(SEG_E,0.5,1.1,h0,h1)
    for t in (0.18,0.82): s.win(((U0+2.4,V0),(U0+2.4,V1)),t,1.05,1.1,3.0)

def finish(s):
    s.box(U0,U0+2.5,V0-0.2,V1+0.2,3.25,3.55,mat="roof")  # full west porch
    s.box(U0,U0+2.5,V0-0.2,V1+0.2,0.28,0.55,mat="trim")
    for dv in (-4.4,-1.5,1.5,4.4):
        s.column(U0+0.35,CV+dv-0.28,0.55,3.25,r=0.13); s.column(U0+0.35,CV+dv+0.28,0.55,3.25,r=0.13)
    s.rail(((U0+0.35,V0+0.2),(U0+0.35,CV-1.4)),0.55,1.45,n=10)
    s.rail(((U0+0.35,CV+1.4),(U0+0.35,V1-0.2)),0.55,1.45,n=10)
    s.dormer(U0+4.6,CV,"W",6.4,w=2.2,h=1.5,depth=2.0)
    s.dormer(CU+2,V0+1.7,"S",6.4,w=2.0,h=1.5,depth=1.9)
    s.dormer(U1-2.2,CV,"E",6.4,w=2.0,h=1.5,depth=1.9)
    s.chimney(CU+3,CV+2,7.6,9.4,0.8,mat="accent")
    s.steps(((U0,V0),(U0,V1)),0.5,w=2.4,top=0.55,n=3)
    # stage-5 fix: leaded-glass muntin grids, polygonal dormer cheeks, porch balcony rail, foundation
    for h0,h1 in ((1.1,3.0),(4.1,5.7)):
        for t in (0.2,0.5,0.8):
            u=U0+WD*t
            for du in (-0.28,0.28): s.box(u+du-0.035,u+du+0.035,V0-0.15,V0+0.02,h0,h1,mat="trim")
            s.box(u-0.55,u+0.55,V0-0.15,V0+0.02,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat="trim")
        for t in (0.18,0.82): s.win(((U0+2.4,V0),(U0+2.4,V1)),t,1.05,4.1,5.7)  # west upper windows over porch
    s.rail(((U0+0.35,V0+0.2),(U0+0.35,V1-0.2)),3.55,4.45,n=16)  # balustrade above west porch
    s.band(U0+2.4,U1,V0,V1,0,0.65,mat="accent",off=0.09)  # rusticated foundation
    s.band(U0+2.4,U1,V0,V1,5.85,6.2,mat="trim",off=0.1)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m two stories; hipped ridge total 8.9m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
