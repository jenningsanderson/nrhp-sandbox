#!/usr/bin/env python3
"""Bobo Senior High School Building (08000196), 131 School St., Clarksdale.
Evidence: 1929/1930 large three-story brick Gothic Revival school, U-shaped footprint, primary facade east on north-south axis, north wing larger (cafeteria/gym), south wing classrooms/theater, courtyard enclosed by two-story rounded-arch arcade, three east pavilions, limestone first floor, red brick upper floors, flat roof/parapet except shallow gable over gym, centre decorated bay with segmented-arch entrance, book cartouche, stepped pediment, paired/triple three-pane metal windows, concrete lintels/bands.
MATCH: Corrected match: 1564.7m2 U-notched outline 54.1m N, 53.6x37.1m. Top-score small houses (140-215m2, 10-32m) explicitly rejected: cannot be the large U-shaped three-story school. 748.8m2 building W rejected as newer school/other wing. Assumptive identity flagged.
Frame: u width 53.6m at -72deg, v depth 37.1m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="08000196"; NAME="Bobo Senior High School Building"; GERS="b5aa0871-8efe-4bb4-9f27-bf928c4bef89"
ANG=-72; EAVE=11.6; TOTAL=13.2; W=53.6; D=37.1
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.82, 0.79, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-90.57864604, 34.20002367)
FOOTPRINTS=[
 {
  "gersId": "b5aa0871-8efe-4bb4-9f27-bf928c4bef89",
  "version": 1,
  "outline": [
   [
    -90.5783633,
    34.1998795
   ],
   [
    -90.5785076,
    34.2003422
   ],
   [
    -90.5789003,
    34.2002585
   ],
   [
    -90.5788242,
    34.2000146
   ],
   [
    -90.5785385,
    34.2000756
   ],
   [
    -90.5784968,
    34.199942
   ],
   [
    -90.5787821,
    34.1998812
   ],
   [
    -90.5787555,
    34.1997958
   ],
   [
    -90.5783633,
    34.1998795
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003aad80e703a556c007d2c5a695194140329fbd4406a556c01d812ed0a41941404109d8b30ca556c07d1f0e12a21941408948a8740ba556c07cdc12149a194140853e58c606a556c0215dc7139c194140cd35711706a556c0658c0fb397194140a7c013c40aa556c0e98a08b595194140543882540aa556c06770a5e8921941403aad80e703a556c007d2c5a695194140",-90.57864604,34.20002367)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,D2-11,D2,0,EAVE)             # east classroom bar (front)
    s.box(-W2,W2,D2-11,D2,EAVE,12.2,mat='wall')
    s.walls(W2-13,W2,-D2,D2-11,0,10.8)          # north gym/cafeteria wing (u+ = north)
    s.roof_gable(W2-13,W2,-D2,D2-11,10.8,TOTAL,axis='v',over=.35)
    s.walls(-W2,-W2+11,-D2+4,D2-11,0,EAVE)      # south wing
    s.box(-W2,-W2+11,-D2+4,D2-11,EAVE,12.2,mat='wall')
    s.seg((-W2+11,-D2+4),(W2-13,-D2+4),0,7.6,mat='wall')  # courtyard arcade wall
    for i in range(11):                                 # paired metal windows per east bay
        t=.06+i*.088
        if abs(t-.5)>.05:
            for dt in (-.016,.016):
                s.win(F,t+dt,1.05,1.05,3.6,mat='roof'); s.win(F,t+dt,1.05,4.6,7.4,mat='roof'); s.win(F,t+dt,1.05,8.4,11.05,mat='roof')
            for h in (3.6,7.4,11.05): s.box(-W2+W*t-1.35,-W2+W*t+1.35,D2,D2+.13,h,h+.24,mat='trim')  # concrete lintels
    s.win(F,.5,2.4,0,3.9,'arch',mat='roof')
    for seg in (((W2-13,-D2),(W2,-D2)),((-W2,-D2+4),(-W2+11,-D2+4))):
        for t in (.25,.5,.75):
            s.win(seg,t,1.5,1.2,3.6,mat='roof'); s.win(seg,t,1.5,5.0,7.6,mat='roof'); s.win(seg,t,1.5,8.6,10.9,mat='roof')
    for t in (.25,.5,.75):
        s.win(((W2,D2-11),(W2,-D2)),t,1.4,1.2,3.6)
        s.win(((-W2,-D2+4),(-W2,D2-11)),t,1.4,1.2,3.6)
    s.band(-W2,W2,D2-11,D2,0,3.9,mat='trim',off=.055)  # limestone first floor, windows read over it
    s.box(-3.4,3.4,D2,D2+1.0,0,12.6,mat='wall') # centre pavilion
    s.box(-2.2,2.2,D2+1.0,D2+1.25,12.6,13.05,mat='trim')
    s.box(-1.0,1.0,D2+1.0,D2+1.3,13.05,13.45,mat='trim')  # stepped pediment
    s.box(-1.15,1.15,D2+1.0,D2+1.22,8.9,11.1,mat='trim')  # book cartouche panel
    s.win(((-3.4,D2+1.22),(3.4,D2+1.22)),.5,1.0,9.3,10.7,'disc')
    s.box(-1.55,1.55,D2+1.0,D2+1.2,3.9,4.35,mat='trim')   # segmented-arch entrance surround
    s.win((( -3.4,D2+1.0),(3.4,D2+1.0)),.5,2.2,0,3.9,'arch')
    s.win(((-3.4,D2+1.0),(3.4,D2+1.0)),.5,1.5,5.0,8.6,'gothic')
    for u in (-W2+4,W2-4):                              # end pavilions with their own paired windows
        s.box(u-3,u+3,D2,D2+.8,0,12.3,mat='wall')
        s.box(u-3.25,u+3.25,D2,D2+.95,12.3,12.65,mat='trim')
        for dt in (-1.15,1.15):
            seg=((u-3,D2+.8),(u+3,D2+.8)); tt=.5+dt/6
            s.win(seg,tt,1.05,1.05,3.6,mat='roof'); s.win(seg,tt,1.05,4.6,7.4,mat='roof'); s.win(seg,tt,1.05,8.4,11.05,mat='roof')
    for i in range(7):                          # courtyard arcade arches
        s.win(((-W2+11,-D2+4),(W2-13,-D2+4)),.08+i*.14,1.8,.2,3.4,'arch')
        s.win(((-W2+11,-D2+4),(W2-13,-D2+4)),.08+i*.14,1.8,4.2,7.2,'arch')
    s.band(-W2,W2,D2-11,D2,11.25,11.6,mat='trim',off=.09)
    s.steps(F,.5,w=3.6,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.6m/total 13.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
