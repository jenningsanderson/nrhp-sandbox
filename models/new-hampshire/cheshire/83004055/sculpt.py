#!/usr/bin/env python3
"""Morse, Capt. Thomas, Farm (83004055), Old Marlborough Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form, Section 7 equivalent) + Photos PDF, cache-cheshire-6. Late-18th-c. 1.5-story frame Cape cottage, 2-room plan, red painted white trim, 6/6 windows, ell + full-length front porch on north, small 2nd-floor gabled screened porch facing golf course west, central transomed door flanked by 2 windows beneath porch; part of Capt. Thomas Morse house, partly demolished late 19th c., golf clubhouse. Photo 1 viewed: red facade, white porch columns, shingle gable roof, screened upper porch right.
MATCH: Chosen 7cfc63bf v4 score15.4 dist24.6m area201.4m2 17.3x11.8m; only candidate within 166m; footprint includes main cottage+porch+ell, modelled as such inside outline. Assumptive identity_held: <=25m nearest, no road/name evidence, size larger than cottage alone explained by porch/ell additions. Anchor = footprint ring vertex-mean, never NRHP point [-72.10558921199998, 42.900452346000066].
Frame: u at 14.0deg from east, dimensions explicit per footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004055"; NAME="Morse, Capt. Thomas, Farm"; GERS="7cfc63bf-8e46-4f2e-8cda-5c9e651b8c71"
ANG=14.0; EAVE=3.3; TOTAL=6.7
WALL=[0.52,0.2,0.16,1]; ROOF=[0.45,0.4,0.36,1]; ACCENT=[0.23,0.18,0.15,1]; TEXTURE="clapboard"  # dark screen/glass + grey-brick chimney; trim stays white; TEXTURE="clapboard"
ANCHOR=(-72.105796525, 42.9001777)
FOOTPRINTS=[{'gersId': '7cfc63bf-8e46-4f2e-8cda-5c9e651b8c71', 'version': 4, 'outline': [[-72.1059173, 42.9002103], [-72.1058815, 42.9001069], [-72.1056758, 42.9001451], [-72.1057115, 42.9002485], [-72.1059173, 42.9002103]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000029e55a59c70652c0dc0253173a73454017f032c3c60652c0b433f1b336734540a23e6e64c30652c0cc1363f437734540e9d32afac30652c0f3e2c4573b73454029e55a59c70652c0dc0253173a734540",-72.105796525,42.9001777)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.2,3.4,-3.6,3.4,0,EAVE)  # main cottage, front porch north (+v)
    s.roof_gable(-7.2,3.4,-3.6,3.4,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(3.4,8.5,-4.2,3.0,0,2.7)  # east ell, subordinate to cottage
    s.roof_gable(3.4,8.5,-4.2,3.0,2.7,5.0,axis='u',over=0.3)
    F=((-7.2,3.4),(3.4,3.4))
    for u in (-4.6,0.8): s.win(F,(u+7.2)/10.6,1.05,1.0,2.7)
    s.win(F,(-1.9+7.2)/10.6,1.15,0.15,2.75,'door')  # central transomed door
    Bk=((3.4,-3.6),(-7.2,-3.6))
    for u in (-5.2,-1.9,1.4): s.win(Bk,(3.4-u)/10.6,0.95,1.0,2.6)
    W=((-7.2,-3.6),(-7.2,3.4)); s.win(W,0.35,0.9,1.0,2.6); s.win(W,0.7,0.9,1.0,2.6); s.win(W,0.5,0.7,3.7,5.0)
    EF=((3.4,3.0),(8.5,3.0)); s.win(EF,0.3,0.95,0.95,2.55); s.win(EF,0.72,0.95,0.95,2.55)
    EB=((8.5,-4.2),(3.4,-4.2)); s.win(EB,0.35,0.9,0.95,2.5); s.win(EB,0.75,0.9,0.95,2.5)
    EE=((8.5,3.0),(8.5,-4.2)); s.win(EE,0.5,0.9,0.95,2.5); s.win(EE,0.5,0.7,3.5,4.7)
    # full-length north front porch: deck, white columns, shed roof (photo)
    s.box(-7.4,8.6,3.4,5.8,0,0.32,mat='trim')
    for u in (-7.0,-4.4,-1.8,0.8,3.4,6.0,8.3): s.column(u,5.55,0.32,3.05,r=0.11)
    s.roof_shed_v(-7.4,8.6,3.3,5.85,3.55,3.05,over=0.12)
    # small 2nd-floor screened porch at WEST end facing golf course:
    # dark screened panels between white posts, not a solid white tower
    s.box(-7.1,-4.9,3.4,5.6,3.05,3.25,mat='trim')
    s.walls(-7.1,-4.9,3.4,5.6,3.25,4.85,mat='accent')
    for u in (-7.05,-6.0,-4.95): s.column(u,5.55,3.05,4.9,r=0.09)
    for v in (3.5,4.5,5.55): s.column(-7.05,v,3.05,4.9,r=0.09)
    s.roof_gable(-7.1,-4.9,3.4,5.6,4.85,5.7,axis='u',over=0.18)
    for u in (-6.55,-5.45): s.win((( -7.1,5.62),(-4.9,5.62)),(u+7.1)/2.2,0.8,3.4,4.7,mat='trim')
    s.chimney(-1.9,-0.1,5.2,7.3,w=0.85,mat='accent')  # brick/grey, not white trim
    s.band(-7.2,3.4,-3.6,3.4,3.02,3.3,mat='trim',off=0.07)
    s.steps(((-7.4,5.8),(8.6,5.8)),(-1.9+7.4)/16.0,w=2.0,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.7m main (ell 3.0/5.9m, porch roof 3.05-3.55m) from 1.5-story form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
