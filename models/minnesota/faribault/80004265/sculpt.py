#!/usr/bin/env python3
"""Dunn, Andrew C., House (80004265), 133 S. Main St., Winnebago.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1901 1.5/2-storey Queen Anne/Classical clapboard, limestone foundation, irregular plan complex hip/gable, wraparound porch Corinthian columns swags/spindlework, Palladian window principal gable, eyebrow window east gable, 1948 greenhouse/sales addition rear. Photo north viewed.
MATCH: nearest 6.6m score33.4 area411m2 incl greenhouse addition; house modelled forward, lower rear addition behind, identity_held. GERS 0e9d26db-cbeb-4969-af36-a0a71b11af6f score 33.4 dist 6.6m area 411m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=17.2m at 178deg, v=31.8m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004265"; NAME='Dunn, Andrew C., House'; GERS="0e9d26db-cbeb-4969-af36-a0a71b11af6f"
ANG=178; EAVE=6.2; TOTAL=9.6; W=17.24; D=31.80
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-94.16634185,43.76591342)
FOOTPRINTS=[{'gersId': '0e9d26db-cbeb-4969-af36-a0a71b11af6f', 'version': 4, 'outline': [[-94.1662584, 43.765991], [-94.1662558, 43.7660654], [-94.1664339, 43.7660687], [-94.1664368, 43.7659874], [-94.1663605, 43.765986], [-94.1663628, 43.7659241], [-94.1664432, 43.7659256], [-94.1664469, 43.7658221], [-94.1664308, 43.7658218], [-94.1664323, 43.765782], [-94.1663009, 43.7657796], [-94.1662996, 43.7658163], [-94.1662781, 43.7658159], [-94.1662744, 43.7659196], [-94.1662289, 43.7659188], [-94.1662263, 43.7659904], [-94.1662584, 43.765991]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000dcab45faa38a57c0e2033bfe0be245404df15defa38a57c070cc576e0ee24540875c5fdaa68a57c09f7e068a0ee24540753689e6a68a57c0f41208e00be2454028b682a6a58a57c0d09849d40be24540585128b0a58a57c0ef5b08cd09e2454010296101a78a57c0a8959dd909e245405101e610a78a57c0eb06657506e2454004c35ecda68a57c02cc8e07206e24540e05fa9d3a68a57c0c8ee022505e24540e7b287aca48a57c0d4f8e01005e24540a0d513a7a48a57c0329fbd4406e24540a062e64ca48a57c0dfa0624106e245405f8a613da48a57c0c5ae48a709e245409a498a7ea38a57c01fb292a009e245400c8fa273a38a57c0658632f90be24540dcab45faa38a57c0e2033bfe0be24540",-94.16634185,43.76591342)
T,_th=uv_transform(ANG)
A=-9.05; B=8.19; C=-17.03; E=14.77; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+11,E,0,EAVE); s.roof_hip(A,B,C+11,E,EAVE,TOTAL,4.2); s.roof_gable((A+B)/2-3.6,(A+B)/2+3.6,E-7,E,EAVE,TOTAL+0.5,axis='v',over=0.35); s.walls(A+2,B-2,C,C+11,0,3.6); s.roof_shed_v(A+2,B-2,C,C+11,3.6,4.6); s.box(A-0.2,B+0.2,E,E+2.5,0,0.45,mat='trim'); s.roof_hip(A-0.4,B+0.4,E-0.2,E+2.7,3.6,4.7,2.6)
    # Stage 2: openings/features
    [s.win(F,t,1.0,1.2,3.3) for t in (0.16,0.84)]; [s.win(F,t,1.0,4.3,6.0) for t in (0.16,0.36,0.64,0.84)]; s.win(F,0.5,1.3,0.45,3.1,'door'); s.win(F,0.5,1.9,6.9,8.7,'arch'); [s.win(Lf,t,0.95,1.2,3.3) or s.win(Lf,t,0.95,4.3,6.0) for t in (0.55,0.72,0.88)]
    # Stage 3: materials/refinement
    [s.column(u,E+2.35,0.45,3.6,0.13) for u in (A+0.3,A+W*0.28,A+W*0.5,A+W*0.72,B-0.3)]; s.rail(((A,E+2.45),(B,E+2.45)),0.45,1.25,n=15); s.win(Rt,0.72,1.5,6.6,7.3,'arch'); s.chimney(A+3,C+15,8.2,10.3,0.8); s.steps(F,0.5,w=2.6,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from nomination form + photo proportion; Overture height 5.597148418426514 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
