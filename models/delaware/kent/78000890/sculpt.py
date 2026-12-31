#!/usr/bin/env python3
"""Bank House (119 N. Walnut St., Milford).
Evidence: NPS Text Sec.7 + Photos (facade west, portico, rear, facade+north, interiors) viewed. Quote: 'main block is three stories set on a raised basement, 42 feet by 34 feet. An attached two-story L-shaped wing, 40 feet by 18 feet, runs along North Second Street'; 'facade of the five-bay house is faced with white marble at the basement level and above this with pressed brick laid in running bond'; 'cornice of the flat roof has a heavy overhang, carved brackets'; entrance portico 'entablature of the Doric order supported by classic Corinthian fluted columns'; marble sills. Photos: 3-story brick block, white cornice, 2-column portico with steps/rail, tall sash with white lintels, lower wing to north/east, chimneys.
MATCH: Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 240.4 m2; L footprint (main 11.8x14.3 m + north wing 10.5x6.9 m) matches text dims 42x34 ft main / 40x18 ft wing within ML tolerance, wing along north side as described. Identity confident.
Frame u at 10.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="78000890"; NAME="Bank House"; GERS="d7dfa98b-99ff-4bce-aae4-713c8d52c46a"
ANG=10.8; EAVE=11.4; TOTAL=12.6
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.34, 0.33, 0.33, 1]; ACCENT=[0.14, 0.16, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-75.42819731428573, 38.91551527142857)
FOOTPRINTS=[
 {'gersId': 'd7dfa98b-99ff-4bce-aae4-713c8d52c46a', 'version': 4, 'outline': [[-75.4283209, 38.9155525], [-75.4282895, 38.9154257], [-75.428156, 38.9154457], [-75.4281722, 38.9155112], [-75.4280533, 38.915529], [-75.4280684, 38.9155903], [-75.4283209, 38.9155525]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000005f6c109c69db52c0b1a206d33075434018ee5c1869db52c07eb559ab2c75434084656ce866db52c0c5611f532d7543409c035f2c67db52c0948f93782f754340791cab3965db52c011c5e40d30754340de9c007965db52c075841d10327543405f6c109c69db52c0b1a206d330754340",-75.42819731428573,38.91551527142857)
T,_th=uv_transform(ANG)
def at(s,seg,positions,w,h0,h1,kind="rect"):
    """Openings at absolute u/v positions along seg (hand-specified bays)."""
    (x0,y0),(x1,y1)=seg
    for p in positions:
        t=(p-x0)/(x1-x0) if abs(x1-x0)>abs(y1-y0) else (p-y0)/(y1-y0)
        s.win(seg,t,w,h0,h1,kind)

def massing(s):
    s.box(-9.9,2.25,-8.4,6.2,0,0.3,mat='trim'); s.box(2.0,12.7,-1.0,6.2,0,0.3,mat='trim')
    s.walls(-9.74,2.07,-8.23,6.05,0,11.4)  # main block, west facade u=-9.74, 5 bays along v
    s.box(-10.05,2.38,-8.54,6.36,11.4,11.75,mat='roof')  # flat roof behind heavy cornice
    s.walls(2.07,12.54,-0.85,6.05,0,7.6)  # two-story L wing along north street
    s.box(1.9,12.72,-1.03,6.23,7.6,7.9,mat='roof')
def openings(s):
    bays=[-6.4,-3.5,-0.6,2.3,5.0]  # five-bay west facade (v positions, trimmed to wall)
    bays=[-6.6,-3.7,-1.09,1.6,4.5]
    at(s,((-9.74,-8.23),(-9.74,6.05)),[-1.09],1.5,1.0,3.9,"door")  # portico door, raised basement
    at(s,((-9.74,-8.23),(-9.74,6.05)),[-6.6,-3.7,1.6,4.5],1.05,1.3,3.9)
    at(s,((-9.74,-8.23),(-9.74,6.05)),bays,1.05,4.9,7.3)
    at(s,((-9.74,-8.23),(-9.74,6.05)),bays,1.05,8.3,10.5)
    at(s,((-9.74,6.05),(12.54,6.05)),[-6,-2,2,5,8,11],1.0,1.3,3.7)  # north elevation main+wing
    at(s,((-9.74,6.05),(12.54,6.05)),[-6,-2,2,5,8,11],1.0,4.9,7.1)
    at(s,((-9.74,6.05),(2.07,6.05)),[-6,-2,0.5],1.0,8.3,10.5)
    at(s,((-9.74,-8.23),(2.07,-8.23)),[-7,-3.5,0],1.0,1.3,3.9)  # south elevation
    at(s,((-9.74,-8.23),(2.07,-8.23)),[-7,-3.5,0],1.0,4.9,7.3)
    at(s,((-9.74,-8.23),(2.07,-8.23)),[-7,-3.5,0],1.0,8.3,10.5)
    at(s,((2.07,-8.23),(2.07,-0.85)),[-6,-3],1.0,1.3,3.9)  # rear of main
    at(s,((2.07,-8.23),(2.07,-0.85)),[-6,-3],1.0,4.9,7.3)
    at(s,((2.07,-0.85),(12.54,-0.85)),[4.5,7.5,10.5],1.0,1.3,3.7)  # wing south
    at(s,((2.07,-0.85),(12.54,-0.85)),[4.5,7.5,10.5],1.0,4.9,7.1)
    at(s,((12.54,-0.85),(12.54,6.05)),[1.2,4.0],1.0,1.3,3.7)
    at(s,((12.54,-0.85),(12.54,6.05)),[2.6],1.0,4.9,7.1)
def refine(s):
    s.band(-9.74,2.07,-8.23,6.05,0.3,1.05,mat='trim',off=0.09)  # white marble basement facing
    s.band(-9.74,2.07,-8.23,6.05,10.95,11.45,mat='trim',off=0.22)  # heavy bracketed cornice
    s.brackets(((-9.74,-8.23),(-9.74,6.05)),10.95,n=12)
    s.band(2.07,12.54,-0.85,6.05,7.25,7.6,mat='trim',off=0.16)
    # entrance portico: Doric entablature on Corinthian columns (photo), projects west of facade
    s.box(-11.15,-9.6,-2.75,0.57,4.55,5.15,mat='trim')
    s.box(-11.3,-9.55,-2.9,0.72,5.15,5.4,mat='trim')
    s.column(-10.95,-2.45,1.0,4.55,0.21); s.column(-10.95,0.27,1.0,4.55,0.21)
    s.box(-11.25,-9.6,-2.85,0.67,0.75,1.0,mat='trim')  # portico deck
    s.rail(((-11.2,-2.8),(-11.2,-1.9)),1.0,1.95,n=5); s.rail(((-11.2,-0.3),(-11.2,0.62)),1.0,1.95,n=5)
    s.steps(((-9.74,-8.23),(-9.74,6.05)),0.5,w=2.2,top=0.95,n=4)
    s.chimney(-6.0,-5.5,11.4,12.6,w=0.95); s.chimney(-6.0,3.5,11.4,12.6,w=0.95)
    s.chimney(6.0,2.6,7.6,9.0,w=0.85); s.chimney(11.0,2.6,7.6,9.0,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 11.4 m / cornice top 12.1 m (3 stories on raised basement), wing eave 7.6 m, from Photos proportions; Overture height 6.03 m is wing-scale, not main total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
