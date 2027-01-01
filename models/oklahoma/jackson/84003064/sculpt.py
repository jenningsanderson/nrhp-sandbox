#!/usr/bin/env python3
"""Jackson County Courthouse (84003064), Main St. and Broadway, Altus.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1910 three-story simplified Neoclassical courthouse, ground floor rough-cut red granite, upper smooth fitted stone, dome removed 1920s, monumental west portico paired Ionic columns, false balcony on curved brackets above front door, projecting metal cornice modillions/dentils, low parapet, modern metal/glass windows. Photo viewed (west front). Boundary-increase ref 08000901 is same building/GERS, not sculpted separately.
MATCH: score 90 point-in area 756 h10.58, margin 90; duplicate GERS with 08000901 flagged, sculpted once here. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 32.0m, v north depth 24.1m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003064"; NAME="Jackson County Courthouse"; GERS="6ff1ce7e-7359-4ac6-ba4c-3534dbfe7a6f"
ANG=0; EAVE=12.2; TOTAL=13.6; W=32.0; D=24.1
WALL=[0.66, 0.58, 0.5, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-99.33470222,34.63836584)
FOOTPRINTS=[
 {'gersId': '6ff1ce7e-7359-4ac6-ba4c-3534dbfe7a6f', 'version': 2, 'outline': [[-99.3348419, 34.6382808], [-99.3344951, 34.6382781], [-99.3344927, 34.6384934], [-99.3348395, 34.6384961], [-99.3348419, 34.6382808]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002775b80c6ed558c015d56c2fb351414006cb225e68d558c063a0c618b35141400cd0115468d558c01edbd726ba5141402d7aa7026ed558c0d00f7e3dba5141402775b80c6ed558c015d56c2fb3514140",-99.33470222,34.63836584)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.25,W2+0.25,-D2-0.25,D2+0.25,EAVE,EAVE+0.7,mat='trim')
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,0,2.3,mat='accent')
    #STAGE2
    for i in range(7):
        t=(i+0.5)/7
        s.win(F,t,1.6,1.0,2.8); s.win(F,t,1.7,4.4,7.4); s.win(F,t,1.7,8.6,11.4)
        s.win(Bk,t,1.7,4.4,7.4); s.win(Bk,t,1.7,8.6,11.4)
    for t in (.2,.4,.6,.8): s.win(Lf,t,1.6,4.4,7.4); s.win(Lf,t,1.6,8.6,11.4); s.win(Rt,t,1.6,4.4,7.4); s.win(Rt,t,1.6,8.6,11.4)
    s.win(Lf,0.5,2.2,0.3,3.6,'door')
    #STAGE3
    for v in (-4.5,-1.5,1.5,4.5): s.column(-W2-1.5,v,3.2,11.0,0.38)
    s.box(-W2-2.1,-W2,-6.5,6.5,11.0,12.2,mat='trim'); s.pyramid(-W2-1.05,0,1.05,6.5,12.2,13.4,mat='trim')
    s.box(-W2-1.9,-W2,-2.2,2.2,3.7,3.95,mat='trim'); s.rail(((-W2-1.85,-2.2),(-W2-1.85,2.2)),3.95,4.8,n=7)
    s.brackets(F,12.0,n=15); s.steps(Lf,0.5,w=4,top=0.4,n=3)

    #STAGE5 fix: paired Ionic portico, pediment entablature, false balcony
    for v in (-4.5,-1.5,1.5,4.5):
        for dv in (-0.62,0.62):
            s.column(-W2-1.5,v+dv,3.2,11.0,0.34); s.box(-W2-1.95,-W2-1.05,v+dv-0.42,v+dv+0.42,10.55,11.0,mat='trim')  # Ionic capitals
            s.box(-W2-1.95,-W2-1.05,v+dv-0.42,v+dv+0.42,3.2,3.6,mat='trim')
    s.box(-W2-2.25,-W2+0.1,-6.9,6.9,11.0,11.55,mat='trim')  # entablature
    for i in range(9): s.box(-W2-2.3,-W2-2.05,-6+i*1.5-0.22,-6+i*1.5+0.22,11.55,11.95,mat='trim')  # dentils
    for v in (-1.8,-0.6,0.6,1.8): s.box(-W2-1.85,-W2-0.2,v-0.16,v+0.16,3.05,3.72,mat='trim')  # balcony brackets
    s.rail(((-W2-1.85,-2.2),(-W2-1.85,2.2)),4.8,5.25,n=9)
    for t in (.2,.4,.6,.8): s.win(Lf,t,1.5,0.9,2.7); s.win(Rt,t,1.5,0.9,2.7)  # ground-floor side windows

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.2m/total 13.6m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
