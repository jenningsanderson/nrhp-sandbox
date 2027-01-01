#!/usr/bin/env python3
""" Fairmont Normal School Administration Building (Jct. of Locust Ave. and Bryant St., Fairmont).
Evidence: Section7: Fairmont Normal Administration (Hardway Hall) large three-story Neo-Classical, light brick limestone/terra-cotta, symmetrical facade eight Ionic fluted Indiana limestone columns, ornamented cornices/lintels granite steps, east wing original west wing 1927 matching, auditorium. Footprint 2485m2 100x39m merged campus/additions - flag merged/oversize; model central block + east/west wings + column portico inside footprint, partial trace.
MATCH: Top candidate score 35.4, dist 4.6m, area 2485.2m2, name Hardway Hall, evidence ['dist 4.6m']; flag: merged campus footprint; Hardway Hall current name.
Frame u at -3 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="94000216"; NAME='Fairmont Normal School Administration Building'; GERS="ef0c6d53-a7ff-4b3a-81bd-a7eba37699cf"
ANG=-3; EAVE=13.5; TOTAL=14.4
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.64, 0.64, 0.62, 1]; ACCENT=[0.24, 0.3, 0.36, 1]; TEXTURE="brick"  # stage-6 pale flat roof
ANCHOR=(-80.16020552222223, 39.48283498888889)
FOOTPRINTS=[
 {'gersId': 'ef0c6d53-a7ff-4b3a-81bd-a7eba37699cf', 'version': 2, 'outline': [[-80.1596806, 39.482978], [-80.1608494, 39.4830181], [-80.1608604, 39.4828271], [-80.1604007, 39.4828113], [-80.1604101, 39.4826492], [-80.1601435, 39.48264], [-80.1601335, 39.4828142], [-80.1596909, 39.482799], [-80.1596806, 39.482978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000090b3fa34380a54c000581d39d2bd43403325485b4b0a54c023707f89d3bd43402d4e6b894b0a54c0af0f4647cdbd43405a304c01440a54c0d3d1bbc2ccbd4340ae5cb928440a54c064b8f072c7bd4340b0ca85ca3f0a54c0e8dec325c7bd43409e5f94a03f0a54c0af850fdbccbd4340013e2e60380a54c050c58d5bccbd434090b3fa34380a54c000581d39d2bd4340",-80.16020552222223,39.48283498888889)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage-5 rebuild: regularised Administration Building inside merged campus
    # footprint (partial trace). Central block + matching east/west wings,
    # eight Ionic columns, full window rhythm, cornices/lintels, granite steps.
    # Central block
    s.walls(-19,7,-11,11,0,13.5)
    for _rv in range(-112,112,23): s.box(-19.2,7.2,_rv/10,min(_rv/10+2.3,11.2),13.5,13.8,mat='roof')  # flat strips
    s.band(-19,7,-11,11,12.95,13.5,mat='trim',off=0.14)  # ornamented cornice
    s.band(-19,7,-11,11,0,1.0,mat='trim',off=0.07)       # limestone watertable
    s.band(-19,7,-11,11,8.55,8.85,mat='trim',off=0.08)
    s.brackets(((7,-11),(-19,-11)),12.95,n=24)
    # Wings (east original, west 1927 matching): lower, shallower than central
    for _a,_b in [(-41,-19),(7,29)]:
        s.walls(_a,_b,-9,9,0,11.5)
        for _rv in range(-92,92,23): s.box(_a-0.2,_b+0.2,_rv/10,min(_rv/10+2.3,9.2),11.5,11.8,mat='roof')  # flat strips
        s.band(_a,_b,-9,9,11.0,11.5,mat='trim',off=0.14)  # wing cornice
        s.band(_a,_b,-9,9,0,1.0,mat='trim',off=0.07)
        s.band(_a,_b,-9,9,7.55,7.82,mat='trim',off=0.08)
        s.brackets(((_b,-9),(_a,-9)),11.0,n=20)
        _ts=[round((i+0.5)/8,4) for i in range(8)]  # eight bays per wing
        for _h0,_h1 in [(1.7,4.3),(5.2,7.5),(8.4,10.7)]:  # three floors, regular rhythm
            W(((_b,-9),(_a,-9)),_ts,1.15,_h0,_h1)   # wing front
            W(((_a,9),(_b,9)),_ts,1.15,_h0,_h1)     # wing rear
        for _i in range(8):  # limestone lintels over wing front windows
            _u=_b-(_i+0.5)*((_b-_a)/8)
            for _h in (4.3,7.5,10.7):
                s.box(_u-0.72,_u+0.72,-9.16,-9.0,_h,_h+0.22,mat='trim')
    for _u,_sgn in [(-41,-1),(29,1)]:  # wing end walls, four bays
        for _h0,_h1 in [(1.7,4.3),(5.2,7.5),(8.4,10.7)]:
            W(((_u,9),(_u,-9)) if _sgn>0 else ((_u,-9),(_u,9)),[0.16,0.39,0.61,0.84],1.1,_h0,_h1)
    # Central fenestration flanking portico + rear
    _fl=[0.06,0.14,0.22,0.78,0.86,0.94]
    for _h0,_h1 in [(1.7,4.6),(5.6,8.5),(9.4,12.4)]:
        W(((7,-11),(-19,-11)),_fl,1.15,_h0,_h1)
    _rear=[round((i+0.5)/10,4) for i in range(10)]
    for _h0,_h1 in [(1.7,4.6),(5.6,8.5),(9.4,12.4)]:
        W(((-19,11),(7,11)),_rear,1.15,_h0,_h1)
    # Eight Ionic limestone columns, entablature + attic panel (photo: flat, no pediment)
    s.box(-13.4,1.4,-14.6,-11,0,0.45,mat='trim')  # portico podium
    s.box(-13.6,1.6,-14.8,-10.8,12.55,13.05,mat='trim')  # entablature
    s.box(-12.6,0.6,-14.55,-11.2,13.05,14.15,mat='wall')  # attic block
    s.box(-12.85,0.85,-14.8,-10.95,14.15,14.4,mat='trim')
    for _i in range(8):
        _u=-12.3+_i*1.8
        s.column(_u,-14.25,0.45,12.55,r=0.34,mat='trim')  # fluted Ionic (plain shaft approx.)
        s.box(_u-0.42,_u+0.42,-14.67,-13.83,12.15,12.55,mat='trim')  # capital
        s.box(_u-0.42,_u+0.42,-14.67,-13.83,0.45,0.85,mat='trim')    # base
    W(((7,-11),(-19,-11)),[0.5],2.6,0.45,3.9,'door')  # main entrance behind columns
    W(((7,-11),(-19,-11)),[0.42,0.58],1.3,1.7,4.6)
    W(((7,-11),(-19,-11)),[0.42,0.5,0.58],1.3,5.6,8.5)
    W(((7,-11),(-19,-11)),[0.5],1.6,9.4,12.4,'arch')
    s.steps(((1.4,-14.6),(-13.4,-14.6)),0.5,w=9.0,top=0.45,n=4)  # granite steps
    # Auditorium volume to rear of central block
    s.walls(-14,2,11,17.5,0,10.0)
    for _rv in range(108,177,23): s.box(-14.2,2.2,_rv/10,min(_rv/10+2.3,17.7),10.0,10.3,mat='roof')  # flat strips
    s.band(-14,2,11,17.5,9.55,10.0,mat='trim',off=0.12)
    W(((-14,17.5),(2,17.5)),[0.18,0.39,0.61,0.82],1.7,3.2,7.8,'arch')  # auditorium arched windows
    # --- stage-6 fix: parapets over flat roofs, sash meeting rails ---
    s.band(-19,7,-11,11,13.8,14.12,mat='trim',off=0.16)  # central parapet coping
    for _a,_b in [(-41,-19),(7,29)]:
        s.band(_a,_b,-9,9,11.8,12.1,mat='trim',off=0.16)  # wing parapet coping
        for _i in range(8):  # wing front sash meeting rails
            _u=_b-(_i+0.5)*((_b-_a)/8)
            for _h in (3.0,6.35,9.55):
                s.box(_u-0.60,_u+0.60,-9.18,-8.98,_h,_h+0.14,mat='trim')
    s.band(-14,2,11,17.5,10.3,10.58,mat='trim',off=0.14)  # auditorium parapet
    for _u in (-17.4,-15.3,-13.2,1.2,3.3,5.4):  # central front sash rails
        for _h in (3.15,7.05,10.9):
            s.box(_u-0.60,_u+0.60,-11.18,-10.98,_h,_h+0.14,mat='trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 monumental stories; Overture h6.67 implausibly low, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
