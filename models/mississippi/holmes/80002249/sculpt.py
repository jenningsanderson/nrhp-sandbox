#!/usr/bin/env python3
"""Mollie Clark House (80002249), 2221 Yazoo St., Pickens.
Evidence: Ca.1909 two-story frame Colonial Revival facing north, multi-gable hipped roof, four interior chimneys, molded cornice/frieze, 1/1 sash, one-story kitchen ell east, rear double gallery, three-bay north facade with one-story gallery on ten Ionic columns and full two-story pedimented portico on paired fluted Corinthian columns, double-leaf glazed doors with leaded transom/sidelights, second-story door above.
MATCH: Nearest footprint, score 26.5, dist 13.5m, 385.8m2, 22.2x19.1m; size fits house with galleries/ell. Assumptive (score below 34) flagged.
Frame: u width 19.1m at 0deg, v depth 22.2m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="80002249"; NAME="Mollie Clark House"; GERS="3d960bbe-89c1-48db-955d-bfb020788711"
ANG=0; EAVE=7.4; TOTAL=10.8; W=19.1; D=22.2
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="wood"
ANCHOR=(-89.97568557, 32.884677)
FOOTPRINTS=[
 {
  "gersId": "3d960bbe-89c1-48db-955d-bfb020788711",
  "version": 4,
  "outline": [
   [
    -89.9757048,
    32.8846001
   ],
   [
    -89.975602,
    32.8845734
   ],
   [
    -89.9755381,
    32.884747
   ],
   [
    -89.9756838,
    32.8847848
   ],
   [
    -89.9756955,
    32.8847531
   ],
   [
    -89.9757456,
    32.8847661
   ],
   [
    -89.9758039,
    32.8846078
   ],
   [
    -89.9757109,
    32.8845837
   ],
   [
    -89.9757048,
    32.8846001
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000037a38bf2717e56c0e8c479933a71404061fa5e43707e56c0adf47fb33971404020e05a376f7e56c0f71dc3633f7140402b0f779a717e56c0bbffd9a040714040aed689cb717e56c06ec4ee963f714040d14dac9d727e56c0030efc0340714040cb733392737e56c0ac6411d43a7140407276210c727e56c08f09e7093a71404037a38bf2717e56c0e8c479933a714040",-89.97568557,32.884677)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,1.1,mat='accent')
    s.walls(-W2+1,W2-3.5,-D2+2,D2-2.6,1.1,EAVE)
    s.roof_hip(-W2+1,W2-3.5,-D2+2,D2-2.6,EAVE,TOTAL,4.2,over=.45)
    s.walls(W2-3.5,W2,-D2+3,D2-5,1.1,4.6)       # east kitchen ell
    s.roof_hip(W2-3.5,W2,-D2+3,D2-5,4.6,6.4,1.6,over=.3)
    Lf=((-W2+1,-D2+2),(-W2+1,D2-2.6)); Rt=((W2,D2-5),(W2,-D2+3)); Bk=((W2-3.5,-D2+2),(-W2+1,-D2+2))
    Fm=((-W2+1,D2-2.6),(W2-3.5,D2-2.6))
    for t in (.16,.84):
        s.win(Fm,t,1.05,1.8,4.1); s.win(Fm,t,1.05,5.0,7.0)
    s.win(Fm,.5,1.7,1.1,3.9,'door'); s.win(Fm,.5,1.4,4.8,7.1,'door')
    for seg in (Lf,Rt):
        for t in (.25,.5,.75):
            s.win(seg,t,.95,1.9,4.0); s.win(seg,t,.95,5.0,7.0)
    for t in (.25,.5,.75):
        s.win(Bk,t,.95,1.9,4.0); s.win(Bk,t,.95,5.0,7.0)
    s.box(-W2+1,W2-3.5,D2-2.6,D2,4.35,4.6,mat='roof')  # one-story gallery roof
    for i in range(10): s.column(-W2+1.6+i*1.55,D2-.3,1.1,4.35,.11)
    s.box(-3.6,1.6,D2-2.6,D2+.65,7.85,8.25,mat='trim')  # portico entablature
    s.roof_gable(-3.6,1.6,D2-2.6,D2+.65,8.25,9.75,axis='v',over=.18)  # true triangular pediment
    for u in (-3.15,-2.6,0.6,1.15):                     # paired fluted Corinthian columns
        s.column(u,D2+.38,1.1,7.85,.2)
        s.box(u-.3,u+.3,D2+.08,D2+.68,7.45,7.85,mat='trim')  # capital
        s.box(u-.3,u+.3,D2+.08,D2+.68,1.1,1.5,mat='trim')
    s.rail(((-3.3,D2+.5),(1.3,D2+.5)),4.6,5.52,n=11)    # balcony rail
    for u in (-3.3,1.3): s.rail(((u,D2-2.4),(u,D2+.5)),4.6,5.52,n=6)
    for d in (-1.25,1.25): s.win(Fm,.5+d/(W-4.5),.45,1.35,3.85,mat='accent')  # leaded sidelights
    s.win(Fm,.5,2.0,3.9,4.3,mat='accent')               # leaded transom
    s.brackets(Fm,7.05,n=15)                             # molded frieze
    # Rear double gallery
    s.box(-W2+1,W2-3.5,-D2,-D2+2,4.35,4.6,mat='trim')
    s.roof_shed_v(-W2+1,W2-3.5,-D2-.15,-D2+2,4.35,4.85,over=.1)
    for i in range(8):
        u=-W2+1.6+i*1.85; s.column(u,-D2+.35,1.1,4.35,.13)
    s.rail(((-W2+1.3,-D2+.3),(W2-3.8,-D2+.3)),4.6,5.5,n=15)
    s.rail(((-W2+1.3,-D2+.3),(-2.4,-D2+.3)),1.1,2.0,n=7)
    s.rail(((0.4,-D2+.3),(W2-3.8,-D2+.3)),1.1,2.0,n=7)
    for u,v in ((-5,-4),(3,-4),(-5,4),(3,4)): s.chimney(u,v,8.8,11.2,.65)
    s.band(-W2+1,W2-3.5,-D2+2,D2-2.6,7.05,7.4,mat='trim',off=.08)
    s.steps(((-W2+1,D2),(W2-3.5,D2)),.5,w=2.6,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
