#!/usr/bin/env python3
"""Coleman, George L., Sr., House (83002113), 1001 Rockdale St., Miami, Oklahoma.
Evidence: Section 7 + Photos 1-2 viewed: 2.5-story Georgian Revival red-brick mansion, steeply pitched gable roof main ridge N-S, intersecting gables with parapet walls N/S portions, facade 4x 6/6 windows first floor flanking entrance, second floor 4x 6/6 flanking French door to balconet over portico, intersecting wings 3 windows/floor, dormers, flat brick arches/keystones, three corbelled chimney stacks (2 interior, 1 north end wall), courtyard west side oriel/half-round windows.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 724.7m2, margin 90.0; footprint L-plan main block + west wing modelled as two blocks, flagged merged wings/courtyard. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -31.8deg, modelled rect u[-30.7,16.9] v[-13.4,9.8] (footprint u[-30.7,16.9] v[-13.4,9.8]), eave 7.4m total 11.2m.
Held: awaiting independent judge; L-plan approximated two blocks. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="83002113"; NAME='Coleman, George L., Sr., House'; GERS="af957a1b-4227-47db-b183-76af3ad091c1"
ANG=-31.8; EAVE=7.4; TOTAL=11.2
WALL=[0.5, 0.27, 0.21, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-94.861493,36.883511)
FOOTPRINTS=[{'gersId': 'af957a1b-4227-47db-b183-76af3ad091c1', 'version': 4, 'outline': [[-94.8615, 36.883459], [-94.861548, 36.883396], [-94.861412, 36.883328], [-94.861273, 36.883505], [-94.861406, 36.883572], [-94.861408, 36.88357], [-94.861728, 36.88373], [-94.861809, 36.883626], [-94.86151, 36.883477], [-94.861466, 36.883532], [-94.8614, 36.883499], [-94.861451, 36.883434], [-94.8615, 36.883459]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004260e5d022b757c0ae2d3c2f15714240cafb389a23b757c067b5c01e137142407218cc5f21b757c00fd253e41071424061fbc9181fb757c01e6d1cb11671424001a5a14621b757c0a6d425e318714240d120054f21b757c005dd5ed2187142400a83328d26b757c03e3f8c101e7142408099efe027b757c099f221a81a71424053cbd6fa22b757c054e23ac6157142406b274a4222b757c0187c9a93177142409031772d21b757c03c86c77e16714240d106600322b757c05516855d147142404260e5d022b757c0ae2d3c2f15714240",-94.861493,36.883511)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-30.7,16.9,-13.4,9.8
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(2.5,16.9,-13.4,9.8,0,EAVE); s.roof_gable(2.5,16.9,-13.4,9.8,EAVE,TOTAL,axis='v',over=0.45)  # main block
    s.walls(-30.7,2.9,-4.0,9.5,0,6.6); s.roof_gable(-30.7,2.9,-4.0,9.5,6.6,9.8,axis='u',over=0.45)  # west wing
    # Stage 2: openings/features
    for t in (0.14,0.32,0.68,0.86): s.win(((16.9,-13.4),(16.9,9.8)),t,1.05,1.0,3.2); s.win(((16.9,-13.4),(16.9,9.8)),t,1.05,4.3,6.6)
    s.win(((16.9,-13.4),(16.9,9.8)),0.5,1.6,0.25,3.3,'door'); s.win(((16.9,-13.4),(16.9,9.8)),0.5,1.3,4.1,6.6,'door')
    for t in (0.18,0.38,0.58,0.78,0.92): s.win(((2.5,9.8),(16.9,9.8)),t,1.0,1.0,3.2); s.win(((2.5,9.8),(16.9,9.8)),t,1.0,4.3,6.6); s.win(((16.9,-13.4),(2.5,-13.4)),t,1.0,1.0,3.2); s.win(((16.9,-13.4),(2.5,-13.4)),t,1.0,4.3,6.6)
    for t in (0.15,0.35,0.55,0.75,0.9): s.win(((-30.7,9.5),(2.9,9.5)),t,1.0,1.0,3.0); s.win(((-30.7,9.5),(2.9,9.5)),t,1.0,4.0,6.1)
    # Stage 3: materials/refinement
    s.box(16.9,19.0,-3.4,0.0,3.35,3.6,mat='trim')  # portico/balconet deck (front +u)
    for v in (-3.1,-0.3): s.column(18.6,v,0,3.4,0.16)
    s.rail(((18.85,-3.3),(18.85,-0.1)),3.6,4.45,n=7)
    for u in (6,10,14): s.dormer(u,7.6,'N',8.3,w=1.1,h=1.25,depth=1.5); s.dormer(u,-11.2,'S',8.3,w=1.1,h=1.25,depth=1.5)
    s.chimney(9.5,-6,9.2,12.0,0.9); s.chimney(9.5,4,9.2,12.0,0.9); s.chimney(-14,2.5,8.0,10.6,0.85)
    s.band(2.5,16.9,-13.4,9.8,7.05,7.4,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
