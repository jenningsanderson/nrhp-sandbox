#!/usr/bin/env python3
"""Our Lady of Limerick Catholic Church (82000343), 113 W. Arthur, Glenns Ferry, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1915 Our Lady of Limerick: rectangular white-brick gable-roofed church 28x60 ft on concrete foundation, front-to-back ridge, partially outset steeple/belfry/entry tower centered on front, tall tent-roofed cross-surmounted steeple with crossed gables and pointed-arched louvered belfry openings, pointed-arch nave windows five bays deep with header-brick trim, round-arched main entrance with trisected fanlight, rectangular stained-glass pair at attic level. Photo viewed from east.
MATCH: Top candidate score 34.0 at 6.0 m, 183 m2 19.2x9.5 m vs documented 18.3x8.5 m plus outset tower - chosen with margin over 311 m2 block south. No duplicate GERS in tranche.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 17deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000343"; NAME='Our Lady of Limerick Catholic Church'; GERS="0efeeff5-720f-4f69-b6f3-8e7f3b6b5d84"
ANG=17; EAVE=4.7; TOTAL=13.2; W=19.2; D=9.5
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.62, 0.34, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-115.2988150,42.9500224)
FOOTPRINTS=[
 {'gersId': '0efeeff5-720f-4f69-b6f3-8e7f3b6b5d84', 'version': 4, 'outline': [[-115.2987109, 42.9500097], [-115.2987456, 42.9500922], [-115.298971, 42.9500414], [-115.2989364, 42.9499589], [-115.2987109, 42.9500097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005c9d52141ed35cc0ff30f8ea99794540bb74dda51ed35cc0a497079f9c794540f4dc425722d35cc04c6ce3f49a794540606523c621d35cc0a605d440987945405c9d52141ed35cc0ff30f8ea99794540",-115.2988150,42.9500224)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.1,axis='u',over=0.4)
    s.walls(W2-0.6,W2+1.7,-1.75,1.75,0,7.4)
    # openings/features
    for i in range(5):
        u=-7.2+i*3.6
        s.win(((-12,-D2),(12,-D2)),(u+12)/24,0.95,1.5,3.95,'gothic')
        s.win(((-12,D2),(12,D2)),(u+12)/24,0.95,1.5,3.95,'gothic')
    E=((W2+1.7,-1.75),(W2+1.7,1.75))
    s.win(E,0.5,1.7,0.25,3.3,'arch')
    for t in (0.32,0.68): s.win(E,t,0.62,5.15,6.15,'rect')
    s.win(E,0.5,0.85,7.7,9.15,'gothic')
    # refinement
    s.roof_gable(W2-0.6,W2+1.7,-1.75,1.75,7.4,8.35,axis='v',over=0.22)
    s.walls(W2-0.35,W2+1.45,-1.35,1.35,8.0,9.55)
    s.pyramid(W2+0.55,0,1.55,1.55,9.55,12.75)
    s.box(W2+0.48,W2+0.62,-0.07,0.07,12.75,13.55,mat='accent')
    s.box(W2+0.30,W2+0.80,-0.07,0.07,13.18,13.32,mat='accent')
    s.steps(E,0.5,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 13.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
