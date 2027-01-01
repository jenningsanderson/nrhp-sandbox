#!/usr/bin/env python3
"""L'Ouverture Gymnasium (06000486), Jct. of S 14th St. and E Chickasaw Ave., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. 1933-34 one-story rectangular native sandstone gymnasium, asphalt barrel roof, stone foundation, stepped stone parapet with concrete coping on north/front, stone buttresses, continuous concrete band as window header/sill, boarded single windows, two brick chimneys in stepped parapet, later brick addition west/front; photos SW/SE/NE.
MATCH: score 90.0 point-in-footprint area 493.0, margin 76.2; footprint 23.8x20.8m fits gym hall. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 72.3deg from east; model rect u[-11.9,11.9] v[-10.39,10.39] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000486"; NAME="L'Ouverture Gymnasium"; GERS="0805c67f-8cb8-460f-8858-bc82f3e32542"
ANG=72.29; EAVE=6.5; TOTAL=8.2
U0,U1,V0,V1=-11.9,11.9,-10.39,10.39
WALL=[0.62, 0.5, 0.38, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-95.75104700,34.92569610)
FOOTPRINTS=[
 {'gersId': '0805c67f-8cb8-460f-8858-bc82f3e32542', 'version': 4, 'outline': [[-95.750978, 34.9255656], [-95.7508989, 34.9257701], [-95.751116, 34.9258266], [-95.7511951, 34.9256221], [-95.750978, 34.9255656]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fe80070610f057c0bc26ffee787641408d8642ba0ef057c0ad8e77a27f76414026e0d74812f057c029626c7c8176414097da9c9413f057c038faf3c87a764140fe80070610f057c0bc26ffee78764140",-95.75104700,34.92569610)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.25); s.walls(U0-3.5,U0,V0+3,V1-3,0,4.0,mat='wall')
    [s.win(F,t,1.0,3.8,5.2) for t in (0.2,0.35,0.5,0.65,0.8)]; [s.win(Rt,t,1.1,2.2,4.6) for t in (0.15,0.3,0.45,0.6,0.75,0.9)]; [s.win(Lf,t,1.1,2.2,4.6) for t in (0.25,0.5,0.75)]; s.win(F,0.5,1.8,0.2,3.2,'door')
    [s.box(u-0.4,u+0.4,V1,V1+0.5,0,6.8,mat='wall') for u in (U0+2,U0+7,(U0+U1)/2,U1-7,U1-2)]; s.band(U0,U1,V0,V1,4.7,5.0,mat='trim',off=0.08); s.box(U0+3,U1-3,V1-0.2,V1+0.35,6.5,7.6,mat='wall'); s.chimney(U0+4,V1-0.6,6.5,8.6,0.9); s.chimney(U1-4,V1-0.6,6.5,8.6,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 8.2m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
