#!/usr/bin/env python3
"""Cain's Coffee Building (82004854), 1 12th St., NW, Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Five-story brick/tile coffee building 120x150 ft plus 1940s lean-to, south front; white glazed tile with diamond blue tiles, seven south sections divided by pilasters rising above roof, end sections layered/setback with grouped windows, middle large 6x12 ft windows. Photo: long industrial sash bands, stepped pilasters.
MATCH: chosen GERS 340ac4ab-6e22-49ec-9138-d5ed988f1bf5 v2 score 90.0 dist 0.0 m area 1137.5 m2 name=None. Footprint depth less than 150 ft; flagged partial.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 35.5 x 33.1 m within footprint extents, centre offset (-6.2,3.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82004854"; NAME="Cain's Coffee Building"; GERS="340ac4ab-6e22-49ec-9138-d5ed988f1bf5"
ANG=-180; EAVE=19; TOTAL=20; W=35.50; D=33.06; UC=-6.17; VC=3.41
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.2, 0.3, 0.6, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51245606,35.48157049)
FOOTPRINTS=[
 {'gersId': '340ac4ab-6e22-49ec-9138-d5ed988f1bf5', 'version': 2, 'outline': [[-97.5125466, 35.4816116], [-97.5125838, 35.4816115], [-97.5125828, 35.4813901], [-97.5121922, 35.4813913], [-97.5121935, 35.4816892], [-97.5125469, 35.4816881], [-97.5125466, 35.4816116]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000432b4190cd6058c0e7afeb72a5bd4140675d482cce6058c052f01472a5bd41407f9f1628ce6058c0200fd8309ebd41400b11cbc1c76058c01a0ae93a9ebd414052ee3ec7c76058c00f6be0fda7bd4140a34a8391cd6058c0aa2fa6f4a7bd4140432b4190cd6058c0e7afeb72a5bd4140",-97.51245606,35.48157049)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 35.5 x 33.1 m, eave 19 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(7):
        t=(i+0.5)/7
        if abs(t-0.5)>0.01 or 5>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,5): s.win(F,t,1.23,fl*3.80+0.55,fl*3.80+3.35,'rect')
    for i in range(6):
        t=(i+0.5)/6
        for fl in range(5): s.win(Lf,t,1.20,fl*3.80+0.55,fl*3.80+3.35,'rect'); s.win(Rt,t,1.20,fl*3.80+0.55,fl*3.80+3.35,'rect')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,3.80+0.55,3.80+3.35,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,19.2,20.3,mat='accent')  # documented sign band, lettering not modelled
    for i in range(8): s.box(U0+W*i/7-0.28,U0+W*i/7+0.28,V1,V1+0.35,0,EAVE+0.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19 m/total 20 m from 5 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
