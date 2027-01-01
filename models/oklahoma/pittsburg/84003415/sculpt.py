#!/usr/bin/env python3
"""Pittsburg County Courthouse (84003415), Washington Ave., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. Pittsburg County Courthouse 1926: large U-shaped dark red brick + stone, raised rusticated granite basement, deeply recessed entrance between side wings, three stone archways with fluted Ionic columns, wide concrete stairs, entablature + balustraded balcony, arched first-floor windows, tall narrow second-floor windows with toplights + small stone balconies, projecting stone cornice, 1926 pediment.
MATCH: score 115.0 point-in-footprint name-sim 1.00 area 1381.2; annex candidate rejected (different building). U-plan approximated within footprint frame. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 73.4deg from east; model rect u[-15.55,25.52] v[-21.41,17.87] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003415"; NAME='Pittsburg County Courthouse'; GERS="f68a6926-e16b-4537-94ab-4fa1d4b3595c"
ANG=73.42; EAVE=11.0; TOTAL=12.2
U0,U1,V0,V1=-15.55,25.52,-21.41,17.87
WALL=[0.45, 0.24, 0.2, 1]; ROOF=[0.32, 0.31, 0.31, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.76719857,34.93308418)
FOOTPRINTS=[
 {'gersId': 'f68a6926-e16b-4537-94ab-4fa1d4b3595c', 'version': 3, 'outline': [[-95.7670222, 34.9328944], [-95.7668939, 34.9332502], [-95.7673069, 34.9333503], [-95.7673477, 34.933237], [-95.7674332, 34.933], [-95.7672976, 34.9329671], [-95.7672541, 34.9330875], [-95.767093, 34.9330485], [-95.7671385, 34.9329226], [-95.7670222, 34.9328944]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000951348e416f157c08f4f6d15697741401f0027ca14f157c024fe17be74774140b05f668e1bf157c01c1bcb05787741404b0a87391cf157c065355d4f7477414056f723a01df157c08195438b6c774140289364671bf157c03a5f47776b77414034cef0b01af157c0386744696f77414065ff3c0d18f157c07a8a1c226e774140294014cc18f157c08259fc016a774140951348e416f157c08f4f6d1569774140",-95.76719857,34.93308418)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U0+12,V0,V1,0,EAVE); s.walls(U1-12,U1,V0,V1,0,EAVE); s.walls(U0,U1,V0,V0+14,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.45,mat='roof')
    [s.win(F,t,1.3,1.2,4.4,'arch') for t in (0.1,0.22,0.78,0.9)]; [s.win(F,t,1.1,6.2,10.2) for t in (0.1,0.22,0.78,0.9)]; [s.win(F,t,1.8,1.0,4.6,'arch') for t in (0.42,0.5,0.58)]; [s.win(Rt,t,1.2,h,h+2.8) for t in (0.2,0.4,0.6,0.8) for h in (1.4,6.4)]; [s.win(Lf,t,1.2,h,h+2.8) for t in (0.2,0.4,0.6,0.8) for h in (1.4,6.4)]
    [s.column(U0+(U1-U0)*t,V1-6,4.8,9.8,0.3,mat='trim') for t in (0.4,0.47,0.53,0.6)]; s.box(U0+15,U1-15,V1-7,V1-5.5,9.8,10.6,mat='trim'); s.band(U0,U1,V0,V1,10.5,11.0,mat='trim',off=0.12); s.box((U0+U1)/2-3,(U0+U1)/2+3,V1-6.2,V1-5.6,11.0,12.4,mat='trim'); s.steps(F,0.5,w=9,top=1.2,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.2m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
