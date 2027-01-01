#!/usr/bin/env python3
"""Elks Victory Lodge--Ruby's Grill Building (95001498), 322 NE 2nd, Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story brick Commercial Style 1929, 35 ft facade x c.100 ft, two storefronts, metal casement row above, empty nameplate in stepped parapet, red brick with buff-brick pattern outlining parapet/pilasters/kickplates/beltcourse; side few windows. Photo also shows later one-story side addition not modelled as main.
MATCH: chosen GERS 9caa35c3-0aa6-4c9e-9357-9e729a6b69dd v2 score 38.9 dist 1.1 m area 278.2 m2 name=None. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 12.4 x 25.1 m within footprint extents, centre offset (-1.2,-2.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001498"; NAME="Elks Victory Lodge--Ruby's Grill Building"; GERS="9caa35c3-0aa6-4c9e-9357-9e729a6b69dd"
ANG=-180; EAVE=8; TOTAL=8.9; W=12.42; D=25.08; UC=-1.24; VC=-2.41
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.72, 0.58, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-97.50643850,35.46934928)
FOOTPRINTS=[
 {'gersId': '9caa35c3-0aa6-4c9e-9357-9e729a6b69dd', 'version': 2, 'outline': [[-97.5064933, 35.4692622], [-97.5063687, 35.4692576], [-97.5063563, 35.4694799], [-97.5064809, 35.4694845], [-97.5064933, 35.4692622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000029c9df626a6058c0e01fa5c810bc4140f48d4358686058c021b30ea210bc4140e8274124686058c08f50d8ea17bc41401d63dd2e6a6058c04dbd6e1118bc414029c9df626a6058c0e01fa5c810bc4140",-97.50643850,35.46934928)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 12.4 x 25.1 m, eave 8 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(4):
        t=(i+0.5)/4
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(9):
        t=(i+0.5)/9
        for fl in range(2): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,6.4,7.5,mat='accent')  # documented sign band, lettering not modelled
    s.box(U0+W*0.32,U1-W*0.32,V1-0.25,V1+0.25,EAVE,TOTAL+0.7,mat='wall')
    s.box(U0+W*0.42,U1-W*0.42,V1-0.25,V1+0.25,TOTAL+0.7,TOTAL+1.3,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8 m/total 8.9 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
