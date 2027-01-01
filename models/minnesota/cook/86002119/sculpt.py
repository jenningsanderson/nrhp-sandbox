#!/usr/bin/env python3
"""Church of St. Francis Xavier--Catholic (86002119), US 61, Grand Marais.
Evidence: NPS nomination Section 7 + Photos PDF viewed. St Francis Xavier Catholic Church, small gable-roof clapboard 1-storey rectangular log nave 25x30ft, wood narthex centred south facade, vestry north, square belfry peaked roof south end of nave, wood shingles, 6/6 double-hung sash, concrete-block foundation. Photo ca1915 facing north viewed.
MATCH: nearest 6.7m score33.3 area142m2 7.8x20.9 nave+narthex+vestry, identity_held assumptive. GERS c28820be-deb9-4cd2-91f7-d22d030942e4 score 33.3 dist 6.7m area 142m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=7.8m at 180deg, v=20.9m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002119"; NAME='Church of St. Francis Xavier--Catholic'; GERS="c28820be-deb9-4cd2-91f7-d22d030942e4"
ANG=180; EAVE=3.9; TOTAL=7.0; W=7.84; D=20.90
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-90.31187800,47.75809632)
FOOTPRINTS=[{'gersId': 'c28820be-deb9-4cd2-91f7-d22d030942e4', 'version': 1, 'outline': [[-90.3118181, 47.7581875], [-90.3118923, 47.7581878], [-90.311893, 47.7581024], [-90.3119221, 47.7581025], [-90.3119229, 47.757999], [-90.3118196, 47.7579987], [-90.3118181, 47.7581875]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004173e7d3f49356c0355eba490ce14740f3171f0bf69356c0f49c3e4c0ce147407cb60e0ef69356c07282db7f09e1474094991c88f69356c00742b28009e14740e797778bf69356c04ab3791c06e147401e1032daf49356c08c74f51906e147404173e7d3f49356c0355eba490ce14740",-90.31187800,47.75809632)
T,_th=uv_transform(ANG)
A=-4.48; B=3.36; C=-10.11; E=10.79; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+4,E-3,0,EAVE); s.roof_gable(A,B,C+4,E-3,EAVE,TOTAL,axis='v',over=0.35); s.walls((A+B)/2-1.6,(A+B)/2+1.6,E-3,E,0,2.9); s.roof_gable((A+B)/2-1.6,(A+B)/2+1.6,E-3,E,2.9,4.8,axis='v',over=0.25); s.walls(A+0.7,B-0.7,C,C+4,0,3.2); s.roof_gable(A+0.7,B-0.7,C,C+4,3.2,5.4,axis='v',over=0.25); s.box((A+B)/2-1.05,(A+B)/2+1.05,E-5.2,E-3.1,5.4,8.2,mat='wall'); s.pyramid((A+B)/2,E-4.15,1.35,1.35,8.2,10.2)
    # Stage 2: openings/features
    [s.win(Lf,t,0.85,1.3,3.2) for t in (0.42,0.58,0.74)]; [s.win(Rt,t,0.85,1.3,3.2) for t in (0.42,0.58,0.74)]; s.win(F,0.5,1.15,0.15,2.6,'door'); s.win(F,0.5,0.75,6.2,7.7,'gothic')
    # Stage 3: materials/refinement
    s.band(A,B,C+4,E-3,0,0.6,mat='trim',off=0.06); s.chimney(A+1.2,C+6,5.6,7.6,0.55,mat='accent'); s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 7.0m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
