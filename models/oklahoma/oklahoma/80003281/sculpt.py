#!/usr/bin/env python3
"""Braniff Building (80003281), 324 N. Robinson St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Ten-story buff-brick/limestone neoclassical, 150x87 ft; lower two floors limestone with engaged quasi-Corinthian columns, architrave/cornice/dentils; upper bays paired windows with limestone spandrels; top medallions and projecting cornice.
MATCH: chosen GERS ce46b4e5-a834-444a-b252-8d45308cd45d v2 score 58.1 dist 6.9 m area 804.6 m2 name='Braniff Building'. 
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 43.4 x 24.5 m within footprint extents, centre offset (4.4,-3.1) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003281"; NAME="Braniff Building"; GERS="ce46b4e5-a834-444a-b252-8d45308cd45d"
ANG=-90; EAVE=36; TOTAL=37; W=43.41; D=24.51; UC=4.45; VC=-3.06
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-97.51611436,35.47061490)
FOOTPRINTS=[
 {'gersId': 'ce46b4e5-a834-444a-b252-8d45308cd45d', 'version': 2, 'outline': [[-97.5160129, 35.4707649], [-97.5162693, 35.470771], [-97.5162833, 35.4703825], [-97.5161064, 35.4703783], [-97.5160976, 35.4706223], [-97.5160181, 35.4706204], [-97.5160129, 35.4707649]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001b74f85a066158c067cd340642bc414072db638e0a6158c0de73603942bc4140243e1cc90a6158c02c0e677e35bc4140675023e3076158c0c19f2b5b35bc4140d2623abe076158c058a2fd593dbc414038e9c770066158c04c6a0d4a3dbc41401b74f85a066158c067cd340642bc4140",-97.51611436,35.47061490)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 43.4 x 24.5 m, eave 36 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(9):
        t=(i+0.5)/9
        if abs(t-0.5)>0.01 or 10>2: s.win(F,t,1.5,0.35,3.25,'rect')
        for fl in range(1,10): s.win(F,t,1.23,fl*3.60+0.55,fl*3.60+3.15,'rect')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(10): s.win(Lf,t,1.20,fl*3.60+0.55,fl*3.60+3.15,'rect'); s.win(Rt,t,1.20,fl*3.60+0.55,fl*3.60+3.15,'rect')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,3.60+0.55,3.60+3.15,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,6.5-0.4,6.5,mat='trim',off=0.12)
    for i in range(8): s.column(U0+W*(i+0.5)/8,V1+0.55,0.4,13.0,0.34,mat='trim')
    s.box(U0,V1 and U1,V1,V1+0.95,13.0,13.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 36 m/total 37 m from 10 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
