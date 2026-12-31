#!/usr/bin/env python3
"""Sewalt, Mathew Elmore, House (06000634), 121 E. Jefferson Ave., Lovington.
Evidence read/viewed: 1916-18 one-and-half-story adobe Craftsman house, concrete stucco olive-gray, rock foundation, steep side-gable composite-shingle roof, full-width front porch on battered square posts with false beams/knee brackets, shingle gable ends with multi-light windows, shed dormers, exposed rafters, three-window east bay, brick chimney, modern attached garage. Photos 2-3 viewed (front porch, side gable/dormer).
MATCH: Nearest 22.4m score 17.6 at 121 E Jefferson/Love corner; 13.6x18.3m footprint incl. garage; next candidate 35.5m smaller fragment rejected. Assumptive, flagged.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='06000634'; NAME='Sewalt, Mathew Elmore, House'; GERS='2c8c51b5-979e-4ec9-aeb3-8800dca609bd'
ANG=0; EAVE=3.6; TOTAL=7.2
WALL=[0.48, 0.5, 0.42, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='stucco'
ANCHOR=(-103.34839506666667,32.953142416666665)
FOOTPRINTS=[{"gersId": '2c8c51b5-979e-4ec9-aeb3-8800dca609bd', "version": 4, "outline": [[-103.3483931, 32.9532032], [-103.3484692, 32.9532023], [-103.3484663, 32.953038], [-103.3483232, 32.9530398], [-103.3483258, 32.953186], [-103.3483928, 32.9531852], [-103.3483931, 32.9532032]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000bba992124cd659c0a538fd8f027a4040736ac2514dd659c06a7c7088027a4040859098454dd659c031ec3026fd794040091c64ed4ad659c0a8644a35fd79404098d64bf84ad659c0a680b4ff017a40405c8a50114cd659c0ff83fef8017a4040bba992124cd659c0a538fd8f027a4040',-103.34839506666667,32.953142416666665)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-6.5,6.5,-5.5,6.6,0,3.6)
    s.roof_gable(-6.5,6.5,-5.5,6.6,3.6,6.0,axis='u',over=.3,gable='trim')
    s.walls(3.6,6.7,-10.8,-5.5,0,2.5)
    s.roof_shed_v(3.6,6.7,-10.8,-5.5,2.5,3.0,over=.2)
    # Stage 2: openings/features
    s.win(S(-6.5,-5.5,6.5,-5.5),.5,1.3,.15,2.7,'door')
    for t in (.18,.82): s.win(S(-6.5,-5.5,6.5,-5.5),t,1.2,1.1,2.7)
    for t in (.3,.55,.8): s.win(S(6.5,6.6,6.5,-5.5),t,1.1,1.1,2.7); s.win(S(-6.5,-5.5,-6.5,6.6),t,1.1,1.1,2.7)
    s.win(S(6.5,6.6,6.5,-5.5),.5,1.0,4.4,6.0); s.win(S(-6.5,-5.5,-6.5,6.6),.5,1.0,4.4,6.0)
    # Stage 3: materials/refinement
    s.dormer(0,-3.4,'S',4.15,w=3.8,h=1.25,depth=1.8)
    s.box(6.5,7.3,-1.8,1.8,0,2.9,mat='wall'); s.roof_hip(6.5,7.3,-1.8,1.8,2.9,3.7,.4,over=.2)
    s.chimney(3.8,2.5,5.3,7.3,.7)
    s.brackets(S(-6.5,-8.0,6.5,-8.0),3.0,n=9)
    # Stage 5 fix: full-width front porch on battered posts (was buried in garage slab); roof lowered
    s.box(-6.5,2.7,-8.2,-5.5,0,0.4,mat='wall')
    s.roof_shed_v(-6.7,2.7,-8.4,-5.4,3.0,3.65,over=.2)
    for u in (-6.0,-3.0,0.0,2.2):
        s.box(u-.3,u+.3,-8.25,-7.65,0.4,1.6,mat='trim'); s.box(u-.22,u+.22,-8.17,-7.73,1.6,3.05,mat='trim')
        s.box(u-.5,u+.5,-8.3,-7.6,2.7,3.05,mat='trim')
    s.box(-6.7,2.7,-8.35,-8.05,2.75,3.05,mat='trim')
    for t in (.25,.5,.75): s.win(S(7.3,1.8,7.3,-1.8),t,.85,1.1,2.7)
    s.band(-6.5,6.5,-5.5,6.6,0,0.55,mat='trim',off=.08)
    # Stage 6 fix: garage subordinated (above), knee brackets at scale, exposed rafters, gable shingles
    for u in (-6.0,-3.0,0.0,2.2):
        s.box(u-.55,u-.28,-8.3,-7.6,2.25,2.78,mat='trim'); s.box(u+.28,u+.55,-8.3,-7.6,2.25,2.78,mat='trim')
    s.brackets(S(-6.5,-5.55,6.5,-5.55),3.6,n=11); s.brackets(S(-6.5,6.65,6.5,6.65),3.6,n=11)
    for h in (4.15,4.75,5.35):
        s.box(-6.62,-6.38,-1.7,1.7,h,h+0.14,mat='trim'); s.box(6.38,6.62,-1.7,1.7,h,h+0.14,mat='trim')
    s.win(S(3.6,-10.8,6.7,-10.8),.5,2.2,0.1,2.2,mat='trim')
    for h in (0.7,1.3,1.9): s.box(3.9,6.4,-10.92,-10.72,h,h+0.08,mat='accent')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 7.2m from nomination form, photo proportion and Overture height 3.181837558746338; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
