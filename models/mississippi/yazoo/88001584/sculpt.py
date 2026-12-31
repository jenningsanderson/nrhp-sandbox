#!/usr/bin/env python3
"""Home Place (88001584), 2 mi. E of MS 433, S side of Midway to Ebeneezer Rd., Benton.
Evidence: 1858-59 1.5-story frame Greek Revival plantation house, weatherboard, asphalt gable roof, outside-end brick chimneys, three front gabled dormers, undercut full-width gallery on molded box columns with entablature, five-bay northwesterly facade, enclosed dog-trot centre bay with double-leaf glazed doors/transom/sidelights, 6/6 sash with shutters, rear shed porch enclosed, L-shaped rear wing/side porch east, side gabled addition west.
MATCH: Polygon-overlap candidate, dist 68.4m, 519.6m2, 36.8x22.8m 25-point outline; consistent with house plus gallery/additions merged. Assumptive identity and merged footprint flagged.
Frame: u width 36.8m at 45deg, v depth 22.8m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="88001584"; NAME="Home Place"; GERS="767644cd-1e18-494c-8dcc-095757bb3ce6"
ANG=45; EAVE=4.9; TOTAL=8.4; W=36.8; D=22.8
WALL=[0.87, 0.85, 0.79, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-90.16066, 32.8834915)
FOOTPRINTS=[
 {
  "gersId": "767644cd-1e18-494c-8dcc-095757bb3ce6",
  "version": 4,
  "outline": [
   [
    -90.160644,
    32.8835712
   ],
   [
    -90.1606069,
    32.8834852
   ],
   [
    -90.1607097,
    32.8836068
   ],
   [
    -90.1607544,
    32.8835932
   ],
   [
    -90.160847,
    32.883538
   ],
   [
    -90.1608261,
    32.8834897
   ],
   [
    -90.1608888,
    32.8834523
   ],
   [
    -90.160823,
    32.8833744
   ],
   [
    -90.1607651,
    32.8834089
   ],
   [
    -90.1607448,
    32.883385
   ],
   [
    -90.1606872,
    32.8834193
   ],
   [
    -90.1607034,
    32.8834569
   ],
   [
    -90.1606715,
    32.883476
   ],
   [
    -90.1606371,
    32.8834352
   ],
   [
    -90.1605709,
    32.8834553
   ],
   [
    -90.1605517,
    32.8834325
   ],
   [
    -90.1604839,
    32.8834729
   ],
   [
    -90.1605262,
    32.8835229
   ],
   [
    -90.1605463,
    32.8835168
   ],
   [
    -90.1605937,
    32.8834886
   ],
   [
    -90.1606151,
    32.8835139
   ],
   [
    -90.160554,
    32.8835325
   ],
   [
    -90.1605186,
    32.8835536
   ],
   [
    -90.1605705,
    32.883615
   ],
   [
    -90.160644,
    32.8835712
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000001d93c5fd478a56c0ffd76fdc18714040c4c02962478a56c00140040b1671404099695611498a56c0f94212071a7140400aacd2cc498a56c0e77bfc9419714040392a37514b8a56c0fa62efc517714040f7f58df94a8a56c02aedc33016714040bb9289004c8a56c0ba0908f714714040745c8dec4a8a56c0d30f8f6912714040a5b5b3f9498a56c0673ff78a1371404022c08ea4498a56c073637ac212714040b138f7b2488a56c0de1335e213714040c9d6e9f6488a56c078769e1d157140408e791d71488a56c08466d7bd157140408ec1d4e0478a56c04f119667147140401d0c2bcb468a56c02b7d3210157140404d34a37a468a56c09cdcef50147140403682435e458a56c07e33d6a315714040adc9ae0f468a56c030624447177140409afffc63468a56c0b9bb181417714040655ccc2a478a56c0c5b18927167140409a6f8e84478a56c0dc07c5fb167140407dcf4884468a56c0003acc97177140409559ceef458a56c0ac21cc4818714040f48c7dc9468a56c0a5a0db4b1a7140401d93c5fd478a56c0ffd76fdc18714040",-90.16066,32.8834915)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10,10,-5,4.6,0,EAVE)
    s.roof_gable(-10,10,-5,4.6,EAVE,TOTAL,axis='u',over=.45)
    s.walls(10,16,-6,2,0,4.4)                   # east L wing
    s.roof_gable(10,16,-6,2,4.25,6.55,axis='v',over=.35)  # east L wing, lower than main
    s.walls(-16,-10,-4,3,0,4.4)                 # west side addition
    s.roof_gable(-16,-10,-4,3,4.25,6.55,axis='v',over=.35)  # west addition, lower than main
    s.walls(-8,8,-8.5,-5,0,3.8)                 # enclosed rear shed porch
    s.roof_shed_v(-8,8,-8.5,-5,3.3,4.4,over=.25)
    Fm=((-10,4.6),(10,4.6))
    for t in (.12,.3,.7,.88): s.win(Fm,t,1.1,1.3,3.9)
    s.win(Fm,.5,1.8,0,3.6,'door')
    for seg in (((-16,-4),(-16,3)),((16,2),(16,-6))):
        for t in (.35,.7): s.win(seg,t,.95,1.3,3.7)
    for t in (.25,.5,.75): s.win(((-10,-5),(10,-5)),t,1.0,1.3,3.8)
    s.roof_shed_v(-10,10,4.6,7.65,5.05,4.32,over=.1)  # undercut gallery roof, pitched under main slope
    s.box(-10,10,7.2,7.65,4.02,4.32,mat='trim')       # gallery entablature
    for i in range(7):                                   # molded box columns
        u=-9.4+i*3.13
        s.box(u-.21,u+.21,6.92,7.34,0,4.02,mat='trim')
        s.box(u-.3,u+.3,6.86,7.4,3.62,4.02,mat='trim')
    for u in (-5.5,0,5.5): s.dormer(u,5.35,'N',5.55,w=1.35,h=1.55,depth=1.7)
    for t in (.12,.3,.7,.88):
        for d in (-.82,.82): s.box(-10+20*t+d-.17,-10+20*t+d+.17,4.6,4.68,1.3,3.9,mat='accent')  # shutters
    for d in (-1.3,1.3): s.win(Fm,.5+d/20,.45,.35,3.55)  # dog-trot sidelights
    s.win(Fm,.5,2.15,3.6,4.05)                           # transom
    for u in (-10.4,10.4): s.chimney(u,-.2,5.4,8.9,.85)
    s.steps(((-10,7.4),(10,7.4)),.5,w=2.8,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 8.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
