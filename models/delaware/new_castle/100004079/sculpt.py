#!/usr/bin/env python3
"""Taylor's Bridge School (121 Flemings Landing Rd., Townsend).
Evidence: NPS Text Sec.7 + photo log viewed. 1925 one-room school:
'one-and-a-half story, five-bay, brick veneered, frame schoolhouse, with
a side-gable roof', Flemish bond, wood-shingle roof, boxed cornices;
front one-story shed-roof section (restrooms/coal) + front-gable portico
with columns at NW bay; 'four-sided cupola at the northwest gable end'
with 'red domed roof'; NW gable clad in clapboard with paired austral
windows + fan vent; rear band of six austral windows; SE exterior brick
chimney at gable ridge. Classroom 39x23 ft.
MATCH: top candidate, exact name, score 42.8, dist 22.2 m, area
137.8 m2. Frame ANG=-60: u SE along front, v NE inward (front min v).
Main u-10.1..3.1, SE projection u3.1..4.7 (chimney/coal end).
Anchor = footprint ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="100004079"; NAME="Taylor's Bridge School"; GERS="22c8c358-1b70-4412-8c56-9e53acabb0dc"
ANG=-60; EAVE=4.3; TOTAL=8.9
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.17, 0.21, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-75.58828630000001, 39.40540108571429)
FOOTPRINTS=[
 {'gersId': '22c8c358-1b70-4412-8c56-9e53acabb0dc', 'version': 2, 'outline': [[-75.5882605, 39.4053638], [-75.5882703, 39.405377], [-75.5882179, 39.4054], [-75.5882932, 39.4055022], [-75.5883934, 39.4054581], [-75.5883083, 39.4053427], [-75.5882605, 39.4053638]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000d5415e0fa6e552c0bcfd03f6e2b3434052ed7838a6e552c07ac6be64e3b34340ffdab05ca5e552c032e6ae25e4b34340639d8598a6e552c060baff7ee7b34340aa8bca3ca8e552c0fbb20f0de6b34340c81ddbd7a6e552c00f160445e2b34340d5415e0fa6e552c0bcfd03f6e2b34340",-75.58828630000001,39.40540108571429)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    s.box(-10.2,4.8,-5.0,5.2,0,0.45,mat='trim')               # brick foundation / water table
    s.walls(-10.06,3.05,-2.6,5.07,0,4.3)                      # classroom block
    s.roof_gable(-10.06,3.05,-2.6,5.07,4.3,6.9,axis="u",over=0.38)
    s.walls(-10.06,3.05,-4.83,-2.6,0,3.1)                     # front shed-roof section
    s.roof_shed_v(-10.06,3.05,-4.83,-2.6,3.1,4.35,over=0.3)
    s.walls(3.05,4.68,-4.87,-0.14,0,3.6)                      # SE projection (coal/hall end)
    s.roof_gable(3.05,4.68,-4.87,-0.14,3.6,5.1,axis="u",over=0.28)
    s.box(-9.9,-7.1,-6.7,-4.8,0.25,0.5,mat='trim')            # portico deck
    s.roof_gable(-9.9,-7.1,-6.7,-4.7,3.45,4.6,axis="v",over=0.22)  # front-gable portico roof
def openings(s):
    F=((-10.06,-4.83),(3.05,-4.83))
    W(s,*F,[0.12],1.7,0.5,3.05,"door")                        # paired doors under portico, NW bay
    W(s,*F,[0.38,0.58,0.78,0.94],1.1,1.15,2.95)              # four evenly spaced front windows
    W(s,(3.05,5.07),(-10.06,5.07),[0.1,0.26,0.42,0.58,0.74,0.9],1.35,1.25,3.75)  # rear band of six austral windows
    W(s,(-10.06,5.07),(-10.06,-2.6),[0.38,0.62],1.25,1.3,3.7)   # NW clapboard gable, paired austral
    W(s,(-10.06,5.07),(-10.06,-2.6),[0.5],1.1,4.9,6.0,"disc")   # fan-shaped vent
    W(s,(4.68,-4.87),(4.68,-0.14),[0.3,0.72],1.0,1.15,2.9)      # SE projection windows
    W(s,(3.05,-0.14),(3.05,5.07),[0.45],1.0,1.3,3.4)
def refine(s):
    s.box(-10.22,-10.04,-2.6,5.07,0.45,4.3,mat='trim')        # clapboard NW gable cladding (pale)
    s.band(-10.06,3.05,-2.6,5.07,4.02,4.32,mat='trim',off=0.16)  # boxed cornice
    s.band(-10.06,4.68,-4.87,5.07,0.42,0.62,mat='wall',off=0.1)  # water table
    for u in (-9.65,-7.35): s.column(u,-6.45,0.5,3.45,0.13)   # portico columns
    s.rail(((-9.65,-6.45),(-7.35,-6.45)),0.6,1.45,n=7)        # portico balustrade (approx.)
    s.steps(((-10.06,-4.83),(3.05,-4.83)),0.12,w=2.0,top=0.5,n=3)
    s.box(-8.85,-7.55,0.55,1.85,6.55,7.85,mat='trim')         # four-sided cupola at NW gable end
    for du,dv in ((-0.55,-0.55),(0.55,-0.55),(-0.55,0.55),(0.55,0.55)):
        s.win(((-8.2+du,0.5),(-8.2+du,1.9)),0.5,0.55,6.85,7.6)
    s.pyramid(-8.2,1.2,0.85,0.85,7.85,8.85,mat='wall')        # red domed cupola roof (brick-red wall mat)
    s.cyl(-8.2,1.2,0.035,8.85,9.35,mat='accent',seg=6)        # weathervane rod
    s.chimney(4.55,1.2,0.45,7.7,w=1.05)                       # exterior SE brick chimney at ridge

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 4.3 m, ridge 6.9 m, cupola dome to 8.9 m from 1.5-story proportions and 39x23 ft classroom; no Overture height. Front shed eave 3.1 m; portico ridge 4.6 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
