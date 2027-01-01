#!/usr/bin/env python3
"""Waynoka Sante Fe Depot and Harvey House (74001671), Sante Fe Tracks, Waynoka.
Evidence: Section 7 read; Photos PDF viewed (Harvey House from west, depot+Harvey from SW). 1910 substantial brick Santa Fe depot + Harvey House side by side east of tracks: Harvey House roughly H-shaped two-storey 95ft N-S x 100ft E-W, 15ft porch facing tracks full width with arched openings, shaped/Mission parapet gables, hipped tile roof, leaded transoms; depot long narrow one-storey 84x22ft parallel to tracks, bayed centre offices, waiting/freight north, equipment south. Both modelled: Harvey on chosen footprint, depot as secondary mass NE on its own footprint (listed in FOOTPRINTS), complex flagged.
MATCH: Harvey cand1 score 34.4 dist 5.6m area 745m2; depot cand0 score 34.8 dist 5.2m area 360m2 long narrow NE of Harvey; two-building complex, identity_held for depot offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 55deg, u -14.5..14.5m, v -13.0..13.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001671"; NAME='Waynoka Sante Fe Depot and Harvey House'; GERS="17f37dcc-8a27-49e9-a02c-20a539517bb1"
ANG=55; EAVE=7.0; TOTAL=10.0
U0=-14.5; U1=14.5; V0=-13.0; V1=13.0
WALL=[0.48, 0.27, 0.19, 1]; ROOF=[0.5, 0.27, 0.18, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.88331940,36.58313065)
FOOTPRINTS=[{'gersId': '17f37dcc-8a27-49e9-a02c-20a539517bb1', 'version': 2, 'outline': [[-98.8833292, 36.583109], [-98.8831804, 36.583051], [-98.883088, 36.583204], [-98.8833936, 36.583323], [-98.883541, 36.583079], [-98.8833842, 36.5830179], [-98.8833292, 36.583109]]}, {'gersId': '7e984910-4bd9-4842-b006-a1cc7d4111f3', 'version': 2, 'outline': [[-98.8830989, 36.583663], [-98.8831586, 36.5836871], [-98.8831968, 36.5836262], [-98.8832232, 36.5836368], [-98.8833117, 36.5834957], [-98.8832856, 36.5834851], [-98.8833758, 36.5833413], [-98.8833095, 36.5833145], [-98.8832198, 36.5834575], [-98.8831994, 36.5834493], [-98.8831115, 36.5835894], [-98.8831383, 36.5836002], [-98.8830989, 36.583663]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008566327788b858c06b80d250a34a4240f79d150786b858c03673486aa14a42405ddf878384b858c0bd72bd6da64a4240ba5f4f8589b858c09700fc53aa4a424035eb8cef8bb858c000fe2955a24a42406633e25d89b858c0c6bd9e54a04a42408566327788b858c06b80d250a34a4240",-98.88331940,36.58313065)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=10.0,over=0.4)
    s.walls(-14.5,14.5,13.0,17.6,0,3.6)  # Harvey trackside porch (arched, +v west)
    s.roof_hip(-14.7,14.7,12.8,17.9,3.6,5.2,inset=3.0,over=0.4)
    s.walls(18.0,43.6,2.0,8.7,0,3.8)  # depot 84x22ft NE along tracks (secondary)
    s.roof_hip(17.6,44.0,1.6,9.1,3.8,6.0,inset=4.0,over=0.7)
    s.box(28.0,33.6,8.7,10.6,0,3.8,mat='wall')  # depot bayed centre (track side)
    # Stage 2: openings/features
    # Stage 5 fix: Harvey upper/side windows + transoms, shaped parapets, depot openings
    for i in range(6):
        s.win(F,(i+0.5)/6,1.25,5.35,6.85)
        s.win(Bk,(i+0.5)/6,1.25,1.0,3.1); s.win(Bk,(i+0.5)/6,1.25,4.2,6.4)
        s.win((( -14.5,17.6),(14.5,17.6)),(i+0.5)/6,1.7,3.35,3.62,mat='trim')  # leaded transoms
    for seg in (Lf,Rt):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.25,1.0,3.1); s.win(seg,t,1.25,4.2,6.4)
    for u in (-10,0,10):
        s.box(u-1.9,u+1.9,V1-0.25,V1+0.3,8.55,8.95,mat='trim')  # shaped Mission parapet caps
        s.box(u-0.9,u+0.9,V1-0.25,V1+0.3,8.95,9.55,mat='wall')
    for t in (0.1,0.3,0.7,0.9): s.win(((43.6,2.0),(18.0,2.0)),t,1.4,1.1,3.1)  # depot rear
    s.win(((43.6,2.0),(18.0,2.0)),0.5,2.6,0.15,3.3,'door')  # freight door
    s.win(((43.6,2.0),(43.6,8.7)),0.5,1.3,0.15,3.1,'door'); s.win(((18.0,8.7),(18.0,2.0)),0.5,1.3,0.15,3.1,'door')
    for u in range(-13,14,4): s.column(u,17.45,0,3.6,0.2)  # porch arcade columns
    # Stage 3: materials/refinement
    for t in (0.08,0.24,0.40,0.60,0.76,0.92): s.win((( -14.5,17.6),(14.5,17.6)),t,2.2,0.3,3.3,'arch')  # porch arches
    for u in (-10,0,10): s.box(u-1.6,u+1.6,V1-0.2,V1+0.25,7.0,8.6,mat='wall')  # shaped parapet gables
    for t in (0.15,0.35,0.65,0.85): s.win(((18.0,8.7),(43.6,8.7)),t,1.4,1.1,3.1)  # depot track windows
    s.win(((18.0,8.7),(43.6,8.7)),0.5,1.3,0.2,3.1,'door')
    s.chimney(-8,0,8.5,11.0,0.9); s.chimney(9,-4,8.5,11.0,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
