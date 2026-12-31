#!/usr/bin/env python3
"""Casperson, W., House (Kirkwood Rd., St. Georges).
Evidence: five-bay, two-and-a-half story, brick house center hall, low two-story wing with attached modern garage, both gable roofed composition shingles; two dormers each slope, front segmental arches/pilasters 6/6, rear gable dormers bargeboards; two interior end chimneys and walls stuccoed; small stuccoed chimney in service wing; five-bay hipped roof wooden porch on four Tuscan columns + two half-round, plain moulded doorway with fanlight; windows 6/6 plain surround lugsills; two 6/6 in each gable end (Text p.33). Photos p.1 front stucco/porch, wing left; p.3 rear enclosed porch, wing right. Dist 206.6m is to NRHP polygon point; polygon-overlap 1.00 + name-sim 0.88.
MATCH: top candidate score 52.1 dist 206.6m area 211.9m2 name 'W. Casperson House' evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.88 'W. Casperson House'"]; anchor unverified.
Frame u at 18 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="82002355"; NAME='Casperson, W., House'; GERS="a31aed17-8e23-4b31-a810-e78b140e5279"
ANG=18; EAVE=6.0; TOTAL=9.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-75.67389868000001, 39.59041926)
FOOTPRINTS=[
 {'gersId': 'a31aed17-8e23-4b31-a810-e78b140e5279', 'version': 2, 'outline': [[-75.67376, 39.590427], [-75.6737867, 39.5904893], [-75.6741067, 39.5904077], [-75.67408, 39.5903453], [-75.67376, 39.590427]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000975643e21eeb52c073d6a71c93cb4340b43e40521feb52c0a811442795cb4340eda06d9024eb52c03e67c17a92cb4340d0b8702024eb52c0756c4e6f90cb4340975643e21eeb52c073d6a71c93cb4340",-75.67389868000001,39.59041926)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-0.5,11.6,-3.0,4.4,0,0.3,mat='trim'); s.box(-11.5,-0.5,-2.6,4.0,0,0.3,mat='trim'); s.box(-17.4,-11.5,-2.2,3.6,0,0.3,mat='trim')
    s.walls(-0.5,11.6,-3.0,4.4,0,6.0)  # five-bay main block (east)
    s.roof_gable(-0.5,11.6,-3.0,4.4,6.0,9.0,axis="u",over=0.35)
    s.walls(-11.5,-0.5,-2.6,4.0,0,4.9)  # low two-story service wing
    s.roof_gable(-11.5,-0.5,-2.6,4.0,4.9,7.3,axis="u",over=0.3)
    s.walls(-17.4,-11.5,-2.2,3.6,0,3.0)  # attached modern garage (west end of merged footprint)
    s.roof_gable(-17.4,-11.5,-2.2,3.6,3.0,4.6,axis="u",over=0.25)
    s.box(-0.5,11.6,-5.0,-3.0,0,0.35,mat='trim')  # front porch deck (outside footprint, labelled)
    s.roof_hip(-0.5,11.6,-5.0,-3.0,3.35,4.15,1.2,over=0.2)  # five-bay hipped porch roof

def openings(s):
    for u in (1.4,3.7,7.9,10.2): s.win(((u-0.5,-3.0),(u+0.5,-3.0)),0.5,0.95,0.9,2.9)
    s.win(((5.2,-3.0),(6.4,-3.0)),0.5,1.15,0.35,2.8,"door")  # fanlight doorway centre
    s.win(((5.35,-3.0),(6.25,-3.0)),0.5,0.85,2.85,3.35,"arch")
    for u in (1.4,3.7,5.8,7.9,10.2): s.win(((u-0.5,-3.0),(u+0.5,-3.0)),0.5,0.9,3.9,5.7)
    for u in (1.6,4.2,7.4,10.0): s.win(((u+0.5,4.4),(u-0.5,4.4)),0.5,0.9,1.0,2.9); s.win(((u+0.5,4.4),(u-0.5,4.4)),0.5,0.9,3.9,5.7)
    for v in (-0.8,2.2): s.win(((11.6,v-0.45),(11.6,v+0.45)),0.5,0.85,6.6,8.1)  # two attic windows gable end
    for u in (-9.8,-7.4,-5.0,-2.6): s.win(((u-0.45,-2.6),(u+0.45,-2.6)),0.5,0.85,1.0,2.7); s.win(((u-0.45,-2.6),(u+0.45,-2.6)),0.5,0.85,3.4,4.7)
    for u in (-9.8,-7.4,-5.0): s.win(((u+0.45,4.0),(u-0.45,4.0)),0.5,0.85,1.0,2.7)
    s.win(((-15.6,-2.2),(-13.2,-2.2)),0.5,2.2,0.2,2.5,"door")  # garage door, inferred

def refine(s):
    for u in (0.2,3.2,6.2,9.2,11.2): s.column(u,-4.8,0.35,3.35,0.16)  # Tuscan porch columns (4 + ends)
    s.dormer(3.2,-2.2,"S",6.15,w=1.15,h=1.35,depth=1.5); s.dormer(8.4,-2.2,"S",6.15,w=1.15,h=1.35,depth=1.5)  # front segmental dormers
    s.dormer(3.2,3.6,"N",6.15,w=1.1,h=1.35,depth=1.5); s.dormer(8.4,3.6,"N",6.15,w=1.1,h=1.35,depth=1.5)  # rear gable dormers
    s.chimney(0.4,0.7,7.6,9.4,0.85); s.chimney(10.8,0.7,7.6,9.4,0.85); s.chimney(-6.0,0.7,6.2,7.9,0.65)
    s.band(-0.5,11.6,-3.0,4.4,5.75,6.0,mat='trim',off=0.07)
    s.steps(((5.2,-5.0),(6.4,-5.0)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.0/ridge 9.0, wing eave 4.9/ridge 7.3, garage eave 3.0/ridge 4.6 from Photos pp.1,3; Overture height 4.62 m below main ridge, not used as total. Total 9.4 = chimney cap.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
