#!/usr/bin/env python3
"""Lovett's by Lafayette Brook (82001676), S of Franconia on Profile Rd., Franconia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Two connected Greek Revival cape structures attached at gable ends, north set back 12ft; south 38x29ft five-bay east facade central door sidelights/transom 8/8 sash, shed dormers both pitches (1927), enclosed one-story south porch, small entry porch; north 45x30ft central chimney, two entrances and five 8/8 windows, shed dormers, rear dining/kitchen/sunporch additions. Photo 1 viewed.
MATCH: Chosen b502958f v2 score38.6 dist1.4m area404.2 name Lovetts Inn. Rejected small ML cottage/barn fragments 24-35m. Identity: confident: name Lovetts Inn, score38.6 dist1.4m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 158.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="82001676"; NAME="Lovett's by Lafayette Brook"; GERS="b502958f-1083-460c-adf9-d82a7cff9bde"
ANG=158.0; EAVE=3.3; TOTAL=6.0
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.22, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7231501625, 44.204689975)
FOOTPRINTS=[
 {'gersId': 'b502958f-1083-460c-adf9-d82a7cff9bde', 'version': 2, 'outline': [[-71.7231115, 44.2047205], [-71.7231903, 44.2048195], [-71.7233841, 44.2047402], [-71.7232929, 44.2046258], [-71.7231475, 44.2046853], [-71.723058, 44.2045728], [-71.7229576, 44.2046139], [-71.7230594, 44.2047418], [-71.7231115, 44.2047205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000023f7747547ee51c00f290648341a464034d2f7bf48ee51c0a20a7f86371a464092fcd2ec4bee51c0989647ed341a464075bb4d6e4aee51c07c759f2d311a4640c9ab730c48ee51c069bcbe20331a46401dc70f9546ee51c059d306712f1a46404219f4ef44ee51c04c67ccc9301a46402f04ef9a46ee51c0e58fb3fa341a464023f7747547ee51c00f290648341a4640",-71.7231501625,44.204689975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14,-2.4,-4.4,4.4,0,3.3); s.roof_gable(-14,-2.4,-4.4,4.4,3.3,6.0,axis='u',over=.35)
    s.walls(-1,12.7, -0.7,8.4,0,3.3); s.roof_gable(-1,12.7,-0.7,8.4,3.3,6.0,axis='u',over=.35)
    s.walls(0,6.2,8.4,12.2,0,2.9); s.roof_shed_v(0,6.2,8.4,12.2,3.55,2.95)  # rear dining addition
    s.walls(6.2,11,8.4,11.6,0,2.65,mat='trim'); s.roof_shed_v(6.2,11,8.4,11.6,3.25,2.75)  # kitchen/sunporch, lower + glazed
    s.walls(-16.6,-14,-3.6,3.6,0,2.7); s.roof_gable(-16.6,-14,-3.6,3.6,2.7,3.9,axis='u',over=.25)
    s.chimney(-13,0,4.8,6.7,.85,mat='accent'); s.chimney(5.8,3.85,4.8,6.8,.9,mat='accent')

    for u in (-11.8,-9.6,-5.2,-3.4): s.win(((-14,-4.4),(-2.4,-4.4)),(u+14)/11.6,.95,1.0,2.7)
    s.win(((-14,-4.4),(-2.4,-4.4)),.5,1.15,.15,2.6,'door')
    for u in (1.2,3.6,8.2,10.8): s.win(((-1,-0.7),(12.7,-0.7)),(u+1)/13.7,.95,1.0,2.7)
    for u in (5.9,12.0): s.win(((-1,-0.7),(12.7,-0.7)),(u+1)/13.7,1.05,.15,2.55,'door')
    def shed_dormer(u,v,sgn,w=2.6):  # documented SHED dormer: wide, low front, single sloping roof into main pitch
     v1=v+sgn*1.9; lo,hi=min(v,v1),max(v,v1)
     s.walls(u-w/2,u+w/2,lo,hi,3.35,4.55,sides="EW"+("S" if sgn>0 else "N"))
     s.roof_shed_v(u-w/2,u+w/2,lo,hi,4.55 if sgn>0 else 5.15,5.15 if sgn>0 else 4.55,over=.14)
     for du in (-w/4,w/4): s.win(((u-w/2,v),(u+w/2,v)),(du+w/2)/w,.8,3.6,4.4)
    for u in (-11,-8.2,-5.4): shed_dormer(u,-4.05,1)
    for u in (1.8,5.0,8.2,11.0): shed_dormer(u,-0.35,1,w=2.3)
    for u in (-11,-8.2,-5.4): shed_dormer(u,4.05,-1)  # south cape shed dormers on both pitches
    for u in (2.5,6.0,9.5): shed_dormer(u,8.05,-1,w=2.3)
    for t in (.25,.5,.75): s.win(((-16.6,-3.6),(-16.6,3.6)),t,1.2,.9,2.4)
    for u in (1.6,3.4,5.2): s.win(((0,12.2),(6.2,12.2)),u/6.2,1.05,.85,2.45)  # dining rear windows, regular
    for u in (7.1,8.6,10.1): s.win(((6.2,11.6),(11,11.6)),(u-6.2)/4.8,1.25,.55,2.35)  # sunporch glazing
    s.win(((11,8.4),(11,11.6)),.5,1.1,.6,2.35); s.win(((0,8.4),(0,12.2)),.5,1.0,.85,2.45)

    s.box(-9.2,-7.2,-5.5,-4.35,2.55,2.8,mat='trim')
    for u in (-9.0,-7.4): s.column(u,-5.35,0,2.55,.09)
    s.steps(((-14,-4.4),(-2.4,-4.4)),.5,w=1.8,top=.35,n=2)
    for u in (-11.8,-9.6,-5.2,-3.4,1.2,3.6,8.2,10.8):
     v=-4.48 if u<0 else -0.78; s.box(u-.72,u-.55,v-.05,v+.05,.95,2.75,mat='accent'); s.box(u+.55,u+.72,v-.05,v+.05,.95,2.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.0m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
