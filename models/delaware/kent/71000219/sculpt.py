#!/usr/bin/env python3
"""Old Statehouse (The Green, Dover). Evidence: NPS Text Sec.7 + Photos viewed in cache-K1. Five-bay brick late Middle Georgian, Flemish bond front, marble lintels, fanlight over door, Palladian window center of second floor, shingled hipped roof topped with octagonal cupola; faces west on The Green; attached wings/additions are later enlargements, not the original block (Text Sec.7). Photo p.1: white multi-stage cupola with dome/spire, colonnaded addition at right excluded. MATCH: REASSIGNED: top candidate ec249802 (score 90, point-in, unnamed, 302.9m2, irregular SE block) rejected as adjacent addition/neighbour; chosen candidate 2 e944c6b1 named 'The Old State House', score 48.7, dist 12.5m, 275m2, clean 21x13.2m rectangle matching 5-bay west front in photo. NRHP point falls in the addition complex. Frame u at 108 deg from east; anchor=footprint ring vertex-mean, never NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="71000219"; NAME="Old Statehouse"; GERS="e944c6b1-5854-4b54-bfd7-7b803b203862"
ANG=108; EAVE=7.6; TOTAL=17.4
WALL=[0.54, 0.32, 0.25, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.52289090000001, 39.156513475)
FOOTPRINTS=[
 {'gersId': 'e944c6b1-5854-4b54-bfd7-7b803b203862', 'version': 2, 'outline': [[-75.5228574, 39.1566216], [-75.5229991, 39.1565869], [-75.5229267, 39.1564054], [-75.5227804, 39.15644], [-75.5228574, 39.1566216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002f5ee27e76e152c071ec342d0c944340999537d178e152c0b33d1f0a0b94434022ad8ca177e152c07af5961705944340593fec3b75e152c0a4e4d539069443402f5ee27e76e152c071ec342d0c944340",-75.52289090000001,39.156513475)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-10.6,10.6,-6.6,6.6,0,7.6); s.roof_hip(-10.6,10.6,-6.6,6.6,7.6,10.8,inset=4.2,over=0.4)
    # Stage 5: tall white multi-stage cupola per photo (was squat cone):
    # square stage, balustrade cornice slab, arched octagonal lantern,
    # smaller upper octagonal stage, stacked dome, weathervane finial.
    s.box(-1.35,1.35,-1.35,1.35,10.0,12.4,mat='trim')            # square stage
    s.box(-1.58,1.58,-1.58,1.58,12.4,12.65,mat='trim')           # cornice / balustrade slab
    s.cyl(0,0,1.05,12.65,14.35,mat='trim',seg=8)                 # octagonal lantern
    s.cyl(0,0,1.24,14.35,14.58,mat='trim',seg=8)                 # lantern cornice
    s.cyl(0,0,0.78,14.58,15.55,mat='trim',seg=8)                 # smaller upper stage
    s.cone(0,0,0.98,15.55,16.35,mat='trim',seg=8)                # dome, lower curve
    s.cone(0,0,0.60,16.20,16.85,mat='trim',seg=8)                # dome, upper curve
    s.cone(0,0,0.15,16.80,17.4,mat='accent',seg=8)               # weathervane finial
def openings(s):
    for v in (6.6,-6.6):
        seg=((-10.6,v),(10.6,v))
        for t in (0.1,0.3,0.7,0.9): s.win(seg,t,1.05,1.25,3.5); s.win(seg,t,1.05,4.6,6.8)
    s.win(((-10.6,6.6),(10.6,6.6)),0.5,1.35,0.3,3.2,'door'); s.win(((-10.6,6.6),(10.6,6.6)),0.5,1.5,3.25,3.95,'arch')
    # Palladian window: tripartite (stage 5) — tall arched centre, flanking lights
    s.win(((-10.6,6.6),(10.6,6.6)),0.5,1.1,4.45,7.0,'arch')
    s.win(((-10.6,6.6),(10.6,6.6)),0.450,0.55,4.6,6.8); s.win(((-10.6,6.6),(10.6,6.6)),0.550,0.55,4.6,6.8)
    for t in (0.1,0.3,0.7,0.9): s.win(((-10.6,6.6),(10.6,6.6)),t,0.8,0.12,0.48)  # basement windows
    s.win(((-10.6,-6.6),(10.6,-6.6)),0.5,1.05,1.25,3.5); s.win(((-10.6,-6.6),(10.6,-6.6)),0.5,1.05,4.6,6.8)
    for u in (-10.6,10.6):
        seg=((u,6.6),(u,-6.6))
        for t in (0.3,0.7): s.win(seg,t,1.0,1.25,3.5); s.win(seg,t,1.0,4.6,6.8)
def refine(s):
    s.band(-10.6,10.6,-6.6,6.6,7.25,7.6,off=0.14); s.band(-10.6,10.6,-6.6,6.6,0.55,0.8,off=0.09)
    s.band(-1.35,1.35,-1.35,1.35,12.05,12.4,off=0.1)  # square-stage cornice
    # arched openings on each cupola stage, four faces (photo)
    for sgn in (1,-1):
        s.box(-0.32,0.32,sgn*1.30,sgn*1.42,10.9,12.1,mat='accent')
        s.box(sgn*1.30,sgn*1.42,-0.32,0.32,10.9,12.1,mat='accent')
        s.box(-0.26,0.26,sgn*0.92,sgn*1.04,13.05,14.15,mat='accent')
        s.box(sgn*0.92,sgn*1.04,-0.26,0.26,13.05,14.15,mat='accent')
        s.box(-0.20,0.20,sgn*0.66,sgn*0.78,14.85,15.40,mat='accent')
        s.box(sgn*0.66,sgn*0.78,-0.20,0.20,14.85,15.40,mat='accent')
    # pedimented door surround (photo)
    s.column(-1.0,7.05,0.4,3.55,0.11); s.column(1.0,7.05,0.4,3.55,0.11)
    s.box(-1.35,1.35,6.55,7.3,3.55,3.8,mat='trim')
    s.roof_gable(-1.35,1.35,6.5,7.35,3.8,4.25,axis="v",over=0.08,mat='trim',gable='trim')
    s.steps(((-10.6,6.6),(10.6,6.6)),0.5,w=2.4,top=0.4,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6/hip ridge 10.8m (2 tall stories, photo), cupola dome/spire to 17.4.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
