#!/usr/bin/env python3
"""Third Fitzwilliam Meetinghouse (77000162), Village Green, Fitzwilliam.
Evidence read/viewed: 1817 white clapboard meetinghouse/town hall 58x66ft, 30ft posts, west open porch 6ft deep 40ft across granite floor double steps, double pediment, Ionic pilasters/coupled columns, Palladian center 2nd floor flanked 12/12, 3 doors under porch, 4-stage tower: clock stage corner Gothic spires, arched belfry balustrade, octagonal stage, spire+weathervane. Photo viewed SW.
MATCH: CONFIDENT: 75ec1408 named 'Fitzwilliam Town Hall' 393.3m2 score34.2 dist20.5m, 17.2x23.4m vs 58x66ft+porch. Rejected nearer ML fragments 6f6f92c9/4a1b534c (54/73m2, inside/adjacent) and 05539e91 Fitzwilliam Library.
Frame: u at 91deg from east; explicit dims in massing/openings/refine.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import math, sys
from pathlib import Path
REF="77000162"; NAME="Third Fitzwilliam Meetinghouse"; GERS="75ec1408-37cb-47f8-a750-35e83af2a501"
ANG=91; EAVE=9.1; TOTAL=30.0
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.35, 0.35, 0.37, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1446025, 42.7794828)
FOOTPRINTS=[{'gersId': '75ec1408-37cb-47f8-a750-35e83af2a501', 'version': 1, 'outline': [[-72.1444627, 42.7795628], [-72.1447469, 42.7795583], [-72.1447423, 42.7794028], [-72.1444581, 42.7794073], [-72.1444627, 42.7795628]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007bff7ae03e0952c0cf96bdb6c8634540a26c8088430952c0a5e9fd90c863454043363575430952c096349078c36345401bc92fcd3e0952c0c0e14f9ec36345407bff7ae03e0952c0cf96bdb6c8634540",-72.1446025,42.7794828)
T,_th=uv_transform(ANG)

def massing(s):
 s.walls(-8.6,8.6,-11.7,7.8,0,EAVE); s.roof_gable(-8.6,8.6,-11.7,7.8,EAVE,13.2,axis="v",over=0.4)
 s.walls(-6.1,6.1,7.8,10.8,0,7.6,sides="EW"); s.roof_gable(-6.1,6.1,7.8,10.8,7.6,10.4,axis="v",over=0.35)  # porch shallowed toward documented 6ft
 s.box(-2.6,2.6,6.6,11.4,10.0,16.6,mat='wall')
 s.box(-2.2,2.2,7.0,11.0,16.6,20.6,mat='wall')
 s.cyl(0,9.0,1.85,20.6,22.4,mat='wall',seg=8); s.cone(0,9.0,1.95,22.4,22.95,mat='trim',seg=8)  # first octagonal stage + cap
 s.cyl(0,9.0,1.45,22.95,25.2,mat='wall',seg=8); s.cone(0,9.0,1.55,25.2,TOTAL,mat='roof',seg=8)  # second octagonal stage + slender spire
def openings(s):
 F=((-8.6,7.8),(8.6,7.8)); S=((8.6,-11.7),(8.6,7.8)); N=((-8.6,7.8),(-8.6,-11.7))
 s.win(F,0.5,1.5,0.2,3.4,'door')
 for t in (0.28,0.72): s.win(F,t,1.05,0.2,3.2,'door'); s.win(F,t,1.05,4.8,7.6)
 s.win(F,0.5,2.0,4.8,8.3,'arch')
 for t in (0.08,0.92): s.win(F,t,1.0,1.4,4.0); s.win(F,t,1.0,5.0,7.6)
 for seg in (S,N):  # documented eight 12/12 per side row, two rows
  for i in range(8):
   t=(i+0.5)/8; s.win(seg,t,0.95,1.5,4.1); s.win(seg,t,0.95,5.2,7.8)
 for t in (0.18,0.39,0.61,0.82):  # documented four per rear level
  s.win(((8.6,-11.7),(-8.6,-11.7)),t,0.95,1.5,4.1); s.win(((8.6,-11.7),(-8.6,-11.7)),t,0.95,5.2,7.8)
 s.win(((-6.1,10.8),(6.1,10.8)),0.5,1.1,8.3,9.8,'disc')
 s.win(((-2.6,11.4),(2.6,11.4)),0.5,1.7,12.4,15.2,'disc')
 for seg in (((-2.2,11.0),(2.2,11.0)),((2.2,7.0),(2.2,11.0)),((-2.2,11.0),(-2.2,7.0))):
  s.win(seg,0.5,1.5,17.2,20.0,'arch')
def refine(s):
 for u in (-5.9,-2.0,2.0,5.9): s.column(u,10.55,0.35,7.6,0.3)  # Ionic porch columns
 s.box(-6.4,6.4,10.3,10.95,7.35,7.85,mat='trim')
 for seg in (((-2.75,11.25),(2.75,11.25)),((2.75,6.75),(2.75,11.25)),((-2.75,11.25),(-2.75,6.75))): s.rail(seg,16.75,17.45,n=8)  # clock-stage balustrade
 s.band(-8.6,8.6,-11.7,7.8,8.65,9.1,mat='trim',off=0.09)
 s.box(-2.95,2.95,6.3,11.7,16.35,16.75,mat='trim'); s.box(-2.55,2.55,6.65,11.35,20.35,20.75,mat='trim')
 for u in (-2.6,2.6):
  for v in (6.6,11.4): s.cone(u,v,0.32,16.6,18.3,mat='roof',seg=6)
 s.steps(((-6.1,10.8),(6.1,10.8)),0.5,w=5.0,top=0.4,n=3)

def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.1m/total 30.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
