#!/usr/bin/env python3
"""Randall, Alfred Jason, House (00001165), AZ 87, Pine.
Evidence: One-story with full attic, log-cabin core enveloped NE/N, balloon-frame bevel wood siding elsewhere, asphalt-shingle gable roof slight eaves, west front porch 22.5x6 ft with gabled roof, diamond-cut board shutters, brick kitchen chimney. Main house only of 4 contributing. Photos viewed.
MATCH: Named 'Randall House', score 49.8, dist 6.8m, area 146.9m2, margin 30.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.1m at 90.0deg, v depth 10.4m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001165"; NAME="Randall, Alfred Jason, House"; GERS="9e8a21bf-17f5-430c-9a3f-0671e553a00a"
ANG=90.0; EAVE=3.4; TOTAL=6.2; W=14.1; D=10.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-111.4546065,34.386442)
FOOTPRINTS=[{'gersId':'9e8a21bf-17f5-430c-9a3f-0671e553a00a','version':1,'outline':[[-111.45455, 34.386378], [-111.45455, 34.386506], [-111.454663, 34.386506], [-111.454663, 34.386378], [-111.45455, 34.386378]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006519e25817dd5bc06bf294d5743141406519e25817dd5bc098da520779314140e1ecd63219dd5bc098da520779314140e1ecd63219dd5bc06bf294d5743141406519e25817dd5bc06bf294d574314140",-111.4546065,34.386442)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: main block set back so gabled west porch fits footprint depth;
    # front cross-gable wing projects toward porch, not a flat slab/sign band.
    s.walls(-W2,W2,-D2,3.3,0,EAVE)
    s.roof_gable(-W2,W2,-D2,3.3,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(-5.6,-1.2,0.8,3.9,0,EAVE)  # front cross-gable wing
    s.roof_gable(-5.6,-1.2,0.8,3.9,EAVE,5.9,axis='v',over=0.25)
    Fm=((-W2,3.3),(W2,3.3)); Fc=((-5.6,3.9),(-1.2,3.9))
    s.win(Fc,0.5,1.0,0.95,2.75,'rect')          # cross-wing window
    s.win(Fm,0.90,1.05,0.95,2.75,'rect')
    s.win(Fm,0.58,1.15,0.12,2.55,'door')        # single front door
    # diamond-cut board shutters flanking the two front windows
    for cu in (-3.4,5.64):
        for du in (-0.85,0.85):
            s.box(cu+du-0.28,cu+du+0.28,3.82 if cu<0 else 3.22,3.96 if cu<0 else 3.36,0.9,2.8,mat='accent')
            seg=((cu+du-0.28,3.97 if cu<0 else 3.37),(cu+du+0.28,3.97 if cu<0 else 3.37))
            s.win(seg,0.5,0.30,1.68,1.98,'disc',mat='trim')  # diamond cut-out read
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.95,0.95,2.7,'rect'); s.win(Rt,t,0.95,0.95,2.7,'rect')
    # gabled west porch, 6.9 x 1.8 m, across cross-wing/front
    s.box(-6.2,0.7,3.3,5.15,0.1,0.28,mat='trim')
    s.roof_gable(-6.2,0.7,3.2,5.2,2.85,3.75,axis='u',over=0.18)
    [s.column(u,4.95,0.28,2.85,0.09) for u in (-5.9,-3.9,-1.9,0.4)]
    s.rail(((-6.0,4.98),(0.55,4.98)),0.3,1.05,n=11)
    s.box(-4.05,-2.75,3.9,4.02,4.35,4.72,mat='accent')  # small gable sign only
    s.chimney(W2*0.55,-1.0,EAVE,TOTAL+0.55,0.6)
    s.steps(((-6.2,5.15),(0.7,5.15)),0.72,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
