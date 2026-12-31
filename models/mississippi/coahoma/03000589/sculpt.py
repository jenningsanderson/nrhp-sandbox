#!/usr/bin/env python3
"""John Clark House (03000589), 211 Clark St., Clarksdale.
Evidence: 1859 two-story clapboard Greek Revival remodelled 1916 Colonial Revival, pressed-metal hip roof, denticulated frieze, three brick chimneys, brick piers, south three-bay porch with box columns/denticulated frieze/paneled balustrade and roof balustrade, centre double-leaf doors with sidelights/transom, 4/4 sash (four other first-floor bays, six second-floor with shutters), west facade centre pedimented bay with round vent and swan's-neck entrance.
MATCH: Nearest footprint, score 10.7, dist 29.3m, 257.7m2, 18.1x18.1m. Named Cutrer Mansion footprint 53.7m away (480.3m2) explicitly rejected: nomination says Clark House was moved to make room for Cutrer Mansion. Assumptive identity flagged.
Frame: u width 18.1m at 180deg, v depth 18.1m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="03000589"; NAME="John Clark House"; GERS="517f7e70-82c2-4ffc-b99f-6c0237c3c56f"
ANG=180; EAVE=7.1; TOTAL=9.8; W=18.1; D=18.1
WALL=[0.87, 0.85, 0.8, 1]; ROOF=[0.5, 0.52, 0.54, 1]; ACCENT=[0.9, 0.88, 0.83, 1]; TEXTURE="wood"
ANCHOR=(-90.57425433, 34.20679392)
FOOTPRINTS=[
 {
  "gersId": "517f7e70-82c2-4ffc-b99f-6c0237c3c56f",
  "version": 4,
  "outline": [
   [
    -90.5741265,
    34.2067315
   ],
   [
    -90.574159,
    34.20683
   ],
   [
    -90.574268,
    34.2068054
   ],
   [
    -90.5742871,
    34.2068632
   ],
   [
    -90.5743685,
    34.2068449
   ],
   [
    -90.5743169,
    34.2066885
   ],
   [
    -90.5741265,
    34.2067315
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001651137dbea456c0c9c6832d761a41400fed6305bfa456c074eaca67791a4140ebc891cec0a456c06fd16e99781a4140f140ae1ec1a456c07a5f4b7e7a1a414091d61874c2a456c0156cc8e4791a414091c2ab9bc1a456c0cafacdc4741a41401651137dbea456c0c9c6832d761a4140",-90.57425433,34.20679392)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,.8,mat='accent')
    s.walls(-W2+1,W2-1,-D2+1,D2-2.4,.8,EAVE)
    s.roof_hip(-W2+1,W2-1,-D2+1,D2-2.4,EAVE,TOTAL,4.6,over=.45)
    Lf=((-W2+1,-D2+1),(-W2+1,D2-2.4)); Rt=((W2-1,D2-2.4),(W2-1,-D2+1)); Bk=((W2-1,-D2+1),(-W2+1,-D2+1))
    Fm=((-W2+1,D2-2.4),(W2-1,D2-2.4))
    for t in (.14,.32,.68,.86): s.win(Fm,t,1.0,1.6,4.0)
    s.win(Fm,.5,1.6,.8,3.8,'door')
    for i in range(6): s.win(Fm,.1+i*.16,.95,4.9,6.9)
    for seg in (Lf,Rt):
        for t in (.22,.42,.62,.82):
            s.win(seg,t,.95,1.6,4.0); s.win(seg,t,.95,4.9,6.9)
    s.win(Rt,.5,.75,6.0,6.75,'disc')            # west pediment round vent (u+ = west)
    for t in (.25,.5,.75):
        s.win(Bk,t,.95,1.6,4.0); s.win(Bk,t,.95,4.9,6.9)
    s.box(-W2+1,W2-1,D2-2.4,D2,4.3,4.55,mat='trim')    # porch roof / balcony floor
    for i in range(5): s.column(-W2+1.7+i*(W-3.4)/4,D2-.35,.8,4.3,.17)
    s.rail(((-W2+1.3,D2-.3),(W2-1.3,D2-.3)),4.55,5.45,n=17)  # porch-roof balustrade
    for u in (-W2+1.3,W2-1.3): s.rail(((u,D2-2.3),(u,D2-.3)),4.55,5.45,n=5)
    s.box(-W2+1.3,-1.35,D2-.42,D2-.24,1.0,1.95,mat='trim')  # paneled lower balustrade, entry gap
    s.box(1.35,W2-1.3,D2-.42,D2-.24,1.0,1.95,mat='trim')
    s.brackets(Fm,4.3,n=17)                             # denticulated porch frieze
    s.brackets(Fm,6.75,n=17)                            # denticulated main frieze
    s.band(-W2+1,W2-1,-D2+1,D2-2.4,6.75,7.1,mat='trim',off=.08)
    for u,v in ((-5,-3),(0,2),(5,-3)): s.chimney(u,v,8.4,10.4,.65)
    s.steps(((-W2+1,D2),(W2-1,D2)),.5,w=2.6,top=.8,n=3)

    # West pedimented centre bay (u+ = west), round vent, swan's-neck-read entrance
    s.box(W2-1,W2-.08,-2.3,2.3,.8,7.1,mat='wall')
    s.roof_gable(W2-1,W2-.02,-2.65,2.65,7.1,8.35,axis='u',over=.15)
    s.win(((W2-.08,2.3),(W2-.08,-2.3)),.5,.78,7.35,8.05,'disc')
    s.win(((W2-.08,2.3),(W2-.08,-2.3)),.5,1.45,.8,3.65,'arch')
    s.box(W2-.08,W2+.08,-1.05,-.82,.8,3.9,mat='trim'); s.box(W2-.08,W2+.08,.82,1.05,.8,3.9,mat='trim')
    for u in (-4.6,4.6): s.dormer(u,D2-2.55,'N',6.85,w=1.25,h=1.35,depth=1.5)
    for t in (.14,.32,.68,.86):
        for d in (-.78,.78): s.box(-W2+1+(W-2)*t+d-.17,-W2+1+(W-2)*t+d+.17,D2-2.4,D2-2.32,4.9,6.9,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.1m/total 9.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
