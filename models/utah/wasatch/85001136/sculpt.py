#!/usr/bin/env python3
"""Stewart, Barnard J., Ranch House (Off UT 35, Woodland).
Evidence: 1911 Barnard J. Stewart Ranch House: 1.5-story log house, modified hip roof broken near top to gently sloping cap, stone foundation, verandah porch wrapping two sides (shed roof east, open south), shed-roof dormers centered on south and north slopes, flagpole on roof, cobblestone railing wall with concrete coping, tapered cobblestone porch columns, facade central doorway flanked by two large three-part windows with small square panes above, large cobblestone chimneys east and west. Photos p.1 viewed (south facade). Section 7 read.
MATCH: Nearest house-sized candidate eea30fd5 (115 m2, 13x13 m, 34.0 m, score 6.0); next is 27 m2 outbuilding. Size/form convergence for log house + wrap porch; identity held (distance >25 m, score below bar).
Frame u at -12 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001136"; NAME='Stewart, Barnard J., Ranch House'; GERS="eea30fd5-d096-4e50-9bb4-ef75bdbbb4dc"
ANG=-12; EAVE=4.8; TOTAL=7.8
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="clapboard"
ANCHOR=(-111.13348795, 40.566853125)
FOOTPRINTS=[
 {'gersId': 'eea30fd5-d096-4e50-9bb4-ef75bdbbb4dc', 'version': 2, 'outline': [[-111.1334136, 40.5668914], [-111.1335361, 40.5669108], [-111.1335623, 40.5668148], [-111.1334398, 40.5667955], [-111.1334136, 40.5668914]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dd3532d989c85bc01cb1bbe58f4844407795ffda8bc85bc0e6df788890484440a09ee3488cc85bc0c4712a638d484440073f16478ac85bc08e0244c18c484440dd3532d989c85bc01cb1bbe58f484440",-111.13348795,40.566853125)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(U0+1,U1-1,V0+1.6,V1,0.55,4.8)
    s.roof_hip(U0+1,U1-1,V0+1.6,V1,4.8,7.4,2.8,over=0.6)
    W((U0+1,V0+1.6),(U1-1,V0+1.6),[0.5],1.2,0.55,3.0,'door')
    W((U0+1,V0+1.6),(U1-1,V0+1.6),[0.1,0.2,0.3,0.7,0.8,0.9],0.62,1.0,3.2)
    W((U1-1,V0+1.6),(U1-1,V1),[0.35],1.05,0.55,2.9,'door'); W((U1-1,V0+1.6),(U1-1,V1),[0.7],1.0,1.05,2.95)
    W((U0+1,V1),(U1-1,V1),[0.25,0.55,0.85],1.0,1.05,2.95)
    W((U0+1,V0+1.6),(U0+1,V1),[0.4,0.75],1.0,1.05,2.95)
    s.dormer(CU,V0+3.2,'S',4.7,w=2.4,h=1.3,depth=1.7); s.dormer(CU,V1-1.6,'N',4.7,w=2.4,h=1.3,depth=1.7)
    s.roof_shed_v(U0,U1,V0,V0+1.7,3.15,3.6,over=0.2)
    s.roof_shed_u(U1-1.1,U1+0.7,V0+1.6,V1,3.6,3.15,over=0.2)
    for t in (0.08,0.3,0.5,0.7,0.92):
        s.box(U0+Wd*t-0.38,U0+Wd*t+0.38,V0-0.1,V0+0.65,0,3.2,mat='trim')
    s.box(U0,U1,V0-0.15,V0+0.25,0,1.0,mat='trim')
    s.chimney(U0+1.2,CV+1,4.6,8.2,1.05,mat='trim'); s.chimney(U1-1.2,CV+1,4.6,8.2,1.05,mat='trim')
    s.box(CU-0.05,CU+0.05,CV+0.95,CV+1.05,7.9,10.4,mat='accent')
    for i in range(6): s.band(U0+1,U1-1,V0+1.6,V1,0.85+i*0.62,0.97+i*0.62,mat='accent',off=0.025)

    # stage-5: cobblestone railing/coping, square-pane divisions, flagpole base
    s.box(U0,U1,V0-0.18,V0+0.28,0.95,1.18,mat='trim')
    for t in (0.08,0.3,0.5,0.7,0.92):
        s.box(U0+Wd*t-0.44,U0+Wd*t+0.44,V0-0.22,V0+0.32,1.18,1.34,mat='accent')
    for t in (0.15,0.5,0.85):
        s.box(U1-0.35,U1+0.4,V0+1.6+(Dp-1.6)*t-0.38,V0+1.6+(Dp-1.6)*t+0.38,0,3.2,mat='trim')
    s.box(U1-0.1,U1+0.35,V0+1.6,V1,0,0.95,mat='trim')
    for t in (0.1,0.2,0.3,0.7,0.8,0.9):
        u=U0+1+(Wd-2)*t
        for h in (1.55,2.1,2.65): s.box(u-0.34,u+0.34,V0+1.48,V0+1.62,h,h+0.07,mat='trim')
    s.cyl(CU,CV+1.0,0.32,7.35,7.95,mat='trim',seg=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8/cap 7.8 m 1.5-story modified hip; Overture height 5.85 m is roof mean.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
