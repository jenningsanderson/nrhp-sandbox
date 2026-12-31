#!/usr/bin/env python3
"""St. Nicholas Ukrainian Catholic Church (610 South Heald St., Wilmington).
Evidence: 1909 rusticated cement-block church 31x71 ft, raised finished basement,
1917 orange-brick vestibule projecting 10 ft at NW front: stepped brick
gable (4 steps/side) with central oculus, engaged pilasters, corbeled/
dentil cornice, three arched facade windows (large center, smaller flanks),
basement door at sidewalk. Three cupolas on vestibule roof - large central
faceted Byzantine dome on octagonal drum with lantern+cross, smaller
flanking domes, all gilded metal. Sides: three double 2/2 windows high on
each long elevation, basement window scars/small windows. Rear squared
apse + enclosed porch (footprint is a plain 20.9x10.3 m rectangle, so apse/
porch are inset/flagged, not protruded beyond outline).
MATCH: top candidate point-in-footprint score 90; 216.9 m2 vs 31x71 ft
(204 m2) confirms identity. Front = NW (-u).
Frame u at -25.6 deg from east; anchor = footprint ring vertex-mean,
never the NRHP point. Bespoke, no procedural generator."""
import math, sys
from pathlib import Path
REF="100006071"; NAME="St. Nicholas Ukrainian Catholic Church"; GERS="e9a90f4d-8ff7-4e33-abb6-9414e6ddc20d"
ANG=-25.6; EAVE=6.0; TOTAL=13.6
WALL=[0.62,0.58,0.52,1]; ROOF=[0.24,0.25,0.28,1]; ACCENT=[0.72,0.42,0.24,1]; TEXTURE="ashlar"
ANCHOR=(-75.5447071, 39.727613975)
FOOTPRINTS=[
 {'gersId': 'e9a90f4d-8ff7-4e33-abb6-9414e6ddc20d', 'version': 4, 'outline': [[-75.544571, 39.727615], [-75.5447907, 39.7276966], [-75.5448432, 39.7276129], [-75.5446235, 39.7275314], [-75.544571, 39.727615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000067d65240dae252c01e8a027d22dd43408eeacfd9dde252c08834852925dd4340ac5c03b6dee252c0e8d2646b22dd43408448861cdbe252c013e8b8bf1fdd434067d65240dae252c01e8a027d22dd4340",-75.5447071,39.727613975)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.4,10.3,-4.9,4.9,0,6.0)                      # rockface block nave
    s.walls(-10.3,-7.4,-4.9,4.9,0,6.4,mat="accent")        # orange-brick vestibule
    s.roof_gable(-10.3,10.3,-4.9,4.9,6.0,9.0,axis="u",over=0.35)
    for i in range(5):  # stepped gable, 4 steps each side to blunted peak
        w=4.9-i*0.92; s.box(-10.62,-10.28,-w,w,6.4+i*0.58,6.98+i*0.58,mat="accent")
    s.box(9.7,10.42,-1.8,1.8,0,4.3)                        # squared apse (inset in footprint)
    s.roof_hip(9.7,10.42,-1.8,1.8,4.3,5.5,0.5,over=0.12)
def openings(s):
    F=((-10.62,-4.9),(-10.62,4.9))
    s.win(F,0.5,1.85,3.15,5.95,"arch",mat="roof")           # large central arched window
    for t in (0.17,0.83): s.win(F,t,0.95,3.3,5.6,"arch",mat="roof")
    s.win(F,0.5,0.95,6.95,7.9,"disc",mat="roof")           # oculus in pediment
    s.win(F,0.5,1.15,0.08,2.25,"door")                      # basement door at sidewalk
    for v in (4.9,-4.9):                                    # three double windows, each side
        for u in (-2.6,1.6,5.8): s.win(((u-0.75,v),(u+0.75,v)),0.5,1.45,3.35,5.6,mat="roof")
        for u in (-4.6,-1.4,1.8,5.0,8.0): s.win(((u-0.4,v),(u+0.4,v)),0.5,0.72,0.75,1.75,mat="roof")
    s.win(((-9.7,-4.9),(-8.0,-4.9)),0.5,1.7,2.0,4.45,"door")  # SW vestibule double door
    s.win(((-8.0,4.9),(-9.7,4.9)),0.5,1.7,2.0,4.45,"door")    # NE vestibule door
    s.win(((10.42,-1.8),(10.42,1.8)),0.5,1.3,2.6,4.1,mat="roof")  # apse window
def refine(s):
    for v in (-4.55,-1.65,1.65,4.55): s.box(-10.72,-10.3,v-0.34,v+0.34,0,6.4,mat="accent")  # pilasters
    s.band(-10.3,-7.4,-4.9,4.9,6.08,6.4,mat="accent",off=0.13)  # corbeled cornice
    s.box(-10.0,-7.7,-6.15,-4.9,1.85,2.05,mat="trim")       # SW porch deck
    s.roof_shed_v(-10.0,-7.7,-6.25,-4.85,2.95,4.75,over=0.1)  # porch shed roof
    for u in (-9.8,-7.9): s.column(u,-5.95,2.05,3.15,0.09)
    s.steps(((-9.7,-5.85),(-8.0,-5.85)),0.5,w=1.7,top=1.85,n=5)
    # three cupolas (gilded domes = orange accent)
    s.cyl(-8.85,0,1.18,8.35,9.75,mat="trim",seg=8); s.cone(-8.85,0,1.5,9.75,11.75,mat="accent",seg=8)
    s.cyl(-8.85,0,0.36,11.75,12.45,mat="trim",seg=8); s.cone(-8.85,0,0.5,12.45,13.05,mat="accent",seg=8)
    s.box(-8.92,-8.78,-0.07,0.07,13.05,13.6,mat="trim"); s.box(-9.12,-8.58,-0.06,0.06,13.32,13.44,mat="trim")
    for v in (-3.45,3.45):
        s.cyl(-8.85,v,0.58,7.15,8.15,mat="trim",seg=8); s.cone(-8.85,v,0.8,8.15,9.45,mat="accent",seg=8)
        s.box(-8.9,-8.8,v-0.05,v+0.05,9.45,10.15,mat="trim"); s.box(-9.02,-8.68,v-0.045,v+0.045,9.82,9.92,mat="trim")
    s.chimney(9.75,-3.6,5.2,8.6,0.72,mat="accent")          # rear brick chimney

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Tall one-story + raised basement, eave 6.0 m, ridge 9.0, central cupola cross 13.6 m from Sec.7/Fig.8 proportions; Overture height 4.05 m is below eave, not used.",photo_credit="NRHP nomination form (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
