#!/usr/bin/env python3
"""Humphreys County Courthouse (13001082), 102 Castleman St., Belzoni.
Evidence: T-shaped Beaux-Arts courthouse, three stories on raised ground floor, flat roof, yellow brick with cast-stone/terra-cotta trim; north primary elevation seven bays, shallow porch on eight fluted Doric columns, three bronze double doors, inscribed entablature/frieze, recessed third floor with dentil cornice; west/east cross-wing ends three bays, south stem three bays with tall blind upper windows. Section 7 + embedded exterior photos/plans viewed (Photos PDF is a 1-page log).
MATCH: Point-in-footprint score 90.0; 2,374.6m2 ML footprint is oversize/merged in outline detail but extents/T-plan and point agree; modelled T inside footprint extents, footprint_problem flagged in notes for judge.
Frame: u width 52m at 0deg, v depth 63m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="13001082"; NAME='Humphreys County Courthouse'; GERS="ef455179-1a9c-44e1-94d4-03e1049d1d2d"
ANG=0; EAVE=14.0; TOTAL=14.6; W=38; D=48  # rescaled T inside 52x63 m merged ML outline
WALL=[0.78, 0.62, 0.42, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.36, 0.26, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-90.4879470,33.1772833)
FOOTPRINTS=[
 {'gersId': 'ef455179-1a9c-44e1-94d4-03e1049d1d2d', 'version': 4, 'outline': [[-90.4879838, 33.1772018], [-90.4879717, 33.1769733], [-90.4876477, 33.1769854], [-90.4876791, 33.1775746], [-90.4882412, 33.1775537], [-90.4882261, 33.1772691], [-90.4880387, 33.1772761], [-90.4880405, 33.1773097], [-90.4879602, 33.1773127], [-90.4879629, 33.1773642], [-90.4878104, 33.1773699], [-90.4878018, 33.1772086], [-90.4879838, 33.1772018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000947e67203b9f56c06be56f8cae964040e837a7ed3a9f56c0f2e1a30fa79640400edeb29e359f56c04b6f2475a7964040555c6622369f56c0d6ccb5c3ba964040d4a304583f9f56c053646314ba9640406f23af183f9f56c0b18bfdc0b0964040acebab063c9f56c064eeb5fbb0964040e7a7380e3c9f56c0bd619115b2964040fa2f6bbd3a9f56c02ed5bb2eb2964040534abec83a9f56c0983dbfdeb396404084a91c49389f56c0bce58f0eb4964040847b0a25389f56c0f4c87ac5ae964040947e67203b9f56c06be56f8cae964040",-90.4879470,33.1772833)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: T rescaled to plan/photo proportions inside merged ML outline.
    s.walls(-19,19,6,22,0,11.0)                              # north cross wing, 38 m front
    s.walls(-7,7,-24,6,0,11.0)                               # narrower centred south stem
    s.walls(-17.5,17.5,7.5,20.5,11.0,EAVE)                   # recessed third floor
    s.walls(-5.5,5.5,-22.5,6,11.0,EAVE)
    s.box(-17.65,17.65,7.35,20.65,EAVE,EAVE+0.3,mat='roof')  # flat roofs, no slab overhang
    s.box(-5.65,5.65,-22.65,6.15,EAVE,EAVE+0.3,mat='roof')
    s.band(-19,19,6,22,3.05,3.35,mat='trim',off=0.09)        # limestone water table / raised floor line
    Fn=((-19,22),(19,22))
    for t in (0.09,0.23,0.37,0.63,0.77,0.91):
        s.win(Fn,t,1.9,3.9,6.9); s.win(Fn,t,1.9,7.7,10.4)
    for t in (0.37,0.5,0.63): s.win(Fn,t,2.0,3.35,6.9,'door')  # three bronze double doors
    for t in (0.09,0.23,0.77,0.91): s.win(Fn,t,1.5,0.9,2.6)    # raised ground floor
    for t in (0.1,0.24,0.38,0.5,0.62,0.76,0.9): s.win(((-17.5,20.5),(17.5,20.5)),t,1.8,11.6,13.5)
    for seg in (((-19,22),(-19,6)),((19,6),(19,22))):        # three-bay cross-wing ends
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.8,3.9,6.9); s.win(seg,t,1.8,7.7,10.4)
    for seg in (((-7,6),(-7,-24)),((7,-24),(7,6))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.7,3.9,6.9); s.win(seg,t,1.7,7.7,10.4)
    Fs=((7,-24),(-7,-24))
    s.win(Fs,0.5,1.9,0.3,3.2,'door')
    for t in (0.22,0.5,0.78): s.win(Fs,t,1.7,3.9,6.9); s.win(Fs,t,1.7,7.7,10.4)  # tall blind upper read
    for u in (-16.6,-11.85,-7.1,-2.35,2.35,7.1,11.85,16.6):  # eight Doric columns across seven bays
        s.column(u,23.4,3.25,10.65,0.45)
    s.box(-19,19,22,24.1,10.65,11.4,mat='trim')              # inscribed entablature (lettering not modelled)
    s.box(-19,19,22,24.1,2.9,3.25,mat='trim')                # porch platform
    s.band(-19,19,6,22,10.55,11.0,mat='trim',off=0.08)
    s.band(-17.5,17.5,7.5,20.5,13.65,14.0,mat='trim',off=0.08)
    for u in (-14.5,14.5):                                   # eagle cartouche panels, framed
        s.box(u-1.9,u+1.9,22.02,22.2,7.5,10.35,mat='trim')
        s.box(u-1.55,u+1.55,22.2,22.3,7.8,10.05,mat='accent')
    s.steps(((-5,24.1),(5,24.1)),0.5,w=9,top=3.25,n=8)       # wide raised-ground-floor stair
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.0m/total 14.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
