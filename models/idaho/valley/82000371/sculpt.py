#!/usr/bin/env python3
"""Ruatsale, Matt, Homestead (82000371), N of Kantola Lane, Lake Fork, Idaho.
Evidence read/viewed: Hewn-log home approx. 21x30 ft, four rooms with hewn-log partitions extending through walls, double-notched corners, moved to present site and lowered (board gables lower than original, low upstairs ceilings), six windows and three doors. Photo: wide gable front with two doors and a sash window, horizontal log/board siding, side sash windows, triangular gable opening.
MATCH: REJECTED top candidate (score 34.9, 322.8 m2, 24.6x18 m merged complex at 5.1 m) as overscaled merged footprint. Chosen second candidate score 31.2, dist 8.8 m, area 106.7 m2, 10x10.7 m, itself larger than documented 6.4x9.1 m house: historic portion modelled at documented scale inset centred in footprint, additions/merged extent demoted and flagged merged. Assumptive, low confidence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=6.4m D=9.1m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000371"; NAME='Ruatsale, Matt, Homestead'; GERS="1d03c317-6d4b-4450-b8f0-ca1a56873552"
ANG=0; EAVE=2.7; TOTAL=4.55; W=6.4; D=9.1  # Stage-5: lowered board gables, roof steepness reduced
WALL=[0.48, 0.39, 0.29, 1]; ROOF=[0.5, 0.46, 0.4, 1]; ACCENT=[0.6, 0.5, 0.37, 1]; TEXTURE="clapboard"
ANCHOR=(-116.0467146,44.8281808)
FOOTPRINTS=[
 {'gersId': '1d03c317-6d4b-4450-b8f0-ca1a56873552', 'version': 4, 'outline': [[-116.046765, 44.828142], [-116.046639, 44.828142], [-116.046639, 44.828239], [-116.046765, 44.828239], [-116.046765, 44.828142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003c66a032fe025dc0d6389b8e006a4640f6ed2422fc025dc0d6389b8e006a4640f6ed2422fc025dc0c9224dbc036a46403c66a032fe025dc0c9224dbc036a46403c66a032fe025dc0d6389b8e006a4640",-116.0467146,44.8281808)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: documented house inset centred in merged outline (kept),
    # lowered roof, triangular gable opening, partition ends through walls.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    for h in (0.6,1.15,1.7,2.25): s.band(-W2,W2,-D2,D2,h,h+0.09,mat='accent',off=0.035)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35,gable='accent')
    s.win(((-W2,-D2),(W2,-D2)),0.3,0.95,0.95,2.35,mat='roof')
    s.win(((-W2,-D2),(W2,-D2)),0.58,1.0,0.1,2.2,'door')
    s.win(((-W2,-D2),(W2,-D2)),0.85,1.0,0.1,2.2,'door')
    for t in (0.3,0.65): s.win(((-W2,D2),(-W2,-D2)),t,0.9,0.95,2.35,mat='roof')
    for t in (0.35,0.7): s.win(((W2,-D2),(W2,D2)),t,0.9,0.95,2.35,mat='roof')
    s.win(((W2,D2),(-W2,D2)),0.5,1.0,0.1,2.2,'door')
    # triangular gable opening, seated on south board gable
    s.B.poly(s.T(-W2,-D2),s.T(W2,-D2),0.5,1.35,[(-.5,3.2),(.5,3.2),(0,4.18)],'roof',0.09)
    s.B.poly(s.T(-W2,-D2),s.T(W2,-D2),0.5,1.55,[(-.5,3.08),(.5,3.08),(0,4.3)],'trim',0.06)
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,mat='accent')
    s.box(-W2-0.3,-W2+0.02,-0.16,0.16,0,EAVE,mat='accent')  # E-W partition ends
    s.box(W2-0.02,W2+0.3,-0.16,0.16,0,EAVE,mat='accent')
    s.band(-W2,W2,-D2,D2,0.0,0.3,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage-5 eave 2.7m/total 4.55m lowered gables;  from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
