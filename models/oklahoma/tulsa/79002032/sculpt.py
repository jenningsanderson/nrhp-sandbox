#!/usr/bin/env python3
"""Philtower (79002032), 427 S. Boston Ave, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Philtower 1928, twenty-three story Gothic Revival office tower, buff brick/stone, steep verdigris pyramidal tile roof (aerial photo), setback upper floors, ornate Gothic ground floor with large pointed-arch entrance + paired arched windows above (photo), regular office grid.
MATCH: score 115 point-in-footprint area 1286 name exact height 104.5m corroborates. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.4deg from east; model rect u[-17.39,26.06] v[-14.85,14.86] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002032"; NAME='Philtower'; GERS="cf266760-f04c-49c5-a57e-800ed5a1229a"
ANG=23.38; EAVE=88; TOTAL=104
U0,U1,V0,V1=-17.39,26.06,-14.85,14.86
WALL=[0.66, 0.54, 0.42, 1]; ROOF=[0.45, 0.52, 0.48, 1]; ACCENT=[0.3, 0.42, 0.4, 1]; TEXTURE="stone"
ANCHOR=(-95.98870424,36.15222448)
FOOTPRINTS=[
 {'gersId': 'cf266760-f04c-49c5-a57e-800ed5a1229a', 'version': 2, 'outline': [[-95.9883726, 36.1521947], [-95.9885054, 36.1524408], [-95.9889474, 36.1522853], [-95.9888811, 36.1521623], [-95.9888147, 36.1520393], [-95.9883726, 36.1521947]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000cd50267f41ff57c0f18fad1d7b134240d73a27ac43ff57c0bd491d2e83134240b61d09ea4aff57c0ae94af157e1342407b08f4d349ff57c09217e30d7a134240769373bd48ff57c0769a160676134240cd50267f41ff57c0f18fad1d7b134240",-95.98870424,36.15222448)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-4,V0+4,V1-4,0,72); s.walls(U0+8,U1-8,V0+8,V1-8,72,EAVE); s.walls(U0,U1,V0,V1,0,10); s.pyramid((U0+U1)/2,(V0+V1)/2,(U1-U0)/2-8,(V1-V0)/2-8,EAVE,TOTAL)
    [s.win(F,t,1.3,h,h+2.0) for t in (0.18,0.3,0.42,0.58,0.7,0.82) for h in range(12,70,4)]; [s.win(Rt,t,1.3,h,h+2.0) for t in (0.2,0.38,0.56,0.74,0.88) for h in range(12,70,4)]; [s.win(Lf,t,1.3,h,h+2.0) for t in (0.2,0.38,0.56,0.74,0.88) for h in range(12,70,4)]; s.win(F,0.5,4.5,0.2,8.5,'arch'); [s.win(F,t,1.6,6.5,9.8,'arch') for t in (0.22,0.34,0.66,0.78)]
    s.band(U0,U1,V0,V1,9.6,10.4,mat='trim',off=0.12); s.band(U0+4,U1-4,V0+4,V1-4,70.5,72.0,mat='trim',off=0.12); [s.pyramid(U0+(U1-U0)*t,V1-4,0.8,0.8,72,76) for t in (0.14,0.86)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 88m/total 104m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
