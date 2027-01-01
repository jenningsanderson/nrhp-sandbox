#!/usr/bin/env python3
"""Brittain--Garvin House (00001039), 411 North 9th St., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). c.1916 two-story Prairie School, L plan base to street, brick foundation, full-width east front porch elevated 4 ft on brick with four large battered piers + hipped porch roof, porte-cochere south on battered piers, offset south entry oversize door with beveled sidelights, tripartite windows, 7 second-floor 9/1 windows front, striped wooden awnings c.1937, wide eaves brackets, north shouldered exterior brick chimney, hipped main roof. Photo viewed: awnings, porch piers, porte-cochere.
MATCH: Score 37.3 dist 2.7 m area 238 m2, margin 23.8; identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -3.1deg, u -7.8..11.3 m, v -7.5..7.3 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001039"; NAME="Brittain--Garvin House"; GERS="2ac03aeb-1267-426e-823c-5a7aeedfe1c9"
ANG=-3.10; EAVE=6.4; TOTAL=8.6; W=19.2; D=14.8
U0=-7.85; U1=11.32; V0=-7.50; V1=7.25
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="weatherboard"
ANCHOR=(-97.95793401,34.50717011)
FOOTPRINTS=[
 {'gersId': '2ac03aeb-1267-426e-823c-5a7aeedfe1c9', 'version': 4, 'outline': [[-97.9579866, 34.5072084], [-97.9580171, 34.5072098], [-97.9580216, 34.5071403], [-97.957919, 34.5071357], [-97.9579213, 34.5071016], [-97.9578153, 34.5070969], [-97.9578065, 34.5072301], [-97.9579847, 34.5072381], [-97.9579866, 34.5072084]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000664007a74f7d58c0d5207134ec4041409060f426507d58c0f89a2f40ec4041402437d439507d58c0e87d2df9e9404140e44d7e8b4e7d58c0291197d2e940414013e923954e7d58c0e8df89b4e8404140f0468bd84c7d58c095b31c8de84041405c59a2b34c7d58c0fe8579eaec40414060240f9f4f7d58c08164952ded404140664007a74f7d58c0d5207134ec404140",-97.95793401,34.50717011)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: front openings on the main east wall behind the porch (was
    # on the porch front), 7 second-floor front windows + tripartite groups,
    # battered porch/porte-cochere piers (porte-cochere opened up), sloped
    # striped awnings, eave brackets.
    s=UVSculptor(PTS,T,_th)
    A,B=U0+2.6,U1-2.2
    E=((B,V0),(B,V1)); F1=((A,V1),(B,V1)); B1=((B,V0),(A,V0)); Lf1=((A,V1),(A,V0))
    s.walls(A,B,V0,V1,0,6.4)
    s.roof_hip(A,B,V0,V1,6.4,8.6,3.6,over=0.75)
    for i in range(7):                                        # 7 front 9/1 windows
        s.win(E,(i+0.5)/7,1.0,3.9,6.0)
    for c in (0.22,0.5,0.78):                                # tripartite ground groups
        for d in (-0.055,0,0.055): s.win(E,c+d,0.72,1.35,3.35)
    s.win(E,0.9,1.25,0.9,3.1,'door')                         # offset entry + sidelights
    s.win(E,0.845,0.4,1.1,3.1); s.win(E,0.955,0.4,1.1,3.1)
    for t in (0.18,0.42,0.66,0.88):
        s.win(F1,t,1.05,1.3,3.3); s.win(F1,t,1.05,3.9,6.0)
        s.win(B1,t,1.05,1.3,3.3); s.win(B1,t,1.05,3.9,6.0)
    for t in (0.25,0.55,0.82): s.win(Lf1,t,1.05,1.3,3.3); s.win(Lf1,t,1.05,3.9,6.0)
    # full-width east porch: brick deck, four battered piers, hipped roof
    s.box(B,U1,V0+0.4,V1-0.4,0,1.15,mat='wall')
    s.roof_hip(B-0.3,U1+0.25,V0+0.15,V1-0.15,3.55,4.35,1.1,over=0.15)
    for v in (V0+1.2,V0+4.6,V1-4.6,V1-1.2):
        s.box(U1-0.95,U1+0.05,v-0.55,v+0.55,1.15,2.35,mat='wall')   # battered base
        s.box(U1-0.8,U1-0.1,v-0.42,v+0.42,2.35,3.55,mat='wall')     # tapered top
    # porte-cochere: open, battered piers only (was a solid block)
    s.box(U0,U0+2.6,V0,V0+6.5,0,0.35,mat='trim')
    s.roof_hip(U0-0.2,U0+2.9,V0-0.3,V0+6.8,3.4,4.15,1.3,over=0.12)
    for u,v in [(U0+0.5,V0+0.7),(U0+0.5,V0+5.8),(U0+2.2,V0+0.7)]:
        s.box(u-0.5,u+0.5,v-0.5,v+0.5,0.35,1.9,mat='wall')
        s.box(u-0.38,u+0.38,v-0.38,v+0.38,1.9,3.4,mat='wall')
    s.chimney(U0+5.2,V1-0.25,4.8,8.9,1.0,mat='wall')         # N shouldered chimney
    s.box(U0+4.55,U0+5.85,V1-0.55,V1+0.05,4.8,5.6,mat='wall')
    for i in range(7):                                        # striped awnings, sloped
        v=V0+(V1-V0)*(i+0.5)/7
        s.roof_shed_u(B,B+0.95,v-0.68,v+0.68,6.12,5.62,over=0.02,mat='accent')
        s.box(B+0.3,B+0.42,v-0.68,v+0.68,5.82,5.94,mat='trim')
        s.box(B+0.62,B+0.74,v-0.68,v+0.68,5.66,5.78,mat='trim')
    s.band(A,B,V0,V1,6.05,6.4,mat='trim',off=0.09)
    s.brackets(E,6.05,n=9); s.brackets(F1,6.05,n=7); s.brackets(B1,6.05,n=7)
    s.steps(E,0.9,w=2.4,top=1.15,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
