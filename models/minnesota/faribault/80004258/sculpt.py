#!/usr/bin/env python3
"""Wakefield, James B., House (80004258), 405 E. 6th St., Blue Earth.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1868 two-storey brick Italianate L-plan, semicircular-arched windows, two 1-storey full front porches with low truncated hip roofs (side porch enclosed), narrow central door with sidelights+semicircular transom, no brackets. Photo NW perspective viewed.
MATCH: nearest 12.8m score27.2 area152m2, assumptive identity_held; school 8319m2 rejected. GERS ba4ae3d7-5294-48d9-b26f-bbe70c93dd59 score 27.2 dist 12.8m area 152m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=9.6m at 91deg, v=16.0m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004258"; NAME='Wakefield, James B., House'; GERS="ba4ae3d7-5294-48d9-b26f-bbe70c93dd59"
ANG=91; EAVE=6.4; TOTAL=8.6; W=9.56; D=15.99
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-94.09772880,43.63895080)
FOOTPRINTS=[{'gersId': 'ba4ae3d7-5294-48d9-b26f-bbe70c93dd59', 'version': 2, 'outline': [[-94.0976306, 43.6389946], [-94.0978285, 43.6389928], [-94.097827, 43.638907], [-94.0976291, 43.6389088], [-94.0976306, 43.6389946]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b0856a943f8657c009a93693cad14540790778d2428657c092301d84cad145409c6a2dcc428657c0be175fb4c7d14540d4e81f8e3f8657c0359078c3c7d14540b0856a943f8657c009a93693cad14540",-94.09772880,43.63895080)
T,_th=uv_transform(ANG)
A=-4.78; B=4.78; C=-7.99; E=7.99; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C,E,0,EAVE); s.roof_hip(A,B,C,E,EAVE,TOTAL,3.2); s.box(A,B,E,E+2.4,0,0.35,mat='trim'); s.roof_hip(A-0.2,B+0.2,E-0.2,E+2.6,3.3,4.15,2.2)
    # Stage 2: openings/features
    [s.win(F,t,0.95,1.1,3.1,'arch') for t in (0.16,0.84)]; [s.win(F,t,0.95,4.0,6.1,'arch') for t in (0.16,0.38,0.62,0.84)]; s.win(F,0.5,1.15,0.35,2.9,'door'); s.win(F,0.5,1.3,2.9,3.5,'arch'); [s.win(Lf,t,0.9,1.1,3.1,'arch') or s.win(Lf,t,0.9,4.0,6.1,'arch') for t in (0.25,0.5,0.75)]; [s.win(Rt,t,0.9,1.1,3.1,'arch') or s.win(Rt,t,0.9,4.0,6.1,'arch') for t in (0.25,0.5,0.75)]
    # Stage 3: materials/refinement
    [s.column(u,E+2.25,0.35,3.3,0.09) for u in (A+0.4,(A+B)/2-1.8,(A+B)/2+1.8,B-0.4)]; s.rail(((A+0.3,E+2.3),(B-0.3,E+2.3)),3.55,4.35,n=13); s.band(A,B,C,E,6.05,6.4,mat='trim',off=0.07); s.chimney(A+2.2,C+3,7.4,9.3,0.75); s.chimney(B-2.2,C+11,7.4,9.3,0.75); s.steps(F,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination form + photo proportion; Overture height 4.8196187019348145 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
