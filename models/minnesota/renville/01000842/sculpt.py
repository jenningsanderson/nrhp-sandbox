#!/usr/bin/env python3
"""Heins Block (01000842), 102-104 N. 9th St., Olivia.
Evidence: 1896 three-story pressed red brick, 82x55ft, flat roof, brick parapet, dentiled cornice, yellow limestone trim/sills, limestone foundation. East 9th St facade: formal bank entry south half (granite columns, 6 steps, arched, BANK lintel), hardware storefront north half, central stair door; upper floors 4 pairs double-hung, outer pairs arched (deeply arched 3rd). South Lincoln Ave facade >80ft, 4 pilasters, Peoples Bank stained-glass arched window at east end, paired end windows, 3-window middle sections. Photos: bank entry, south facade, Peoples Bank window viewed.
MATCH: score 90.0 point-in-footprint, margin 75.8 over next; BUT area 1127m2 vs documented ~419m2 - footprint merges Heins with adjacent commercial buildings west/north. Modelled SE sub-polygon 25.0x16.8m (=82x55ft) anchored on east+south footprint edges; identity_held, subdivision inferred.
Frame: u width 43.3m at 0.2deg, v depth 26.8m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000842"; NAME="Heins Block"; GERS="6016477c-e2e3-4f70-9299-a4c08f19a784"
ANG=0.2; EAVE=11.0; TOTAL=11.6; W=43.3; D=26.8
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.78, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-94.9900449, 44.77673837)
FOOTPRINTS=[
 {'gersId': '6016477c-e2e3-4f70-9299-a4c08f19a784', 'version': 2, 'outline': [[-94.9896908, 44.7766215], [-94.9896919, 44.7768639], [-94.9902052, 44.7768628], [-94.9902046, 44.7767309], [-94.9902387, 44.7767308], [-94.9902382, 44.7766203], [-94.9896908, 44.7766215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bcc9141857bf57c06bef5355686346406ee7b11c57bf57c0b5f8b946706346401195a1855fbf57c050bd7f3d7063464052561d835fbf57c075a50aeb6b634640f3ee231260bf57c0e1e533ea6b634640fe0f0b1060bf57c071f4424b68634640bcc9141857bf57c06bef535568634640",-94.9900449,44.77673837)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - SE sub-polygon of merged footprint (u 3..28, v -13..3.8)
    s.walls(3,28,-13,3.8,0,EAVE)
    s.box(3,28,-13,3.8,EAVE,TOTAL,mat='wall')  # parapet block, flat roof
    s.box(3.4,27.6,-12.6,3.4,TOTAL-0.05,TOTAL+0.02,mat='roof')
    E=((28,-13),(28,3.8)); S=((3,-13),(28,-13)); N=((28,3.8),(3,3.8)); Wf=((3,3.8),(3,-13))
    # Stage 2: openings - east front: bank south, stair centre, hardware north
    s.win(E,0.22,1.8,0.9,3.4,'arch'); s.win(E,0.08,1.6,0.8,3.2)
    s.win(E,0.5,1.1,0.2,2.9,'door'); s.win(E,0.72,2.6,0.5,3.2); s.win(E,0.92,2.2,0.5,3.2)
    for t in (0.12,0.34,0.66,0.88):
        s.win(E,t,1.5,4.6,7.0,'arch'); s.win(E,t,1.5,8.0,10.4,'arch')
    for t in (0.08,0.2,0.38,0.5,0.62,0.8,0.92):
        s.win(S,t,1.1,1.0,3.4); s.win(S,t,1.1,4.8,7.2)
    for t in (0.08,0.2,0.42,0.58,0.8,0.92): s.win(S,t,1.1,8.2,10.5,'arch')
    s.win(S,0.94,2.0,0.9,3.6,'arch')  # Peoples Bank stained glass
    for t in (0.25,0.5,0.75):
        s.win(N,t,1.0,4.8,7.0); s.win(Wf,t,1.0,4.8,7.0); s.win(Wf,t,1.0,8.2,10.4)
    # Stage 3: limestone trim, cornice, bank columns/steps, pilasters
    s.band(3,28,-13,3.8,10.55,10.95,mat='trim',off=0.09)
    s.band(3,28,-13,3.8,7.45,7.65,mat='wall',off=0.05)
    s.band(3,28,-13,3.8,0,0.7,mat='trim',off=0.06)
    for u in (6.2,12.5,18.8,25.0): s.box(u-0.35,u+0.35,-13.18,-12.95,0.7,10.5,mat='wall')
    s.column(28.55,-10.6,0.9,3.6,0.22,mat='trim'); s.column(28.55,-8.2,0.9,3.6,0.22,mat='trim')
    s.box(28,28.8,-11.2,-7.6,3.6,3.95,mat='trim')
    s.steps(E,0.22,w=2.6,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
