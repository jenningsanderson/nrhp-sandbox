#!/usr/bin/env python3
"""Walthourville Presbyterian Church (87001357), Allenhurst Antioch Rd., Walthourville.
Evidence: Vernacular Gothic Revival frame church, white weatherboard, rectangular, NE entrance front dominated by attached three-stage belfry/steeple forming entrance portico, front-gabled roof slightly lower than steeple peak, square-headed main double entrance, all other openings lancet-arched with louvered shutters, 4 lancet windows each side, small rear projection/secondary entrance, steeply pitched four-sided steeple. Photo 1 viewed.
MATCH: chosen GERS 8f4c88fb-cf0b-45df-9c87-c9ab4098fe17 v2, score 37.8, dist 2.2m, area 176.0m2. Margin 9.7 over next candidate; evidence ['dist 2.2m']; name=None.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11.1m at -47.6deg, v=15.8m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Score 37.8 margin 9.7 - identity held in report; front assumed +v short end; steeple height from Photo 1 proportion."""
import math, sys
from pathlib import Path
REF="87001357"; NAME="Walthourville Presbyterian Church"; GERS="8f4c88fb-cf0b-45df-9c87-c9ab4098fe17"
ANG=-47.60; EAVE=5.6; TOTAL=13.2; W=11.15; D=15.79
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.26, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-81.61388315,31.75010137)
FOOTPRINTS=[{'gersId': '8f4c88fb-cf0b-45df-9c87-c9ab4098fe17', 'version': 2, 'outline': [[-81.6139045, 31.7500163], [-81.6137816, 31.7501123], [-81.6138618, 31.7501865], [-81.6139847, 31.7500904], [-81.6139045, 31.7500163]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000819719364a6754c088f7771101c03f40bdb89e32486754c0cdd3145c07c03f40e0d00083496754c09566f3380cc03f40a4af7b864b6754c0270ba9ec05c03f40819719364a6754c088f7771101c03f40",-81.61388315,31.75010137)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,9.6,axis='v',over=0.45)
    # Stage 5 fix: belfry lower stage is open entrance portico (side walls + corner columns, door visible through)
    s.walls(-1.55,1.55,D2,D2+1.7,0,3.65,sides='EW'); s.walls(-1.55,1.55,D2,D2+1.7,3.65,7.4); s.walls(-1.25,1.25,D2+0.15,D2+1.55,7.4,9.7)
    s.walls(-1.2,1.2,-D2-1.4,-D2,0,3.4); s.roof_gable(-1.2,1.2,-D2-1.4,-D2,3.4,4.3,axis='v',over=0.3)  # rear projection
    # Stage 2: openings/features
    s.win(F,0.5,1.7,0.25,3.1,'door'); s.win(F,0.16,0.75,1.2,3.9,'gothic'); s.win(F,0.84,0.75,1.2,3.9,'gothic')
    for t in (0.16,0.38,0.62,0.84):
        s.win(Lf,t,0.95,1.3,4.4,'gothic'); s.win(Rt,t,0.95,1.3,4.4,'gothic')
    s.win(((-1.2,-D2-1.4),(1.2,-D2-1.4)),0.5,1.0,0.25,2.6,'door'); s.win(Bk,0.5,0.8,3.4,5.0,'gothic')
    for u in (-1.4,1.4): s.column(u,D2+1.55,0,3.65,0.13)  # portico front columns
    # Stage 3: materials/refinement
    s.pyramid(0,D2+0.85,1.45,1.45,9.7,TOTAL,mat='roof'); s.column(0,D2+0.85,TOTAL-0.15,TOTAL+0.75,0.045,mat='trim')
    for z0,z1 in ((3.9,5.6),(6.0,7.2),(8.1,9.35)):
        s.win(((-1.0,D2+1.71),(1.0,D2+1.71)),0.5,0.65,z0,z1,'gothic')
        if z0>7:  # upper stage side openings
            s.win(((-1.26,D2+0.15),(-1.26,D2+1.55)),0.5,0.6,z0,z1,'gothic'); s.win(((1.26,D2+1.55),(1.26,D2+0.15)),0.5,0.6,z0,z1,'gothic')
    s.band(-1.55,1.55,D2,D2+1.7,3.65,3.85,mat='trim',off=0.07); s.band(-1.55,1.55,D2,D2+1.7,7.2,7.4,mat='trim',off=0.07)
    s.steps(((-1.55,D2+1.7),(1.55,D2+1.7)),0.5,w=2.4,top=0.5,n=3)  # steps to portico face
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 13.2m from stories + nomination/photo proportion; Overture height 5.163451194763184 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
