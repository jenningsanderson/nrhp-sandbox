#!/usr/bin/env python3
"""Gov. Edmund F. Noel House (99001360), 315 North St., Lexington.
Evidence: Two-story wood-frame Queen Anne modified Neo-Classical facing west, irregular massing, hipped/gabled cementitious-slate roof, five-bay facade, two-story hip-roof porch centre/left with massive Ionic columns, Chippendale balcony and porte-cochere, projecting gabled ell right/south with tripartite windows and circular gable light, 6/1 sash with shutters, novelty-board siding, rear ells/additions, north gabled section with decorative shingles and circular vent.
MATCH: Nearest footprint, score 25.6, dist 14.4m, 219.0m2, 17.4x16.8m; assumptive flagged, footprint may exclude some porch/addition area.
Frame: u width 16.8m at 90deg, v depth 17.4m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="99001360"; NAME="Gov. Edmund F. Noel House"; GERS="eebf3e93-28b9-4bb2-b334-a7f7ff14f464"
ANG=90; EAVE=7.2; TOTAL=10.4; W=16.8; D=17.4
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.5, 0.5, 0.52, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-90.05025485, 33.11583387)
FOOTPRINTS=[
 {
  "gersId": "eebf3e93-28b9-4bb2-b334-a7f7ff14f464",
  "version": 4,
  "outline": [
   [
    -90.0502075,
    33.1159204
   ],
   [
    -90.050351,
    33.1159228
   ],
   [
    -90.0503535,
    33.1158207
   ],
   [
    -90.050285,
    33.1158195
   ],
   [
    -90.0502863,
    33.1157656
   ],
   [
    -90.0501737,
    33.1157637
   ],
   [
    -90.0501721,
    33.1158288
   ],
   [
    -90.0502097,
    33.1158295
   ],
   [
    -90.0502075,
    33.1159204
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e4a08499368356c03978cb7ad68e40408a9466f3388356c02d6eed8ed68e40404eefe2fd388356c094597336d38e4040ae9e93de378356c09a5e622cd38e4040f57b07e4378356c03c003d68d18e4040a327c00b368356c030c84c58d18e4040fc2a0a05368356c0acf7657ad38e404049dcbea2368356c0bd344580d38e4040e4a08499368356c03978cb7ad68e4040",-90.05025485,33.11583387)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2-2,-D2+2,D2-2.4,0,EAVE)
    s.roof_hip(-W2,W2-2,-D2+2,D2-2.4,EAVE,9.8,4.0,over=.4)
    s.walls(-W2,-W2+6.5,-D2+1,D2-1,0,6.6)       # south gabled ell (u- = south)
    s.roof_gable(-W2,-W2+6.5,-D2+1,D2-1,6.6,TOTAL,axis='v',over=.35)
    s.walls(W2-6,W2,-D2,D2-4,0,6.4)             # north gabled section
    s.roof_gable(W2-6,W2,-D2,D2-4,6.4,9.6,axis='u',over=.35)
    Lf=((-W2,-D2+1),(-W2,D2-1)); Rt=((W2,D2-4),(W2,-D2)); Bk=((W2-2,-D2+2),(-W2,-D2+2))
    Fm=((-W2,D2-1),(W2,D2-2.4))
    for t in (.14,.34,.62,.86):
        s.win(Fm,t,1.0,1.3,3.5); s.win(Fm,t,1.0,4.5,6.7)
    s.win(Fm,.48,1.5,0,3.1,'door')
    s.win(((-W2,D2-1),(-W2+6.5,D2-1)),.5,2.2,1.3,3.6)
    s.win(((-W2,D2-1),(-W2+6.5,D2-1)),.5,.8,7.6,8.4,'disc')
    for seg in (Lf,Rt):
        for t in (.3,.6,.85):
            s.win(seg,t,.95,1.3,3.5); s.win(seg,t,.95,4.5,6.7)
    for t in (.3,.6,.85):
        s.win(Bk,t,.95,1.3,3.5); s.win(Bk,t,.95,4.5,6.7)
    s.box(-1,W2,D2-2.4,D2,0,.4,mat='trim')              # porch floor inside footprint
    s.box(-1,W2,D2-2.4,D2,3.55,3.78,mat='trim')         # upper porch floor
    s.roof_hip(-1,W2,D2-2.4,D2+.25,6.85,7.85,1.6,over=.15)  # two-story hip-roof porch
    for u in (-.6,2.5,5.5,W2-.4):                       # massive Ionic columns
        s.column(u,D2-.38,.4,3.55,.26); s.column(u,D2-.38,3.78,6.85,.24)
        s.box(u-.38,u+.38,D2-.76,D2,3.2,3.55,mat='trim')
        s.box(u-.38,u+.38,D2-.76,D2,6.5,6.85,mat='trim')
    s.rail(((-.8,D2-.3),(W2-.2,D2-.3)),3.78,4.72,n=19)  # Chippendale balcony read, dense balusters
    s.box(-.8,W2-.2,D2-.38,D2-.22,4.18,4.32,mat='trim')  # Chippendale mid-rail
    s.rail(((-.8,D2-.3),(1.2,D2-.3)),.4,1.32,n=5)
    s.rail(((3.4,D2-.3),(W2-.2,D2-.3)),.4,1.32,n=9)
    s.roof_hip(W2-4,W2+2.5,D2-1,D2+2.6,3.45,4.65,1.5,over=.18)  # porte-cochere hip roof
    s.box(W2-4,W2+2.5,D2-1,D2+2.6,3.22,3.45,mat='trim')
    for u,v in ((W2+2.2,D2-.7),(W2+2.2,D2+2.3)): s.column(u,v,0,3.22,.2)
    for t in (.14,.34,.62,.86):                          # shutters, five-bay facade
        for d in (-.8,.8):
            u=-W2+(2*W2)*t+d
            if -1 < u < W2: s.box(u-.17,u+.17,D2-2.45,D2-2.37,1.3,3.5,mat='accent')
    s.band(-W2,W2-2,-D2+2,D2-2.4,3.62,3.85,mat='trim',off=.06)  # novelty-board floor band
    s.chimney(0,-2,8.4,10.6,.65); s.chimney(-5,0,8.6,10.8,.65)
    s.steps(Fm,.48,w=2.2,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
