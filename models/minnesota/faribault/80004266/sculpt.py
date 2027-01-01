#!/usr/bin/env python3
"""First National Bank (80004266), Main St. and Cleveland Ave., Winnebago.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Two-storey rectangular Carthage-marble Classic Revival bank, flat roof rudimentary cornice simple gabled parapet main facade, symmetrical facades flat pilasters, tall windows bas-relief+metal leaf panels, recessed entry flat portico scrolled brackets flanked by 2 columns, stone water table, drive-in rear, former security building incorporated south. Photo west viewed: FIRST NATIONAL BANK frieze, tall central window.
MATCH: score90 point-in-footprint area957m2 merged bank+security bldg+drive-in; bank block modelled at front portion, lower annex behind/side, footprintProblem merged flagged in report. GERS 8dfe47a6-0ce8-4257-a418-36f120f72c5c score 90.0 dist 0.0m area 957m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=25.8m at 1deg, v=48.8m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004266"; NAME='First National Bank'; GERS="8dfe47a6-0ce8-4257-a418-36f120f72c5c"
ANG=1; EAVE=7.6; TOTAL=8.6; W=25.82; D=48.81
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-94.16618035,43.76753141)
FOOTPRINTS=[{'gersId': '8dfe47a6-0ce8-4257-a418-36f120f72c5c', 'version': 4, 'outline': [[-94.1661397, 43.7673493], [-94.1661388, 43.767271], [-94.1659832, 43.767272], [-94.1659869, 43.7675877], [-94.1659896, 43.7675877], [-94.165991, 43.7677116], [-94.166278, 43.7677099], [-94.1662773, 43.7676518], [-94.1663095, 43.7676516], [-94.1663093, 43.767638], [-94.1662959, 43.7676381], [-94.1662954, 43.7675974], [-94.1662659, 43.7675976], [-94.1662642, 43.7674446], [-94.166181, 43.7674451], [-94.1661799, 43.7673491], [-94.1661397, 43.7673493]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000004e846808a28a57c0e30d7a8038e245403026a204a28a57c0a915a6ef35e24540deebff779f8a57c0799109f835e245401fc484879f8a57c0eb27525040e2454079ded7929f8a57c0eb27525040e245408b1bb7989f8a57c04261ab5f44e24540d6027b4ca48a57c060a8685144e245404d648b49a48a57c097db076a42e24540e7e099d0a48a57c06d5c5a6842e245405221c3cfa48a57c05b9544f641e245405efd8e97a48a57c0f0541bf741e245406a1e7695a48a57c050bfb0a140e2454029bcba19a48a57c07a3e5ea340e24540b85f9912a48a57c0f33ee99f3be24540dc0da2b5a28a57c0dcfc1aa43be245402af004b1a28a57c0b98ecc7e38e245404e846808a28a57c0e30d7a8038e24540",-94.16618035,43.76753141)
T,_th=uv_transform(ANG)
A=-10.16; B=15.66; C=-28.95; E=19.86; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,A+17,C,E,0,EAVE); s.box(A-0.3,A+17.3,C-0.3,E+0.3,EAVE,TOTAL,mat='trim'); s.walls(A+17,B,C+4,E-2,0,5.2); s.box(A+16.8,B+0.2,C+3.8,E-1.8,5.2,5.7,mat='trim')
    # Stage 2: openings/features
    s.win(F,0.22,1.15,1.2,6.6); s.win(F,0.50,3.4,3.6,6.9); s.win(F,0.50,1.7,0.25,3.0,'door'); s.win(F,0.78,1.15,1.2,6.6); [s.win(Lf,t,1.05,1.4,6.4) for t in (0.25,0.5,0.75)]
    # Stage 3: materials/refinement
    [s.column(u,E+0.55,0.25,3.5,0.20) for u in (A+6.2,A+10.8)]; s.box(A+5.4,A+11.6,E,E+1.0,3.5,3.85,mat='trim'); s.box(A+2,A+15,E+0.32,E+0.42,7.75,8.25,mat='accent'); s.pyramid(A+8.5,E-0.2,4.5,0.7,8.6,9.5,mat='trim'); s.band(A,A+17,C,E,0.75,1.0,mat='trim',off=0.07); s.steps(F,0.5,w=3.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination form + photo proportion; Overture height 5.821844577789307 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
