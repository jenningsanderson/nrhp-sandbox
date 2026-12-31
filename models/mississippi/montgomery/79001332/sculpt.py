#!/usr/bin/env python3
"""Wisteria Hotel (79001332), Central Ave., Winona.
Evidence: 1910 Neoclassical frame hotel, 3.5-story, 7 bays west facade x 11 bays N/S, truncated hip roof, oversized central gabled dormer with Palladian window + boxed cornice returns, 2 smaller gabled dormers, central gabled section south roofline; triple-tiered gallery around facade+south NO LONGER EXTANT at 1979 nomination (modeled without galleries, reconstruction was planned); 1.5-story gable annex ~20 ft at SE end of east elevation + small gabled tower. Text+Photos PDF read/viewed (1979 photos show galleries removed).
MATCH: f26ce94b score 39.7, 0.3 m from NRHP point; outline 28.1x28.4 m near-square ML merges annex, model 19x26 m per bay counts inside it.
Frame: u width 19m at 90deg, v depth 26m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001332"; NAME="Wisteria Hotel"; GERS="f26ce94b-223b-4fb0-9540-e976bde13234"
ANG=90; EAVE=10.2; TOTAL=12.6; W=19; D=26
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.3, 0.34, 0.3, 1]; TEXTURE="weatherboard"
ANCHOR=(-89.7267372,33.4824378)
FOOTPRINTS=[
 {'gersId': 'f26ce94b-223b-4fb0-9540-e976bde13234', 'version': 4, 'outline': [[-89.7265817, 33.4823167], [-89.7265846, 33.482433], [-89.7267455, 33.4824302], [-89.7267489, 33.4825688], [-89.7268843, 33.4825665], [-89.726878, 33.4823116], [-89.7265817, 33.4823167]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000d0d78750806e56c04668ba8dbcbd4040beb1b15c806e56c06ec1525dc0bd4040f9c08eff826e56c027cdd545c0bd4040db79d10d836e56c0f5087fd0c4bd4040741eba45856e56c095d233bdc4bd4040a48b4d2b856e56c0a03df262bcbd4040d0d78750806e56c04668ba8dbcbd4040",-89.7267372,33.4824378)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (west facade at +v)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    # Truncated hip: slopes to a flat deck, not a ridge/gable slab.
    for (p,q,r,t) in (((-W2-0.4,D2+0.4),(W2+0.4,D2+0.4),(W2-4.2,D2-4.2),(-W2+4.2,D2-4.2)),
                      ((W2+0.4,-D2-0.4),(-W2-0.4,-D2-0.4),(-W2+4.2,-D2+4.2),(W2-4.2,-D2+4.2)),
                      ((W2+0.4,D2+0.4),(W2+0.4,-D2-0.4),(W2-4.2,-D2+4.2),(W2-4.2,D2-4.2)),
                      ((-W2-0.4,-D2-0.4),(-W2-0.4,D2+0.4),(-W2+4.2,D2-4.2),(-W2+4.2,-D2+4.2))):
        s.B.roof_quad('roof',(s.T(*p),EAVE),(s.T(*q),EAVE),(s.T(*r),TOTAL),(s.T(*t),TOTAL))
    s.box(-W2+4.2,W2-4.2,-D2+4.2,D2-4.2,TOTAL-0.15,TOTAL,mat='roof')
    s.walls(-W2,-W2+6,-D2-5.5,-D2,0,5.2)  # SE annex distinct (u south end, rear east)
    s.roof_gable(-W2,-W2+6,-D2-5.5,-D2,5.2,7.4,axis='v',over=0.3)
    for t in (0.3,0.7): s.win(((-W2,-D2-5.5),(-W2+6,-D2-5.5)),t,1.0,1.2,3.6)
    s.walls(-W2-0.5,-W2+2.5,-D2-1,-D2+2,0,8.2)  # small gabled tower distinct
    s.pyramid(-W2+1,-D2+0.5,1.8,1.8,8.2,10.6)
    s.win(((-W2-0.5,-D2+2),(-W2+2.5,-D2+2)),0.5,0.9,4.5,7.2)
    # Openings/features
    for i in range(7):
        t=(i+0.5)/7
        for h0,h1 in ((0.9,3.0),(4.0,6.2),(7.1,9.5)): s.win(F,t,1.05,h0,h1)
    s.win(F,0.5,1.8,0.1,3.3,'door')
    for seg in (Lf,Rt):
        for i in range(11):
            t=(i+0.5)/11
            for h0,h1 in ((0.9,3.0),(4.0,6.2),(7.1,9.5)): s.win(seg,t,1.0,h0,h1)
    for i in range(7):
        t=(i+0.5)/7
        s.win(Bk,t,1.0,4.0,6.2); s.win(Bk,t,1.0,7.1,9.5)
    # Features/materials (stage-5)
    s.dormer(0,D2-2.7,'S',9.9,3.8,2.3,2.4)  # oversized central dormer at photo scale
    s.win(((-1.7,D2-2.7),(1.7,D2-2.7)),0.5,1.25,10.5,12.1,'arch')  # Palladian center
    s.win(((-1.7,D2-2.7),(1.7,D2-2.7)),0.16,0.7,10.5,11.7); s.win(((-1.7,D2-2.7),(1.7,D2-2.7)),0.84,0.7,10.5,11.7)
    for u in (-2.05,2.05): s.box(u-0.16,u+0.16,D2-2.85,D2-2.55,9.9,12.2,mat='trim')  # boxed returns
    s.dormer(-5.4,D2-2.6,'S',10.0,1.6,1.8,1.7); s.dormer(5.4,D2-2.6,'S',10.0,1.6,1.8,1.7)
    s.dormer(-W2+2.6,0,'W',10.0,1.9,2.0,1.8)  # central gabled section, south roofline
    s.band(-W2,W2,-D2,D2,9.9,10.2,mat='trim')
    s.band(-W2,W2,-D2,D2,3.45,3.7,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 13.5m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
