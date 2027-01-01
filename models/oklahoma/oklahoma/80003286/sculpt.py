#!/usr/bin/env python3
"""India Temple Shrine Building (80003286), 621 N. Robinson Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Six-story neoclassical, 260x140 ft, limestone north/east, red brick south/west, flat roof; east first three levels rectangular windows and projecting 1947 entry, top three recessed windows with Ionic engaged columns and projecting cornice; north auditorium section five stories with sparse windows; plain south/west.
MATCH: chosen GERS 645cbe27-2dd8-42b7-8ffd-987b1830581f v2 score 37.0 dist 3.0 m area 2953.6 m2 name='Journal Record Building'. 
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 42.1 x 75.5 m within footprint extents, centre offset (0.4,12.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003286"; NAME="India Temple Shrine Building"; GERS="645cbe27-2dd8-42b7-8ffd-987b1830581f"
ANG=-90; EAVE=24; TOTAL=25; W=42.08; D=75.54; UC=0.43; VC=12.37
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51701545,35.47371207)
FOOTPRINTS=[
 {'gersId': '645cbe27-2dd8-42b7-8ffd-987b1830581f', 'version': 2, 'outline': [[-97.5172885, 35.4737199], [-97.5172956, 35.4735391], [-97.5164763, 35.4735178], [-97.5164623, 35.4738772], [-97.5172815, 35.4738985], [-97.5172885, 35.4737199]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000348639411b6158c071fb8adaa2bc41405717015f1b6158c04bf0e1ed9cbc41402e6a9cf20d6158c07589343b9cbc41407c07e4b70d6158c0f7281202a8bc4140da54dd231b6158c0cd8fbfb4a8bc4140348639411b6158c071fb8adaa2bc4140",-97.51701545,35.47371207)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 42.1 x 75.5 m, eave 24 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(9):
        t=(i+0.5)/9
        if abs(t-0.5)>0.01 or 6>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,6): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(12):
        t=(i+0.5)/12
        for fl in range(6): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,4.3-0.4,4.3,mat='trim',off=0.12)
    for i in range(8): s.column(U0+W*(i+0.5)/8,V1+0.55,0.4,13.0,0.34,mat='trim')
    s.box(U0,V1 and U1,V1,V1+0.95,13.0,13.8,mat='trim')
    s.box(U0+W*0.36,U1-W*0.36,V1,V1+2.0,2.9,3.25,mat='roof')
    for uu in (U0+W*0.38,U0+W*0.5,U1-W*0.38): s.column(uu,V1+1.75,0,2.9,0.16,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 24 m/total 25 m from 6 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
