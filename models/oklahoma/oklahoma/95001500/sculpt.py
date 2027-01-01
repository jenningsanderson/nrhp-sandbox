#!/usr/bin/env python3
"""Littlepage Building (95001500), 219 N. Central Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story dark-red brick Littlepage hotel/restaurant 1924 at Central/NE 2nd corner, ground restaurant/retail storefronts, second hotel windows, ceramic-tile parapet coping/chimney flues, rear two-story apartment connected by corridor (not main model), curved parapet/sign in photo.
MATCH: chosen GERS 2a3f755f-ce40-482b-98f0-e535ac3f55bf v4 score 90.0 dist 0.0 m area 491.1 m2 name='Stag Lounge'. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 18.3 x 29.0 m within footprint extents, centre offset (-1.7,-2.8) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001500"; NAME="Littlepage Building"; GERS="2a3f755f-ce40-482b-98f0-e535ac3f55bf"
ANG=-180; EAVE=8.5; TOTAL=9.4; W=18.27; D=29.03; UC=-1.72; VC=-2.77
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.38, 0.16, 0.13, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.50770180,35.46937164)
FOOTPRINTS=[
 {'gersId': '2a3f755f-ce40-482b-98f0-e535ac3f55bf', 'version': 4, 'outline': [[-97.5077836, 35.4692713], [-97.50759, 35.4692654], [-97.5075821, 35.4695222], [-97.5077697, 35.469528], [-97.5077836, 35.4692713]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007ddcc8867f6058c0c839fb1411bc4140b471c45a7c6058c07a127de310bc41403de2a1397c6058c07cdfae4d19bc414095d97b4c7f6058c03447567e19bc41407ddcc8867f6058c0c839fb1411bc4140",-97.50770180,35.46937164)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 18.3 x 29.0 m, eave 8.5 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(6):
        t=(i+0.5)/6
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.25+0.55,fl*4.25+3.80,'rect')
    for i in range(9):
        t=(i+0.5)/9
        for fl in range(2): s.win(Lf,t,1.20,fl*4.25+0.55,fl*4.25+3.80,'rect'); s.win(Rt,t,1.20,fl*4.25+0.55,fl*4.25+3.80,'rect')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,4.25+0.55,4.25+3.80,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,6.9,8.0,mat='accent')  # documented sign band, lettering not modelled
    for uu,vv in ((U0+W*0.14,V0+D*0.2),(U0+W*0.14,V1-D*0.2),(UC,VC),(U1-W*0.14,V0+D*0.2),(U1-W*0.14,V1-D*0.2)): s.chimney(uu,vv,EAVE-0.5,TOTAL+0.7,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 9.4 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
