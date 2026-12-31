#!/usr/bin/env python3
"""Braintree School (09000917), Pawlet, Rutland County, VT.
Evidence: 1852 one-story gable-front Federal brick school, slate roof, stone foundation, splayed wood lintels, oval date plate over front door, later bank of four side windows; associated woodshed/outhouse separate.
Match: Chosen aecd0089 score 24.3, dist 15.7m, area 71m2; evidence ['dist 15.7m']. Rejected neighbours: a64094db (0, 185m), c3e41df6 (0, 136m).
Footprint problem: assumptive nearest footprint; woodshed/outhouse not in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Front (east gable) door centred with an oval date plate above it, splayed-lintel trim strips over the front and side windows, the later bank of four tall side windows restored on both side elevations (front/side bay counts un-swapped), taller stone-foundation band, and brick/slate colours darkened so the Federal brick school reads."""
import math, sys
from pathlib import Path
REF="09000917"; NAME='Braintree School'; GERS="aecd0089-0b7d-492d-8086-65c2adfcb95e"
ANG=2; EAVE=3.6; TOTAL=6.2; FRONT="E"
WALL=[0.5, 0.24, 0.17, 1]; ROOF=[0.28, 0.31, 0.36, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.2350254, 43.3690983)
FOOTPRINTS=[{'gersId': 'aecd0089-0b7d-492d-8086-65c2adfcb95e', 'version': 1, 'outline': [[-73.2350794, 43.3690618], [-73.2349674, 43.3690648], [-73.2349714, 43.3691348], [-73.2350834, 43.3691318], [-73.2350794, 43.3690618]]}]
U0,U1,V0,V1=(-4.56, 4.56, -3.88, 3.88)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.8)]; BAYS_FRONT=3; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a7bd778a0b4f52c0f899c46a3daf454013a8b4b4094f52c0690def833daf4540b49f7bc5094f52c062e822cf3faf454047b53e9b0b4f52c0f174f8b53faf4540a7bd778a0b4f52c0f899c46a3daf4540",-73.2350254,43.3690983)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')



    # ---- stage 2: identity / openings / features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door (no twin doors on even-bay fronts)
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # ---- stage 3: materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.chimney(u0+(u1-u0)*0.15,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: oval date plate, splayed lintels, four-window side banks
    s.win(fseg,0.5,1.35,0.15,2.75,'door')
    s.win(((u1+0.1,vc-0.75),(u1+0.1,vc+0.75)),0.5,0.95,3.0,3.95,'disc')  # oval date plate
    for dv in (-2.45,2.45):
        s.win(fseg,(vc+dv-v0)/(v1-v0),0.9,1.0,2.8,'rect')
        s.box(u1-0.02,u1+0.16,vc+dv-0.68,vc+dv+0.68,2.86,3.06,mat='trim')  # splayed lintel
    for vv,sg in ((v1,((u0,v1+0.08),(u1,v1+0.08))),(v0,((u0,v0-0.08),(u1,v0-0.08)))):
        for i in range(4):  # later four-window bank
            uu=u0+(u1-u0)*(i+0.5)/4
            s.win(sg,(i+0.5)/4,0.92,0.95,2.95,'rect')
            s.box(uu-0.66,uu+0.66,min(vv,vv+0.16 if vv==v1 else vv-0.16),max(vv,vv+0.16 if vv==v1 else vv-0.16),3.0,3.2,mat='trim')
    s.band(u0,u1,v0,v1,0,0.85,mat='trim',off=0.11)  # stone foundation
    s.box(u1-0.05,u1+0.14,vc-0.85,vc+0.85,2.82,3.02,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 6.2m from documented stories/roof form in Section 7; Overture height 4.9 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
