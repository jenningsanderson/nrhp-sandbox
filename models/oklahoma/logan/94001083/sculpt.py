#!/usr/bin/env python3
"""Guthrie Armory (94001083), 720 E. Logan, Guthrie.
Evidence: PHOTO-ONLY (Text PDF not digitized): WPA-type native stone armory, long one-story front, central stepped portal block with arched entry and diamond medallion, flanking wings grouped steel windows, corner turret-like piers with small caps, flat/stepped parapet, stone rustication. North-view photo viewed; no Section 7 text available.
MATCH: point-in-footprint score 90 area 1006m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1deg, modelled 38.2x26.3m at centre (-0.0,0.0), front S, eave 6.2m total 8.4m.
Gaps: text not digitized; interior drill-hall roof form inferred flat; label photo-only. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001083"; NAME='Guthrie Armory'; GERS="c0a25017-0a50-4e91-9247-a2d620cce7a8"
ANG=1; EAVE=6.2; TOTAL=8.4; W=38.2; D=26.3; CU=-0.0; CV=0.0
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-97.416911,35.883741)
FOOTPRINTS=[{'gersId': 'c0a25017-0a50-4e91-9247-a2d620cce7a8', 'version': 4, 'outline': [[-97.4167008, 35.8838621], [-97.4171245, 35.8838576], [-97.4171206, 35.8836194], [-97.4166969, 35.883624], [-97.4167008, 35.8838621]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e40dd539ab5a58c042d6ae6422f141401077f52ab25a58c01829ef3e22f141403adf991ab25a58c03a8ec4701af141400e767929ab5a58c0f8fa5a971af14140e40dd539ab5a58c042d6ae6422f14140",-97.416911,35.883741)
T,_th=uv_transform(ANG)
F=((19.1, -13.15), (-19.1, -13.15)); Bk=((-19.1, 13.15), (19.1, 13.15)); Lf=((19.1, -13.15), (19.1, 13.15)); Rt=((-19.1, 13.15), (-19.1, -13.15))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-19.10,19.10,-13.15,13.15,0,6.2)
    s.box(-19.10,19.10,-13.15,13.15,6.2,6.48,mat='roof')  # flat roof/parapet cap
    s.box(-3.82,3.82,-14.75,-13.15,0,8.00,mat='wall')  # central portal block
    for t in (0.08, 0.22, 0.36, 0.64, 0.78, 0.92): s.win(F,t,1.2,0.95,2.95,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.2,0.95,2.95,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.2,0.95,2.95,'rect'); s.win(Rt,t,1.2,0.95,2.95,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((19.1, -13.15), (-19.1, -13.15)),0.5,1.7,0.2,3.0,'arch')  # arched portal entry
    s.win(((19.1, -13.15), (-19.1, -13.15)),0.5,1.0,6.60,7.50,'disc')  # medallion/eagle plaque
    s.box(-19.05,-18.15,-13.10,-12.20,6.20,7.20,mat='wall')  # parapet turret/pier
    s.cone(-18.60,-12.65,0.62,7.20,8.10,seg=8)
    s.box(18.15,19.05,-13.10,-12.20,6.20,7.20,mat='wall')  # parapet turret/pier
    s.cone(18.60,-12.65,0.62,7.20,8.10,seg=8)
    s.box(-19.05,-18.15,12.20,13.10,6.20,7.20,mat='wall')  # parapet turret/pier
    s.cone(-18.60,12.65,0.62,7.20,8.10,seg=8)
    s.box(18.15,19.05,12.20,13.10,6.20,7.20,mat='wall')  # parapet turret/pier
    s.cone(18.60,12.65,0.62,7.20,8.10,seg=8)
    s.band(-19.10,19.10,-13.15,13.15,5.70,6.02,mat='trim',off=0.08)
    s.steps(((19.1, -13.15), (-19.1, -13.15)),0.5,w=2.6,top=0.65,n=4)
    s.column(6.00,-16.00,0,11.0,0.06,mat='accent')  # flagpole
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
