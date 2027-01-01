#!/usr/bin/env python3
"""Mideke Supply Building (83002103), 100 E. Main St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Five-story red-brick Mideke Supply, among largest in district; ground loading dock/entry/windows, upper casements aligned vertically/horizontally, limestone torches between floors 3-4, ornate north doorway limestone border/pediment, MIDEKE vertical sign and awnings in photo.
MATCH: chosen GERS 63fd865e-05f5-49ca-a2ca-fd4f6329c6ea v2 score 90.0 dist 0.0 m area 1896.2 m2 name=None. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 46.3 x 43.0 m within footprint extents, centre offset (4.2,-2.8) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002103"; NAME="Mideke Supply Building"; GERS="63fd865e-05f5-49ca-a2ca-fd4f6329c6ea"
ANG=-180; EAVE=20; TOTAL=21; W=46.29; D=43.03; UC=4.17; VC=-2.85
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51015391,35.46720569)
FOOTPRINTS=[
 {'gersId': '63fd865e-05f5-49ca-a2ca-fd4f6329c6ea', 'version': 2, 'outline': [[-97.5099446, 35.4674174], [-97.5104451, 35.4674261], [-97.5104552, 35.4670418], [-97.510167, 35.4670368], [-97.5101666, 35.467052], [-97.5099543, 35.4670483], [-97.5099446, 35.4674174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000065f1aceea26058c06a4a5755d4bb4140d2b9ec21ab6058c0fe65529ed4bb4140ae84494cab6058c0b76e9406c8bb4140e61f7d93a66058c0a603a3dcc7bb4140bda0cf91a66058c005c4245cc8bb4140183d5c17a36058c082131b3dc8bb414065f1aceea26058c06a4a5755d4bb4140",-97.51015391,35.46720569)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 46.3 x 43.0 m, eave 20 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(9):
        t=(i+0.5)/9
        if abs(t-0.5)>0.01 or 5>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,5): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(5): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,20.2,21.3,mat='accent')  # documented sign band, lettering not modelled
    for i in range(9): s.box(U0+W*i/9+0.3,U0+W*(i+1)/9-0.3,V1,V1+1.0,3.1,3.32,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 20 m/total 21 m from 5 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
