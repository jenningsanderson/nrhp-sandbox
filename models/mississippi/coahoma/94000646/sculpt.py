#!/usr/bin/env python3
"""New Alcazar Hotel (94000646), 127 Third St., Clarksdale.
Evidence: 1914-15 four-story eleven-bay reinforced-concrete/brick-veneer hotel, Colonial/Classical Revival, U-plan with two-story lobby/mezzanine filling centre, flat roof/parapet, hip/flat lobby roof, south front on Third St, east side seven bays on Yazoo Ave, terra-cotta cornice/frieze, herringbone brick panels, tripartite windows, storefront level with terra-cotta Greek-fret cornice, centre recessed alcove entrance south.
MATCH: Score 50.6, dist 8.5m, 1353.4m2, named 'New Alcazar Hotel', Overture floors=4; rectangle outline includes U courtyard/lobby, U massing modelled within it.
Frame: u width 43.3m at -162deg, v depth 31.4m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="94000646"; NAME="New Alcazar Hotel"; GERS="cd56912c-01ad-408f-a2ed-acebc8f5fc5e"
ANG=-162; EAVE=15.2; TOTAL=16.0; W=43.3; D=31.4
WALL=[0.6, 0.38, 0.28, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-90.57374658, 34.20166752)
FOOTPRINTS=[
 {
  "gersId": "cd56912c-01ad-408f-a2ed-acebc8f5fc5e",
  "version": 2,
  "outline": [
   [
    -90.5734766,
    34.2015788
   ],
   [
    -90.5735593,
    34.2018512
   ],
   [
    -90.5740165,
    34.2017562
   ],
   [
    -90.5739339,
    34.2014839
   ],
   [
    -90.5734766,
    34.2015788
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005d8132d7b3a456c091c88855cd19414044f41032b5a456c045549742d619414052b7b3afbca456c0f361ac25d319414035a44055bba456c0d4957439ca1941405d8132d7b3a456c091c88855cd194140",-90.57374658,34.20166752)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,D2-10,D2,0,EAVE)             # south front bar
    s.box(-W2,W2,D2-10,D2,EAVE,TOTAL,mat='wall')
    for u0,u1 in ((-W2,-W2+10),(W2-10,W2)):      # U legs
        s.walls(u0,u1,-D2,D2-10,0,EAVE)
        s.box(u0,u1,-D2,D2-10,EAVE,TOTAL,mat='wall')
    s.walls(-W2+10,W2-10,-D2+2,D2-10,0,7.6)     # two-story lobby fill
    s.roof_hip(-W2+10,W2-10,-D2+2,D2-10,7.6,9.6,5.0,over=.3)
    for i in range(11):                                  # tripartite windows, eleven-bay front
        t=.055+i*.089
        for h0,h1 in ((4.6,7.0),(8.2,10.6),(11.8,14.2)):
            s.win(F,t,1.05,h0,h1,mat='roof')
            for dt in (-.031,.031): s.win(F,t+dt,.58,h0,h1,mat='roof')
            s.box(-W2+W*t-1.55,-W2+W*t+1.55,D2,D2+.15,h1,h1+.26,mat='accent')  # terra-cotta surround/lintel
        s.box(-W2+W*t-1.3,-W2+W*t+1.3,D2,D2+.1,7.35,7.95,mat='accent')  # herringbone panel read
        s.box(-W2+W*t-1.3,-W2+W*t+1.3,D2,D2+.1,10.95,11.55,mat='accent')
    for t in (.1,.24,.38,.62,.76,.9): s.win(F,t,2.6,.2,3.7)
    s.win(F,.5,2.2,0,3.9,'door')
    for seg in (Lf,Rt):
        for t in (.14,.28,.42,.56,.7,.84,.95):
            for h0,h1 in ((4.6,7.0),(8.2,10.6),(11.8,14.2)):
                s.win(seg,t,1.5,h0,h1)
    for t in (.2,.4,.6,.8):
        for h0,h1 in ((4.6,7.0),(8.2,10.6),(11.8,14.2)):
            s.win(Bk,t,1.5,h0,h1)
    s.band(-W2,W2,-D2,D2,14.35,15.2,mat='accent',off=.14)  # terra-cotta cornice/frieze
    s.brackets(F,14.35,n=33)
    s.box(-W2,W2,D2,D2+.22,3.95,4.55,mat='accent')  # Greek-fret storefront cornice band
    s.brackets(F,3.95,n=33)
    # Recessed centre alcove: frame cheeks at the wall plane, door set back
    s.box(-2.9,-2.45,D2,D2+.85,0,4.55,mat='accent'); s.box(2.45,2.9,D2,D2+.85,0,4.55,mat='accent')
    s.box(-2.9,2.9,D2,D2+.85,4.1,4.55,mat='accent')
    s.win(F,.5,2.3,0,3.95,'door')
    s.box(-3.4,3.4,D2+.7,D2+1.15,0,.28,mat='trim')      # entrance step
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.2m/total 16.0m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
