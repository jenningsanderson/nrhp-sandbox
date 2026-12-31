#!/usr/bin/env python3
"""Weyl Service Station (02000768), 124 E. D St., Trenton, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. 1921 house-with-canopy filling station, sited diagonally (footprint ML axis-aligned), stucco main block, gable roof exposed rafters/overhanging eaves asphalt shingles, brick chimney on ridgeline, canopy on pillars with pumps beneath, centred front door flanked by double-hung windows, three-bay windows on secondary facades, rear flat-roof stucco addition, corrugated-tin shed addition NW (separate footprint west). Photo 1 viewed: gable canopy front, sign above, two pumps.
MATCH: Rejected b82a52ad 342.4m2 long commercial block SW and 59a486a6 230m2 west block (too large for small station). Chosen e96556ec score20.0 dist20.0m area61.9 9.5x6.7m north; adjacent f87afae6 43.7m2 west read as shed addition, not sculpted. identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-101.01177581499996, 40.17563727900006].
Frame: u east width 9.5m, v north depth 6.7m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000768"; NAME='Weyl Service Station'; GERS="e96556ec-7a79-46da-b440-dce536b0f97e"
ANG=0; EAVE=3.2; TOTAL=5.0; W=9.5; D=6.7
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-101.01189020,40.17584168)
FOOTPRINTS=[
 {'gersId': 'e96556ec-7a79-46da-b440-dce536b0f97e', 'version': 4, 'outline': [[-101.0118345, 40.1758706], [-101.0119445, 40.1758722], [-101.0119459, 40.1758127], [-101.0118359, 40.1758112], [-101.0118345, 40.1758706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bb9d7de5c14059c0f9a985ed821644407e37ddb2c34059c046a3f1fa821644409074bcb8c34059c0595cd20781164440ccda5cebc14059c0a0223dfb80164440bb9d7de5c14059c0f9a985ed82164440",-101.01189020,40.17584168)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3.4,0.6,-D2,D2,0,EAVE)  # stucco main block
    s.roof_gable(-3.4,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)  # roof over main+canopy, gable front east
    # rear flat-roof stucco addition as its own narrower wing (stage-5)
    s.walls(-W2,-3.4,-2.2,2.2,0,2.55)
    s.box(-W2-0.18,-3.22,-2.38,2.38,2.55,2.72,mat='roof')  # flat roof slab

    E=((0.6,D2),(0.6,-D2)); N=((-3.4,D2),(0.6,D2)); S=((0.6,-D2),(-3.4,-D2)); Wf=((-W2,-2.2),(-W2,2.2))
    s.win(E,0.5,1.05,0.1,2.45,'door')
    s.win(E,0.2,0.95,0.95,2.45); s.win(E,0.8,0.95,0.95,2.45)
    for t in (0.28,0.5,0.72):
        s.win(N,t,0.9,0.95,2.45); s.win(S,t,0.9,0.95,2.45)
    s.win(Wf,0.5,0.85,1.0,2.3)

    for v in (-D2+0.45,D2-0.45):
        s.box(W2-0.75,W2-0.15,v-0.3,v+0.3,0,EAVE,mat='wall')  # canopy pillars
    s.box(W2-0.75,W2-0.15,-D2+0.45,D2-0.45,EAVE-0.42,EAVE,mat='wall')  # canopy beam/arch band
    for v in (-1.55,1.55):
        s.box(3.15,3.75,v-0.32,v+0.32,0,1.55,mat='roof')  # gasoline pumps under canopy
        s.cyl(3.45,v,0.24,1.55,1.95,mat='trim')
    s.box(W2-0.12,W2+0.06,-1.45,1.45,3.75,4.5,mat='trim')  # gable sign board, lettering not modelled
    for _v in (-1.0,1.0):  # sign-board supports into the gable
        s.box(W2-0.42,W2-0.1,_v-0.06,_v+0.06,3.95,4.3,mat='roof')
    s.chimney(-1.4,0,4.3,5.55,0.6,mat='wall')  # brick chimney on ridgeline
    s.brackets(((W2,D2),(W2,-D2)),EAVE,n=7)  # exposed rafter tails, front eave
    s.box(0.6,W2,-D2,D2,0,0.12,mat='trim')  # canopy concrete pad
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.0m from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
