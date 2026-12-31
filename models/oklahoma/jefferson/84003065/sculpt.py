#!/usr/bin/env python3
"""Jefferson County Courthouse (84003065), N. Main St., Waurika.
Evidence: 1931 four-story buff brick Art Deco courthouse, approximately square, flat roof, stair-stepped cornice highest centered over front entrance, stepped recessed entryway with inscription, dark-toned brick squares beneath windows, original wood double-sashed 4/4 windows. Photo viewed (corner view, regular grid, stepped parapet).
MATCH: Chosen candidate 0 score 90 point-in-footprint but area 1984m2 merged footprint (square courthouse north + long south extension); modelled approximately-square main block only, merged flag, identity_held for footprint fit. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="84003065"; NAME='Jefferson County Courthouse'; GERS="c391056c-2972-4630-8a46-5491a31fde48"
ANG=0; EAVE=15.0; TOTAL=16.4
WALL=[0.8, 0.7, 0.55, 1]; ROOF=[0.5, 0.47, 0.43, 1]; ACCENT=[0.45, 0.35, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-98.00112439,34.16555187)
FOOTPRINTS=[{'gersId': 'c391056c-2972-4630-8a46-5491a31fde48', 'version': 4, 'outline': [[-98.0011965, 34.1658934], [-98.001336, 34.1658944], [-98.0013429, 34.1652064], [-98.0010586, 34.1652045], [-98.0010579, 34.1652688], [-98.0009748, 34.1652682], [-98.000972, 34.1655456], [-98.0010203, 34.165546], [-98.0010189, 34.165688], [-98.0011583, 34.165689], [-98.0011581, 34.1657089], [-98.0011984, 34.1657092], [-98.0011965, 34.1658934]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a9177c9a138058c0a6cfb3fe3b154140ad1397e3158058c0764b17073c1541403ce58700168058c0828bba7b251541404a181758118058c07653ca6b25154140c2792755118058c04b862d8727154140b0879bf80f8058c0ce082582271541408d0dddec0f8058c094ff24993015414074c872b7108058c0e7fd7f9c30154140638b93b1108058c07aabae43351541409d2743fa128058c04a27124c3515414008686cf9128058c0fc1301f335154140af3374a2138058c0bb5285f535154140a9177c9a138058c0a6cfb3fe3b154140",-98.00112439,34.16555187)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-19,13,6,37,0,EAVE)
    s.box(-19.2,13.2,5.8,37.2,EAVE,15.6,mat='wall')
    # stage-5: model south extension inside merged footprint as low flat-roof annex block (identity still merged-flagged)
    s.walls(-19,-2,-38,6,0,7.0); s.box(-19.2,-1.8,-38.2,6.2,7.0,7.5,mat='wall')
#STAGE2
    Ef=((13,6),(13,37)); Wf=((-19,37),(-19,6)); Nf=((-19,37),(13,37)); Sf=((13,6),(-19,6))
    for h0,h1 in [(1.6,3.6),(5.2,7.4),(8.8,11.0),(12.2,14.2)]:
        for t in (0.12,0.28,0.44,0.56,0.72,0.88):
            s.win(Ef,t,1.2,h0,h1); s.win(Wf,t,1.2,h0,h1); s.win(Nf,t,1.2,h0,h1); s.win(Sf,t,1.2,h0,h1)
    s.win(Ef,0.5,2.4,0.2,3.8,'door')
    Af=((-2,-38),(-2,6)); Aw=((-19,6),(-19,-38))
    for h0,h1 in [(1.4,3.2),(4.2,6.0)]:
        for t in (0.12,0.3,0.5,0.7,0.88): s.win(Af,t,1.1,h0,h1); s.win(Aw,t,1.1,h0,h1)
#STAGE3
    for v,h in [(8.5,15.8),(13,16.1),(18,16.4),(25,16.4),(30,16.1),(34.5,15.8)]:
        s.box(12.7,13.35,v-2.6,v+2.6,15.4,h,mat='wall')  # continuous stepped cornice, highest over entry (east)
    for u,h in [(-16,15.8),(-9,16.1),(-3,16.4),(3,16.1),(10,15.8)]:
        s.box(u-3.4,u+3.4,36.7,37.35,15.4,h,mat='wall'); s.box(u-3.4,u+3.4,5.65,6.3,15.4,h,mat='wall')  # stepped cornice N/S
    s.box(13.0,13.5,18.5,24.5,3.9,4.7,mat='trim')  # inscription panel, lettering not modelled
    for v in (9.7,14.7,19.6,23.4,28.3,33.3):
        for z in (4.35,7.95,11.55): s.box(13.02,13.14,v-0.7,v+0.7,z,z+0.7,mat='accent')  # dark brick squares beneath windows, all floors
    s.steps(Ef,0.5,w=3.4,top=0.6,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.0m/total 16.4m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
