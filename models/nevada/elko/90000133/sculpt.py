#!/usr/bin/env python3
"""US Post Office--Elko Main, 275 Third St, Elko.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Two-story buff brick
on raised basement, five-bay central section flanked by slightly projecting
single-bay end wings (seven-bay front facing Third St), first-story central
bays semi-circular arches, second-story paired flat-arch bays, end wings
flat-arched, projecting cornice on molded brackets, hipped red Mission tile
roof, terra-cotta quoins/bay framing/belt course/brackets/cornice, granite
basement + entry steps, terra-cotta water table, centered entry flanked by
two window bays each side; rear chimney tower + fire escape in Photo 3.
Match: 7f8c9d32 ML 551.0 m2, 31.6x17.4 m, 1.3 m, score 38.7.
Frame u=NE along front, v=NW; front -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000133"; NAME="US Post Office--Elko Main"; GERS="7f8c9d32-fbeb-433d-a25b-188ce2997e8e"
ANG=52; EAVE=8.4; TOTAL=10.3
WALL=[0.78, 0.64, 0.46, 1]; ROOF=[0.58, 0.26, 0.18, 1]; ACCENT=[0.35, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-115.763668, 40.8298455)
FOOTPRINTS=[
 {'gersId': '7f8c9d32-fbeb-433d-a25b-188ce2997e8e', 'version': 4, 'outline': [[-115.763471, 40.82991], [-115.763634, 40.830006], [-115.763865, 40.829781], [-115.763702, 40.829685], [-115.763471, 40.82991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000711c78b5dcf05cc0ca4faa7d3a6a444046072461dff05cc0ecbdf8a23d6a4440c763062ae3f05cc0cceb8843366a4440f2785a7ee0f05cc0aa7d3a1e336a4440711c78b5dcf05cc0ca4faa7d3a6a4440",-115.763668,40.8298455)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-16,16,-8.9,8.9,0,1.25,mat='accent')  # granite raised basement
    s.walls(-15.8,15.8,-8.3,8.7,1.25,8.4)  # centre recessed (stage 5)
    s.walls(-15.8,-11.5,-8.75,-8.3,1.25,8.4,sides='SWE'); s.walls(11.5,15.8,-8.75,-8.3,1.25,8.4,sides='SWE')  # end wings project 0.45 m, within footprint edge
    s.roof_hip(-15.8,15.8,-8.7,8.7,8.4,10.3,6.5,over=0.5)  # hipped Mission tile
    W((-11.5,-8.3),(11.5,-8.3),[0.5],2.0,1.35,4.9,'arch')  # centre entry arch
    W((-11.5,-8.3),(11.5,-8.3),[0.1,0.3,0.7,0.9],1.9,1.5,4.9,'arch')  # central arched windows
    W((-15.8,-8.75),(-11.5,-8.75),[0.5],1.5,1.6,4.7); W((11.5,-8.75),(15.8,-8.75),[0.5],1.5,1.6,4.7)  # end-wing flat-arch bays, ground
    W((-15.8,-8.75),(-11.5,-8.75),[0.5],1.5,5.7,7.7); W((11.5,-8.75),(15.8,-8.75),[0.5],1.5,5.7,7.7)  # end-wing bays, upper (were missing/weak)
    # Stage 5: truly paired second-story sash in each of five central bays,
    # terra-cotta pilaster mullion between each pair (Section 7).
    for cu in (-9.2,-4.6,0,4.6,9.2):
        W((-11.5,-8.3),(11.5,-8.3),[(cu-0.55+11.5)/23,(cu+0.55+11.5)/23],0.85,5.7,7.7)
        s.box(cu-0.14,cu+0.14,-8.44,-8.3,5.55,7.85,mat='trim')
    for cu in (-6.9,-2.3,2.3,6.9):  # terra-cotta medallions between arches (Photo 2)
        s.win(((-11.5,-8.3),(11.5,-8.3)),(cu+11.5)/23,0.55,5.05,5.6,'disc')
    for cu in (-11.5,-6.9,-2.3,2.3,6.9,11.5):  # bay framing pilasters
        s.box(cu-0.2,cu+0.2,-8.46,-8.3,1.25,8.0,mat='trim')
    W((15.8,-8.7),(15.8,8.7),[0.3,0.7],1.4,1.7,4.7); W((15.8,-8.7),(15.8,8.7),[0.3,0.7],1.4,5.7,7.7)
    W((-15.8,8.7),(-15.8,-8.7),[0.3,0.7],1.4,1.7,4.7); W((-15.8,8.7),(-15.8,-8.7),[0.3,0.7],1.4,5.7,7.7)
    W((15.8,8.7),(-15.8,8.7),[0.18,0.38,0.62,0.82],1.5,1.7,4.7); W((15.8,8.7),(-15.8,8.7),[0.18,0.38,0.62,0.82],1.5,5.7,7.7)  # rear
    s.band(-15.8,15.8,-8.7,8.7,1.25,1.55,mat='trim',off=0.08)  # water table
    s.band(-15.8,15.8,-8.7,8.7,5.25,5.55,mat='trim',off=0.08)  # belt course at 2nd sill
    s.band(-15.8,15.8,-8.7,8.7,8.0,8.4,mat='trim',off=0.2)  # entablature/cornice
    s.brackets(((-15.8,-8.95),(15.8,-8.95)),8.0,n=24); s.brackets(((15.8,-8.7),(15.8,8.7)),8.0,n=12); s.brackets(((-15.8,8.7),(-15.8,-8.7)),8.0,n=12)  # molded brackets, front+sides
    for u,v in ((-15.8,-8.55),(15.8,-8.55),(-15.8,8.7),(15.8,8.7)):
        for i in range(6): s.box(u-0.28,u+0.28,v-0.28,v+0.28,1.4+i*1.18,2.3+i*1.18,mat='trim')  # alternating terra-cotta quoins
    s.box(-15.8,-14.0,6.6,8.7,8.4,10.6,mat='wall'); s.pyramid(-14.9,7.65,1.0,1.15,10.6,11.15,mat='roof')  # rear chimney tower toned to Photo 3 (stage 5)
    W((-15.8,8.7),(-14.0,8.7),[0.5],0.55,9.6,10.3); W((-15.8,6.6),(-15.8,8.7),[0.5],0.55,9.6,10.3)  # tower vents
    s.steps(((-11.5,-8.7),(11.5,-8.7)),0.5,w=2.6,top=1.25,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4/hip ridge 10.3 m two-story + raised basement from Photos 1-3; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
