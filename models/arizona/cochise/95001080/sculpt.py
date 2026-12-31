#!/usr/bin/env python3
"""St. Patrick's Roman Catholic Church (95001080), Oak Ave., on Higgins Hill, Bisbee.
Evidence: 1915-17 St Patrick's Gothic Revival: light tan brick terra-cotta trim, slate roof, 103ft narthex-to-apse, nave+aisles 44ft, transept 66ft, vault apex ~40ft, apse, buttresses, lancet/tracery stained glass, pinnacles/turreted corners, 3 large windows (front Assumption, transept ends), 10 clerestory +16 aisle windows (Section 7 + photo: twin turrets flanking tall front gable window, arched entry, steps).
MATCH: REJECTED nearest 62.2m2 at 21.3m (rectory/outbuilding scale); chose named 'Saint Patrick Church' 420.8m2 at 183.8m by name+size (103x44ft+transept), NRHP point offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.6m at -109.4deg, v depth 20.9m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001080"; NAME="St. Patrick's Roman Catholic Church"; GERS="6ad41023-b8ca-47dc-a219-f5b965c0f0a4"
ANG=-109.44; EAVE=9.5; TOTAL=14.5; W=32.6; D=20.9; OX=0.0
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.45, 0.55, 0.65, 1]; TEXTURE="brick"
ANCHOR=(-109.92123842,31.44324984)
FOOTPRINTS=[
 {'gersId': '6ad41023-b8ca-47dc-a219-f5b965c0f0a4', 'version': 2, 'outline': [[-109.921295, 31.4432491], [-109.9213642, 31.4430806], [-109.9212632, 31.4430503], [-109.921192, 31.4432235], [-109.921143, 31.4432089], [-109.9211141, 31.4432791], [-109.9211615, 31.4432933], [-109.9211472, 31.443328], [-109.9212458, 31.4433575], [-109.9212606, 31.4433216], [-109.9213221, 31.44334], [-109.9213524, 31.4432662], [-109.921295, 31.4432491]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f9bd4d7ff67a5bc03f7be4c578713f4022ad8ca1f77a5bc0f77deeba6d713f4088c0ecf9f57a5bc0a5fb94be6b713f408f554acff47a5bc09351651877713f401efcc401f47a5bc0cfcb722376713f409bd88d88f37a5bc0158035bd7a713f4065355d4ff47a5bc0320972ab7b713f4053b36213f47a5bc0ae669df17d713f40f3a4f1b0f57a5bc0b3ef8ae07f713f40f90505eff57a5bc0439c3d867d713f404025f8f0f67a5bc03602f1ba7e713f40d5850e70f77a5bc0156cc8e479713f40f9bd4d7ff67a5bc03f7be4c578713f40",-109.92123842,31.44324984)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.box(-3.2,3.2,-D2-2.6,D2+2.6,0,EAVE-1.2,mat='wall')  # transept
    s.roof_gable(-3.2,3.2,-D2-2.6,D2+2.6,EAVE-1.2,TOTAL-1.6,axis='v',over=0.3)
    # documented programme: 16 aisle lancets (8 per side, clear of transept) + 10 clerestory (5 per side)
    for seg in (F,Bk):
        for t in (0.07,0.16,0.25,0.34,0.66,0.75,0.84,0.93):
            s.win(seg,t,1.05,1.5,5.1,'gothic')
        for t in (0.1,0.2,0.3,0.7,0.85): s.win(seg,t,0.9,6.3,8.7,'gothic')
    s.win((( -3.2,D2+2.6),(3.2,D2+2.6)),0.5,2.7,3.0,8.4,'gothic')  # transept-end tracery window, on transept wall
    s.win(((3.2,-D2-2.6),(-3.2,-D2-2.6)),0.5,2.7,3.0,8.4,'gothic')
    # apse at the east (Rt) end with conical half-roof and lancets on its facets
    s.cyl(W2-0.3,0,3.6,0,EAVE-1.6,mat='wall',seg=12)
    s.cone(W2-0.3,0,3.95,EAVE-1.6,TOTAL-2.2,mat='roof',seg=12)
    s.win(((W2+2.6,-2.4),(W2+3.25,0)),0.5,0.85,2.2,5.6,'gothic')
    s.win(((W2+3.25,0),(W2+2.6,2.4)),0.5,0.85,2.2,5.6,'gothic')
    for v in (-D2+0.8,D2-0.8):  # turreted front corners with pinnacles
        s.cyl(-W2+0.4,v,1.35,0,EAVE+1.9,mat='wall',seg=8)
        s.cone(-W2+0.4,v,1.6,EAVE+1.9,TOTAL+1.6,mat='roof',seg=8)
        s.column(-W2+0.4,v,TOTAL+1.5,TOTAL+2.3,0.09,mat='trim')
    for u in (-3.2,3.2):
        for v in (-D2-2.6,D2+2.6):  # transept corner pinnacles
            s.cyl(u,v,0.55,0,EAVE-0.4,mat='wall',seg=8)
            s.cone(u,v,0.72,EAVE-0.4,EAVE+1.5,mat='roof',seg=8)
    s.win(Lf,0.5,3.8,3.4,10.2,'gothic')  # front Assumption window
    s.win(Lf,0.5,2.0,0.35,3.0,'door')
    s.steps(Lf,0.5,w=3.6,top=0.7,n=4)
    s.band(-W2,W2,-D2,D2,5.35,5.62,mat='trim',off=0.08)  # terra-cotta string course
    for u in (-13.5,-10,-6.5,6.5,10,13.5):  # stepped buttresses between aisle bays
        for sgn in (1,-1):
            s.box(u-0.42,u+0.42,min(sgn*D2,sgn*(D2+0.85)),max(sgn*D2,sgn*(D2+0.85)),0,3.6,mat='wall')
            s.box(u-0.34,u+0.34,min(sgn*D2,sgn*(D2+0.6)),max(sgn*D2,sgn*(D2+0.6)),3.6,6.9,mat='wall')
    s.box(-W2+0.32,-W2+0.48,-0.08,0.08,TOTAL-0.2,TOTAL+1.8,mat='accent')  # cross finial, vertical
    s.box(-W2+0.32,-W2+0.48,-0.55,0.55,TOTAL+1.05,TOTAL+1.25,mat='accent')  # cross finial, arm
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 14.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
