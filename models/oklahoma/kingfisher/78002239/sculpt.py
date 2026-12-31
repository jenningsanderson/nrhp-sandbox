#!/usr/bin/env python3
"""Kingfisher Post Office (78002239), Main and Robberts Sts., Kingfisher.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1913 buff-stucco post office, fronting east on Main, 80x46ft in nomination, raised full basement, red-tile overhanging hipped roof on massive cornice brackets, broad projecting front sections, central classic entrance divided by four three-quarter pilasters with modified Ionic capitals, tall arched front windows, mezzanine small upper windows, simulated keystones, plain rear with box shelter over loading platform. Photos viewed: front/side snow view.
MATCH: score 33.4, dist 6.6m, area 462.3m2, margin 33.4 over next (318m away); below 34 so assumptive nearest<=25m, identity_held. Footprint 27.0m N-S x 17.1m E-W vs nomination 80x46ft (24.4x14.0m): larger, likely projecting sections/loading included; flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27.0m at 90deg, v depth 17.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002239"; NAME="Kingfisher Post Office"; GERS="1afd845f-8495-4c04-956d-7aaad1a4a61b"
ANG=90; EAVE=6.4; TOTAL=8.6; W=27.0; D=17.1
WALL=[0.82, 0.74, 0.58, 1]; ROOF=[0.52, 0.24, 0.17, 1]; ACCENT=[0.23, 0.2, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-97.93299400,35.86441100)
FOOTPRINTS=[
 {'gersId': '1afd845f-8495-4c04-956d-7aaad1a4a61b', 'version': 2, 'outline': [[-97.933089, 35.864533], [-97.933089, 35.864289], [-97.932899, 35.864289], [-97.932899, 35.864533], [-97.933089, 35.864533]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000078d0ecbab77b58c009a87004a9ee414078d0ecbab77b58c072a59e05a1ee414027de019eb47b58c072a59e05a1ee414027de019eb47b58c009a87004a9ee414078d0ecbab77b58c009a87004a9ee4140",-97.93299400,35.86441100)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=7.0,over=0.5)  # stage5: roof mass/overhang reduced
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,0,0.95,mat='trim')  # raised basement plinth
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); N=((W2,-D2),(W2,D2)); S=((-W2,D2),(-W2,-D2))
    # east front (Main St): central arched entry flanked by tall arched windows in projecting sections
    # stage5: flat-facade front openings removed; documented projecting sections below carry the arches
    for t in (0.13,0.38,0.62,0.87):  # stage5: regular tall lower + small upper side windows
        s.win(N,t,1.25,1.65,4.35); s.win(N,t,1.0,5.05,6.0); s.win(N,t,0.9,0.25,0.8)
        s.win(S,t,1.25,1.65,4.35); s.win(S,t,1.0,5.05,6.0); s.win(S,t,0.9,0.25,0.8)
    s.win(Bk,0.5,1.4,0.95,3.2,'door')
    for t in (0.22,0.78): s.win(Bk,t,1.2,1.9,4.3)
    for t in (0.18,0.5,0.82): s.win(F,t,0.9,0.25,0.8)  # basement windows
    F=((-W2,-D2),(W2,-D2))
    # four three-quarter pilasters dividing entrance into thirds + outer pilasters
    for cu in (-7.6,7.6):  # stage5: broad projecting front sections (documented), arches moved onto them
        s.box(cu-3.6,cu+3.6,-D2-0.95,-D2,0.95,5.95,mat='wall')
        s.win(((cu-3.6,-D2-0.95),(cu+3.6,-D2-0.95)),0.5,2.15,1.45,4.85,'arch')
        s.win(((cu-3.6,-D2-0.95),(cu+3.6,-D2-0.95)),0.5,1.05,5.05,5.85)
    s.box(-3.4,3.4,-D2-0.55,-D2,0.95,5.95,mat='wall')  # central entrance projection
    s.win(((-3.4,-D2-0.55),(3.4,-D2-0.55)),0.5,2.0,1.1,4.65,'arch')
    for u in (-11.0,-4.1,-1.15,1.15,4.1,11.0):  # massive pilasters
        s.box(u-0.5,u+0.5,-D2-1.02,-D2,0.95,5.5,mat='trim')
        s.box(u-0.68,u+0.68,-D2-1.1,-D2,5.5,5.98,mat='trim')  # Ionic capital block
    for i in range(11): s.box(-11.0+i*2.2-0.17,-11.0+i*2.2+0.17,-D2-0.55,-D2,5.55,6.42,mat='trim')  # cornice brackets, enlarged
    s.band(-W2,W2,-D2,D2,5.95,6.4,mat='trim',off=0.14)  # cornice
    s.brackets(F,6.05,n=13)
    s.brackets(((W2,-D2),(W2,D2)),6.05,n=8); s.brackets(((-W2,D2),(-W2,-D2)),6.05,n=8)
    s.band(-W2,W2,-D2,D2,0.95,1.18,mat='trim',off=0.08)  # water table
    s.box(-2.4,2.4,-D2-1.5,-D2,0.85,1.12,mat='trim')  # entrance landing
    s.steps(F,0.5,w=3.2,top=0.9,n=5)
    s.box(-2.2,2.2,D2,D2+1.6,0.7,3.35,mat='wall')  # rear loading shelter (plain box)
    s.box(-2.5,2.5,D2,D2+1.85,3.35,3.55,mat='roof')
    s.chimney(-6.0,3.5,7.3,9.0,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from photo proportion (raised basement+high main floor+mezzanine, hipped tile roof); Overture height 7.79m noted, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
