#!/usr/bin/env python3
"""Citizens' Hall (99001482), 13-12 Citizens' Hall Rd., Lyndeborough.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (Photo 1, NE view).
1888-89 Stick-style, two-and-a-half story 67x40 ft post-and-beam hall
perpendicular to road, granite-block foundation, white clapboard, asphalt roof.
Main block 60x40 ft; two-story front (north) projection 7x38 ft with entrance
and stairs, centered double door raised on wooden stairs under peaked porch
roof with ornamental stick truss and star-decorated curved braces, 6/6 sash
above/beside door, larger 6/6 window above porch roof, hipped roof on
projection with low cross-gable above central second-story window, two attic
6/6 windows in main gable above hip. East/west 6/6 sash four-over-four at
regular intervals; east door between 2nd/3rd windows under similar small roof,
west 1953 door between 2nd/3rd windows with wooden ramp. Rear single
off-centred door and single attic gable window. Two brick chimneys on east
roof slope (north one by projection wall 10 ft from east wall; south one
11 ft from south wall, 8 ft from east wall).
MATCH confident: top candidate 10e7fc9b score 90.0, point-in-footprint,
dist 0.0 m, area 258.9 m2, Overture name 'Lyndeborough Town Offices';
footprint 12.7x20.7 m = 41.6x67.9 ft vs nomination 40x67 ft. North v=+10.34
is front per Section 7; front 2.1 m strip is the 7 ft projection.
Anchor = footprint ring vertex-mean, never NRHP point. No generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001482"; NAME="Citizens' Hall"; GERS="10e7fc9b-f069-496d-8589-1b9a57c07a1b"
ANG=-4.6; EAVE=8.6; TOTAL=13.5
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.15, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-71.784151025, 42.879116475000004)
FOOTPRINTS=[
 {'gersId': '10e7fc9b-f069-496d-8589-1b9a57c07a1b', 'version': 3, 'outline': [[-71.7840631, 42.879205], [-71.7842181, 42.8792144], [-71.784239, 42.8790279], [-71.7840839, 42.8790186], [-71.7840631, 42.879205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000620ff162ef251c066bd18ca897045409a1b1da130f251c00d16f3188a704540db4fc6f830f251c0c26279fc837045407df43c6e2ef251c0b1c975ae837045400620ff162ef251c066bd18ca89704540",-71.784151025,42.879116475000004)
T,_th=uv_transform(ANG)

# Footprint u -6.35..6.35, v -10.34..10.34; front (north) v=10.34.
# Main block v -10.34..8.24; front projection u -5.8..5.8, v 8.24..10.34.
F=((-5.8,10.34),(5.8,10.34)); Bk=((6.35,-10.34),(-6.35,-10.34))
Lf=((-6.35,-10.34),(-6.35,8.24)); Rt=((6.35,8.24),(6.35,-10.34))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing: main hall block + front-gable roof; projection + hip + cross-gable
    for a,b in ((-6.35,-3.18),(-3.18,0.0),(0.0,3.18),(3.18,6.35)):  # panelled gable-end walls
        s.seg((a,8.24),(b,8.24),0,8.6); s.seg((b,-10.34),(a,-10.34),0,8.6)
    for a,b in ((-10.34,-7.7),(-7.7,-5.05),(-5.05,-2.4),(-2.4,0.25),(0.25,2.9),(2.9,5.55),(5.55,8.24)):  # side panels
        s.seg((6.35,b),(6.35,a),0,8.6); s.seg((-6.35,a),(-6.35,b),0,8.6)
    s.roof_gable(-6.35,6.35,-10.34,8.24,8.6,13.0,axis="v",over=0.35)
    for a,b in ((-5.8,-2.9),(-2.9,0.0),(0.0,2.9),(2.9,5.8)):  # projection front panels
        s.seg((a,10.34),(b,10.34),0,6.8)
    s.seg((5.8,10.34),(5.8,8.24),0,6.8); s.seg((-5.8,8.24),(-5.8,10.34),0,6.8)
    s.roof_hip(-5.8,5.8,8.24,10.34,6.8,8.05,1.0,over=0.3)
    s.roof_gable(-1.35,1.35,8.0,10.45,7.55,8.85,axis="v",over=0.15)
    # Front: centred double door, stair windows beside/above, large hall window
    s.win(F,0.5,1.7,1.0,3.45,'door')
    s.win(F,( -3.3+5.8)/11.6,0.95,2.1,4.1)
    s.win(F,(3.3+5.8)/11.6,0.95,2.1,4.1)
    s.win(F,0.5,1.25,4.9,6.7)
    s.win(((5.8,10.34),(5.8,8.24)),0.5,0.9,2.4,4.2)    # projection east window
    s.win(((-5.8,8.24),(-5.8,10.34)),0.5,0.9,2.4,4.2)  # projection west window
    # Attic pair in north gable above hip; rear attic window + off-centre door
    s.win(((-6.35,8.24),(6.35,8.24)),0.33,0.9,9.5,11.1)
    s.win(((-6.35,8.24),(6.35,8.24)),0.67,0.9,9.5,11.1)
    s.win(Bk,0.5,0.9,9.5,11.1)
    s.win(Bk,(2.5+6.35)/12.7,1.05,0.4,2.7,'door')
    # East/west four-over-four sash; side doors between 2nd and 3rd windows
    for v in (5.0,0.5,-4.0,-8.5):
        s.win(Rt,(8.24-v)/18.58,1.0,5.0,7.45)
        s.win(Lf,(v+10.34)/18.58,1.0,5.0,7.45)
        if v!=-4.0:
            s.win(Rt,(8.24-v)/18.58,1.0,1.8,3.85)
            s.win(Lf,(v+10.34)/18.58,1.0,1.8,3.85)
    s.win(Rt,(8.24+1.75)/18.58,1.05,0.55,2.95,'door')  # east door
    s.win(Lf,(-1.75+10.34)/18.58,1.05,0.55,2.95,'door')    # west (1953) door
    # Refinement: granite foundation, stick trim bands/cornerboards, porches
    s.band(-6.35,6.35,-10.34,8.24,0,0.9,mat='accent',off=0.07)
    s.band(-5.8,5.8,8.24,10.34,0,0.9,mat='accent',off=0.07)
    s.band(-6.35,6.35,-10.34,8.24,4.35,4.6,mat='trim',off=0.06)
    s.band(-6.35,6.35,-10.34,8.24,8.25,8.6,mat='trim',off=0.08)
    s.band(-5.8,5.8,8.24,10.34,6.5,6.8,mat='trim',off=0.08)
    for u,v in ((-6.35,-10.34),(6.35,-10.34),(-6.35,8.24),(6.35,8.24),(-5.8,10.34),(5.8,10.34)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.9,6.8 if v>9 else 8.6,mat='trim')
    # Front porch: peaked roof, stick-truss posts/braces, raised wooden stairs
    s.roof_gable(-1.65,1.65,10.3,11.75,3.95,4.95,axis="v",over=0.12)
    s.column(-1.45,11.55,1.0,3.95,0.1); s.column(1.45,11.55,1.0,3.95,0.1)
    s.box(-1.55,1.55,11.48,11.62,3.55,3.75,mat='trim')
    s.box(-0.09,0.09,11.48,11.62,3.75,4.7,mat='trim')
    s.steps(F,0.5,w=2.5,top=1.0,n=5)
    s.rail(((-1.3,11.9),(-1.3,10.4)),0.35,1.75,n=6)
    s.rail(((1.3,10.4),(1.3,11.9)),0.35,1.75,n=6)
    # East door shelter roof; west door steps/ramp rails
    s.roof_gable(6.3,7.45,-2.95,-0.55,3.35,4.15,axis="u",over=0.1)
    s.column(7.25,-2.75,0.55,3.35,0.09); s.column(7.25,-0.75,0.55,3.35,0.09)
    s.steps(Rt,(8.24+1.75)/18.58,w=1.7,top=0.55,n=3)
    s.steps(Lf,(-1.75+10.34)/18.58,w=1.7,top=0.55,n=3)
    s.brackets(((-6.35,8.55),(6.35,8.55)),8.55,n=12)
    # Two brick chimneys on east roof slope, positions per Section 7
    s.chimney(3.3,6.5,10.4,13.5,w=0.78,mat='accent')
    s.chimney(3.9,-7.0,10.2,13.4,w=0.78,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m, ridge 13.0m, chimney top/total 13.5m from 2.5-story form, 14ft hall ceiling and Photo 1 proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
