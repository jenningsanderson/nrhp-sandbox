#!/usr/bin/env python3
"""Lodge Boleslav Jablonsky No. 219 (02000936), 30033 110th St., Poplar Grove.
Evidence: 1916 Czech lodge hall, 27x44ft single-story wood frame on poured concrete, painted white, lap siding (drop siding on porch): 8ft-square enclosed entrance porch on south end with ticket booth right of offset door, three-bay hall/auditorium, kitchen/stage at north end, south wall extended vertically beyond the lower gable roof edges as a rectangular false front with simple cornice and sign 'Z.C.B.J. Hall Lodge No. 219' above the porch, double-hung wood windows, asphalt-shingle roof, brick chimney along north wall. Nomination photos (south front and side) viewed.
MATCH: Score 90.0 point-in-footprint, area 125.1m2, sole candidate; footprint 8.2x15.3m vs documented 27x44ft (8.2x13.4m) plus porch/false-front projection. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 0deg from east, bounds u -4.9..3.3, v -9.2..6.1 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000936"; NAME="Lodge Boleslav Jablonsky No. 219"; GERS="b1a1374a-9e60-49ad-a8ae-9af56a59c58d"
ANG=0; EAVE=3.6; TOTAL=6.8; U0,U1,V0,V1=-4.9,3.3,-9.2,6.1
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.38, 0.36, 0.36, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-95.9494797,48.555642)
FOOTPRINTS=[
 {'gersId': 'b1a1374a-9e60-49ad-a8ae-9af56a59c58d', 'version': 4, 'outline': [[-95.9494353, 48.5556972], [-95.9495453, 48.5556976], [-95.9495462, 48.5555591], [-95.9494362, 48.5555588], [-95.9494353, 48.5556972]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c0ca468cc3fc57c0483dfa15214748408364a659c5fc57c09c3b551921474840a1c26c5dc5fc57c063bf828f1c474840dd280d90c3fc57c0a480fe8c1c474840c0ca468cc3fc57c0483dfa1521474840",-95.9494797,48.555642)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-4.9,3.3,-6.0,6.1,0,3.6)  # hall
    s.roof_gable(-4.9,3.3,-6.0,3.4,3.6,6.2,axis='v',over=0.3)
    s.walls(-4.9,3.3,3.4,6.1,0,3.1)  # north kitchen/stage end, lower
    s.roof_hip(-4.9,3.3,3.4,6.1,3.1,4.7,1.6,over=0.25)
    s.walls(-2.7,1.1,-9.2,-6.0,0,2.9)  # enclosed south entrance porch
    s.roof_gable(-2.7,1.1,-9.2,-6.0,2.9,4.5,axis='v',over=0.25)
    s.box(-4.9,3.3,-6.35,-5.95,0,6.8,mat='wall')  # rectangular false front

    SF=((3.3,-6.0),(-4.9,-6.0))
    s.win(SF,0.18,0.95,1.2,2.9); s.win(SF,0.82,0.95,1.2,2.9)
    PF=((1.1,-9.2),(-2.7,-9.2))
    s.win(PF,0.42,1.05,0.15,2.5,'door')  # offset porch door
    s.win(PF,0.78,0.8,1.3,2.4)  # ticket booth window
    WF=((-4.9,6.1),(-4.9,-6.0)); EF=((3.3,-6.0),(3.3,6.1))
    for seg in (WF,EF):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.95,1.3,3.0)
    NF=((-4.9,6.1),(3.3,6.1)); s.win(NF,0.5,0.95,1.3,2.8)

    s.box(-4.15,2.55,-6.55,-6.3,6.55,6.85,mat='trim')  # false-front cornice
    s.box(-2.5,0.9,-6.52,-6.36,5.15,5.75,mat='accent')  # lodge sign, lettering not modelled
    s.band(-4.9,3.3,-6.0,6.1,0,0.45,mat='trim',off=0.07)  # concrete foundation
    s.chimney(2.2,4.6,4.2,6.4,0.7)  # brick chimney, north end
    s.steps(((1.1,-9.2),(-2.7,-9.2)),0.42,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
