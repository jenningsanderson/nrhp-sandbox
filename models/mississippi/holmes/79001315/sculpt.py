#!/usr/bin/env python3
"""Tye House (79001315), 2440 N. 1st St., Pickens.
Evidence: Two-story multi-gable frame residence, three-bay south facade, one-story hip-roof veranda on Tuscan columns wrapping facade and east elevation, shed porch north to flanking gable ell, projecting first-floor window bays on facade and east with paneled bases and bracketed cornices, art-glass sidelights/transom; photos show picturesque Queen Anne/Gothic-influenced weatherboard house with bay windows.
MATCH: Nearest footprint 47.9m ESE, 272.8m2, 25.1x14.3m E-W; top-score candidates omitted it. 239.1m2 footprint 56.4m S and 428.9m2 72.6m N rejected as less consistent in size/position. Assumptive identity flagged (score below threshold, rural point offset).
Frame: u width 25.1m at 180deg, v depth 14.3m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="79001315"; NAME="Tye House"; GERS="79685cc5-bc57-4d97-ae19-6d902cb14eb6"
ANG=180; EAVE=6.9; TOTAL=10.6; W=25.1; D=14.3
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.3, 0.36, 0.34, 1]; TEXTURE="wood"
ANCHOR=(-89.97778227, 32.88725418)
FOOTPRINTS=[
 {
  "gersId": "79685cc5-bc57-4d97-ae19-6d902cb14eb6",
  "version": 4,
  "outline": [
   [
    -89.9777639,
    32.8873166
   ],
   [
    -89.9779022,
    32.8873386
   ],
   [
    -89.9779306,
    32.8872125
   ],
   [
    -89.9776665,
    32.8871704
   ],
   [
    -89.9776523,
    32.8872335
   ],
   [
    -89.9777781,
    32.8872535
   ],
   [
    -89.9777639,
    32.8873166
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000676d09af937e56c05519219793714040efeb1bf3957e56c03dbdad4f947140407d303a6a967e56c01b0de02d9071404044f98216927e56c058fdb6cc8e714040fdd6f3da917e56c0333509de90714040ae8f98ea937e56c07ae1ce8591714040676d09af937e56c05519219793714040",-89.97778227,32.88725418)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+2,W2-3,-D2+2.4,D2-1,0,EAVE)
    s.roof_hip(-W2+2,W2-3,-D2+2.4,D2-1,EAVE,9.6,4.5,over=.4)
    s.walls(W2-8,W2-1,-D2+1,D2-3.5,0,6.2)      # east gable ell
    s.roof_gable(W2-8,W2-1,-D2+1,D2-3.5,6.2,TOTAL,axis='v',over=.35)
    s.walls(-W2,-W2+6,-D2+2,D2-4,0,5.8)        # west gable wing
    s.roof_gable(-W2,-W2+6,-D2+2,D2-4,5.8,9.4,axis='v',over=.35)
    Lf=((-W2,-D2+2),(-W2,D2-4)); Rt=((W2,D2-3.5),(W2,-D2+1)); Bk=((W2-3,-D2+2.4),(-W2+2,-D2+2.4))
    Fm=((-W2+2,D2-1),(W2-3,D2-1))
    for t in (.18,.5,.82):
        s.win(Fm,t,1.0,4.3,6.4)
    s.win(Fm,.5,1.4,0,2.9,'door')
    for t in (.18,.82): s.win(Fm,t,1.5,1.1,3.3)
    for seg in (Lf,Rt):
        for t in (.3,.55,.8):
            s.win(seg,t,.95,1.2,3.2); s.win(seg,t,.95,4.3,6.3)
    for t in (.25,.5,.75):
        s.win(Bk,t,.95,1.2,3.2); s.win(Bk,t,.95,4.3,6.3)
    s.box(-W2+1,W2,D2-1,D2,0,.32,mat='trim')          # veranda floor inside footprint
    s.roof_shed_v(-W2+1,W2,D2-1.15,D2+.15,3.75,3.35,over=.08)  # veranda roof, facade
    s.roof_shed_u(W2-1.15,W2+.15,-D2+2,D2,3.75,3.35,over=.08)   # veranda roof, east wrap
    for u in range(-10,13,3): s.column(u,D2-.3,0,3.35,.17)      # Tuscan columns at photo scale
    for v in (-3,0,3): s.column(W2-.3,v,0,3.35,.17)
    s.rail(((-W2+1.4,D2-.25),(-1.4,D2-.25)),.32,1.22,n=11)
    s.rail(((1.4,D2-.25),(W2-.4,D2-.25)),.32,1.22,n=11)
    for _cu in (-W2+5.6,W2-4.5):                        # paneled projecting bays, not cylinders
        s.box(_cu-1.35,_cu+1.35,D2-1.7,D2-.12,0,3.3,mat='wall')
        s.box(_cu-1.05,_cu+1.05,D2-.2,D2-.1,.25,1.05,mat='trim')  # paneled base
        s.box(_cu-1.55,_cu+1.55,D2-1.85,D2+.02,3.3,3.52,mat='trim')  # bracketed cornice
        s.brackets(((_cu-1.4,D2-.05),(_cu+1.4,D2-.05)),3.3,n=5)
        s.roof_hip(_cu-1.45,_cu+1.45,D2-1.8,D2-.02,3.52,4.15,1.0,over=.1)
        s.win(((_cu-1.35,D2-.12),(_cu+1.35,D2-.12)),.5,1.7,1.15,3.15)
    for d in (-1.0,1.0): s.win(Fm,.5+d/(W-5),.4,.35,2.9,mat='accent')  # art-glass sidelights
    s.win(Fm,.5,1.7,2.92,3.35,mat='accent')             # art-glass transom
    s.roof_shed_v(-W2+2,W2-3,-D2,-D2+2.4,3.25,3.75,over=.12)  # north shed porch
    for u in (-9,-4.5,0,4.5,8): s.column(u,-D2+.35,0,3.25,.14)
    s.chimney(0,0,8.6,10.8,.7); s.chimney(W2-4.5,-1,8.8,11.0,.7)
    s.steps(((-W2+2,D2),(W2-3,D2)),.5,w=2.2,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 10.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
