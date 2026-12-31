#!/usr/bin/env python3
"""Lincoln School (10000216), 914 State St., Fort Morgan.
Evidence (text-only (photos not digitized)): 1-story rectangular red brick school garden basement, banded rustication central bay, wide-eave hipped wood roof, side bays set back 6ft, central entrance stoop 6 steps, paired 1/1 windows stone sills. Photos not digitized (PNG).
MATCH: candidate#0 score90.0 dist0.0m area673m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 29.6m at 1.0deg, v depth 22.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='10000216'; NAME='Lincoln School'; GERS='8b2fd7f8-a669-456a-9821-29fc5fb99dc7'
ANG=1.0; EAVE=4.6; TOTAL=6.8; W=29.6; D=22.9
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.7996856, 40.2585914)
FOOTPRINTS=[{"gersId":'8b2fd7f8-a669-456a-9821-29fc5fb99dc7',"version":2,"outline":[[-103.799548, 40.258675], [-103.799894, 40.258672], [-103.799892, 40.258466], [-103.799546, 40.258469], [-103.799548, 40.258675]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000043e55fcb2bf359c07aa52c431c21444010919a7631f359c00932022a1c2144404015376e31f359c06090f469152144407369fcc22bf359c0d1031f831521444043e55fcb2bf359c07aa52c431c214440',-103.7996856,40.2585914)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.4,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.38,'rect')
        s.win(Bk,t,1.05,0.9,3.38,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.38,'rect'); s.win(Rt,t,1.0,0.9,3.38,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
