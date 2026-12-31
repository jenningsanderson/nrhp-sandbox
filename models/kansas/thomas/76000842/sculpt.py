#!/usr/bin/env python3
"""Thomas County Courthouse (76000842), 300 N. Court, Colby.
Evidence: 1906-07 Richardsonian Romanesque red-brick courthouse; five-story west tower projecting from west facade, stone steps to Syrian-arch main entrance, carved imposts/string course with county name/date, Seth Thomas four-face clock, pyramidal spire with wall dormers, projecting west wings with 3 aligned windows/story incl half-basement, arched 2nd-story windows, bracketed/dentilled entablature broken by central wall dormer per wing, hipped roof now off-white asphalt shingles (orig slate); N/S central wall dormer flanked by chimneys, stone balustrade, two-story archway, 2 windows/story each side; E facade tall central chimney, 3 windows/floor each side, stepped-back ends with dormers. Photos PDF viewed (west front).
MATCH: score 115.0 point-in-footprint + name-sim 1.00, dist 0, area 568.2m2, margin 115 over next; stepped east footprint modelled as main block + east projection. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28.2m at 90deg, v depth 21.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000842"; NAME="Thomas County Courthouse"; GERS="1b8494cc-da47-4d84-aea8-4858eb980ec6"
ANG=90; EAVE=10.6; TOTAL=24.0; W=28.2; D=21.3
WALL=[0.47, 0.23, 0.17, 1]; ROOF=[0.82, 0.8, 0.74, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-101.04286399, 39.39609236)
FOOTPRINTS=[{'gersId': '1b8494cc-da47-4d84-aea8-4858eb980ec6', 'version': 3, 'outline': [[-101.043032, 39.3962191], [-101.0430311, 39.3959636], [-101.0428245, 39.395964], [-101.0428247, 39.396018], [-101.0427839, 39.3960181], [-101.0427844, 39.3961683], [-101.0428156, 39.3961682], [-101.0428157, 39.3962196], [-101.043032, 39.3962191]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009d2b4a09c14259c07946b64eb7b243407fcd8305c14259c006346cefaeb24340ecbdf8a2bd4259c05932c7f2aeb24340817dcfa3bd4259c04c50c3b7b0b24340e7d2aef8bc4259c0e10f9ab8b0b24340dbb1c7fabc4259c0201b92a4b5b243408d70a47dbd4259c08b5bbba3b5b2434058d00f7ebd4259c06104e852b7b243409d2b4a09c14259c07946b64eb7b24340",-101.04286399,39.39609236)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-14.2,14.0,-3.4,14.4,0,EAVE)
    s.walls(-8.2,8.4,-6.9,-3.4,0,9.8)
    s.roof_hip(-14.2,14.0,-3.4,14.4,EAVE,14.2,6.0,over=0.4)
    s.roof_hip(-8.2,8.4,-6.9,-3.4,9.8,12.0,3.5,over=0.3)  # stage5: east roof meets main block cleanly
    s.box(-2.6,2.6,10.8,15.3,0,18.6,mat='wall')  # five-story clock tower projecting west
    s.pyramid(0,13.05,2.6,2.3,18.6,TOTAL)  # pyramidal spire
    # Stage 2
    F=((-14.2,14.4),(14.0,14.4)); Bk=((8.4,-6.9),(-8.2,-6.9)); Lf=((-14.2,-3.4),(-14.2,14.4)); Rt=((14.0,14.4),(14.0,-3.4))
    for t in (0.08,0.19,0.30,0.70,0.81,0.92):
        s.win(F,t,1.15,0.7,2.5); s.win(F,t,1.15,3.4,6.1); s.win(F,t,1.15,7.0,9.9,'arch')
    TF=((-2.6,15.3),(2.6,15.3))  # tower front plane (stage5: was facade plane behind tower)
    s.win(TF,0.5,2.6,0.9,4.6,'arch')  # Syrian-arch entrance in tower base
    for u in (-1.62,1.62): s.box(u-0.18,u+0.18,15.3,15.52,0.9,3.9,mat='trim')  # arch imposts
    for t in (0.3,0.5,0.7): s.win(TF,t,0.55,11.0,15.2)  # tall narrow tower lights
    # Seth Thomas four-face clock: discs on all four tower sides (east plane offset out of tower box)
    s.win(TF,0.5,1.7,15.9,17.6,'disc')
    s.win(((2.6,10.6),(-2.6,10.6)),0.5,1.7,15.9,17.6,'disc')
    s.win(((-2.6,10.8),(-2.6,15.3)),0.5,1.7,15.9,17.6,'disc')
    s.win(((2.6,15.3),(2.6,10.8)),0.5,1.7,15.9,17.6,'disc')
    for seg in (Lf,Rt):
        for t in (0.18,0.36,0.64,0.82):
            s.win(seg,t,1.1,0.7,2.5); s.win(seg,t,1.1,3.4,6.1); s.win(seg,t,1.1,7.0,9.9,'arch')
        s.win(seg,0.5,2.2,0.4,6.4,'arch')  # two-story central archway N/S
    for t in (0.12,0.28,0.42,0.58,0.72,0.88):
        s.win(Bk,t,1.1,0.7,2.5); s.win(Bk,t,1.1,3.4,6.1); s.win(Bk,t,1.1,7.0,9.6)
    # Stage 3
    s.band(-14.2,14.0,-3.4,14.4,10.15,10.6,mat='trim',off=0.12)  # bracketed entablature (brackets simplified)
    s.band(-14.2,14.0,-3.4,14.4,6.45,6.75,mat='trim',off=0.08)  # string course
    s.band(-2.6,2.6,10.8,15.3,15.5,15.85,mat='trim',off=0.1)
    s.box(-2.2,2.2,15.3,15.5,5.0,5.7,mat='trim')  # inscribed string-course panel on tower front (lettering not modelled)
    s.steps(((-2.0,15.3),(2.0,15.3)),0.5,w=3.2,top=0.9,n=4)
    s.dormer(-9.5,13.2,'N',10.4,w=2.6,h=2.2,depth=2.2); s.dormer(9.5,13.2,'N',10.4,w=2.6,h=2.2,depth=2.2)  # wing wall dormers
    s.dormer(-13.2,5.5,'E',10.4,w=2.4,h=2.0,depth=2.0); s.dormer(13.0,5.5,'W',10.4,w=2.4,h=2.0,depth=2.0)  # N/S dormers
    s.dormer(0,15.0,'N',18.4,w=1.1,h=1.5,depth=1.0)  # spire wall dormer, west
    s.dormer(0,10.95,'S',18.4,w=1.1,h=1.5,depth=1.0)  # spire wall dormer, east
    s.dormer(-2.45,13.05,'W',18.4,w=1.0,h=1.4,depth=0.9)  # spire wall dormer, north
    s.dormer(2.45,13.05,'E',18.4,w=1.0,h=1.4,depth=0.9)   # spire wall dormer, south
    for u,v in ((-13.4,2.5),(-13.4,8.5),(13.2,2.5),(13.2,8.5)): s.chimney(u,v,11.5,14.6,0.85)  # dormer-flanking chimneys N/S
    s.chimney(0,-6.2,10.0,15.2,1.1)  # tall east chimney
    for u in (-2.6,2.6):
        for v in (10.8,15.3): s.column(u,v,18.6,20.3,0.22,mat='trim')  # spire corner pinnacles
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m (2 stories+half-basement), ridge 14.2, tower/spire total 24m from photo proportion vs 28.2m front; Overture height 11.79m noted, not used as total.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
