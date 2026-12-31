#!/usr/bin/env python3
"""Salisbury Academy Building (75000235), Jct. of NH 127 and US 4, Salisbury.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Salisbury Academy Hall: 2.5-story white clapboard 40x30ft ground, upper floors overhang east gable end 10ft on plain posts, 3 doors under overhang with 4-light transoms, medium gable roof boxed cornice returns tar-paper shingles, brick chimney offset toward west gable, large 4-pane double sash, 35ft 1-story shed from NE corner. Photo 1 viewed (side+east overhang).
MATCH: Nearest 8482e250 17.0m score23, rectangle 13.4x23.4m = academy (15.2m incl overhang) merged with 35ft shed inline; junction of NH127/US4. Assumptive identity_held (<=25m, size/form convergence, no name). REJECTED Salisbury Safety Complex/Church name-sim candidates 264/173m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 21deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000235"; NAME="Salisbury Academy Building"; GERS="8482e250-4708-421f-8b1d-e9486701f607"
ANG=21; EAVE=7.0; TOTAL=10.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.3, 0.3, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.714976000,43.380217250)
FOOTPRINTS=[{'gersId': '8482e250-4708-421f-8b1d-e9486701f607', 'version': 2, 'outline': [[-71.71495, 43.380336], [-71.715103, 43.380295], [-71.715002, 43.380098], [-71.714849, 43.38014], [-71.71495, 43.380336]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009d11a5bdc1ed51c0e8be9cd9aeb0454060915f3fc4ed51c089eaad81adb04540c6a4bf97c2ed51c033a31f0da7b0454003250516c0ed51c062f3716da8b045409d11a5bdc1ed51c0e8be9cd9aeb04540",-71.714976000,43.380217250)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.7,6.7,-11.7,11.7
F=((-6.7,11.7),(6.7,11.7))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: documented size inside merged footprint -- main ground floor
    # 40x30ft = 12.2x9.1m (v -11.7..0.5, u -4.55..4.55), upper floors
    # overhang east gable 10ft/3.0m on posts, under-overhang left OPEN.
    s.walls(-4.55,4.55,-11.7,0.5,0,7); s.roof_gable(-4.55,4.55,-11.7,3.5,7,10,axis='v',over=0.4)
    s.walls(-4.55,4.55,0.5,3.5,3.4,7.0)  # overhanging upper floors only
    for seg in (((4.55,-11.7),(4.55,3.5)),((-4.55,3.5),(-4.55,-11.7))):
     for t in (0.14,0.34,0.54,0.74,0.92): s.win(seg,t,1.1,4.3,6.5)
     for t in (0.14,0.34,0.54,0.74): s.win(seg,t,1.1,1.2,3.3)
    for t in (0.22,0.5,0.78):  # 3 doors under overhang, on ground-floor east wall, visible
        s.win(((-4.55,0.5),(4.55,0.5)),t,1.1,0.25,2.65,'door'); s.win(((-4.55,0.5),(4.55,0.5)),t,1.1,2.75,3.25)
    for u in (-4.25,-1.45,1.45,4.25): s.column(u,3.3,0,3.4,0.12)  # plain overhang posts
    s.win(((-4.55,3.5),(4.55,3.5)),0.5,1.1,4.3,6.5)  # overhang gable window
    # Stage-5: shed cut to partial-width NE-corner block beyond overhang
    s.walls(0.6,5.6,3.5,11.7,0,3.2); s.roof_gable(0.6,5.6,3.5,11.7,3.2,5.0,axis='v',over=0.3)
    for t in (0.25,0.55,0.85): s.win(((5.6,3.5),(5.6,11.7)),t,0.9,1.1,2.6)
    s.win(((0.6,11.7),(5.6,11.7)),0.5,1.2,0.2,2.7,'door')
    s.chimney(0,-9.3,8.8,11.0,0.9,mat='accent')  # offset toward west gable
    s.band(-4.55,4.55,-11.7,3.5,6.6,7.0,mat='trim',off=0.08)  # boxed cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
