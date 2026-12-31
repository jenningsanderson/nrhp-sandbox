#!/usr/bin/env python3
"""Cox, William, Building (99001068), 501 N. Marshall St., CAsa Grande.
Evidence read/viewed: William Cox Building 1948, Section 7 + photos: one-story cast-concrete commercial building, low parapet around low-pitched gable roof, flat canopy suspended by steel tie rods above large display windows and transomed doors along two streetfronts, multiple tenant entrances (main corner entrance, four on Marshall, one on 4th).
MATCH: chosen GERS score 90.0 dist 0.0m area 552m2 margin 81.9 over next candidate; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 56.8deg, modelled extent 34.8x16.0m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): light concrete palette, low gable behind parapet with lighter roof, thick corner-wrapped canopy with tie rods to parapet, dense display windows/transom bands, four Marshall + corner/4th entrances. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001068"; NAME="Cox, William, Building"; GERS="5932ef32-4606-4fe7-bcd2-7f88416d9eb1"
ANG=56.83; EAVE=4.2; TOTAL=5.3; W=34.8; D=16.0
WALL=[0.91, 0.88, 0.81, 1]; ROOF=[0.63, 0.61, 0.57, 1]; ACCENT=[0.17, 0.20, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-111.7516121,32.8785373)
FOOTPRINTS=[
 {'gersId': '5932ef32-4606-4fe7-bcd2-7f88416d9eb1', 'version': 1, 'outline': [[-111.7515824, 32.8787075], [-111.7517851, 32.8784452], [-111.7516417, 32.878367], [-111.7514391, 32.8786293], [-111.7515824, 32.8787075]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f30f11ed19f05bc0fd9fc37c79704040b087403f1df05bc002aa6ee470704040d4f3c9e51af05bc05c7171546e704040e2db059417f05bc05867c6ec76704040f30f11ed19f05bc0fd9fc37c79704040",-111.7516121,32.8785373)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: light cast-concrete palette, low-pitched gable behind a
    # low parapet, and a thick flat canopy on steel tie rods over a dense
    # display-window / transomed-door rhythm on both streetfronts.
    s.walls(-17.4,17.4,-8.0,8.0,0,EAVE)
    s.band(-17.4,17.4,-8.0,8.0,4.05,4.55,mat='trim',off=0.1)  # low parapet
    s.roof_gable(-16.7,16.7,-7.3,7.3,4.4,TOTAL,axis='u',over=0.15)  # low-pitched gable behind parapet
    # Marshall streetfront (-v): four tenant entrances between display windows
    for t in (0.07,0.27,0.47,0.67,0.87): s.win(((-17.4,-8.0),(17.4,-8.0)),t,3.1,0.65,3.45)
    for t in (0.17,0.37,0.57,0.77,0.96): s.win(((-17.4,-8.0),(17.4,-8.0)),t,1.3,0.12,3.35,'door')
    s.box(-17.4,17.4,-8.22,-7.98,3.45,3.72,mat='trim')  # transom band
    # 4th streetfront (+u): corner entrance + one tenant entrance, displays
    for t in (0.16,0.44,0.72): s.win(((17.4,-8.0),(17.4,8.0)),t,2.9,0.65,3.45)
    for t in (0.03,0.58,0.9): s.win(((17.4,-8.0),(17.4,8.0)),t,1.3,0.12,3.35,'door')
    s.box(16.98,17.62,-8.0,8.0,3.45,3.72,mat='trim')
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((-17.4,8.0),(17.4,8.0)),t,2.4,1.0,3.5)
    for t in (0.3,0.7): s.win(((-17.4,-8.0),(-17.4,8.0)),t,2.2,1.0,3.5)
    # flat canopy on steel tie rods, both streetfronts, corner wrapped
    s.box(-17.6,19.5,-10.15,-8.0,3.72,3.95,mat='trim')
    s.box(17.4,19.5,-8.0,8.2,3.72,3.95,mat='trim')
    s.box(-17.6,19.5,-10.3,-10.12,3.55,3.95,mat='accent')  # canopy fascia edge
    s.box(19.32,19.5,-10.15,8.2,3.55,3.95,mat='accent')
    for u in range(-16,19,4):  # tie rods: canopy edge up to parapet
        s.column(u,-9.95,3.95,4.85,0.045,mat='accent')
        s.box(u-0.05,u+0.05,-9.95,-8.05,4.78,4.88,mat='accent')
    for v in range(-7,9,4):
        s.column(19.3,v,3.95,4.85,0.045,mat='accent')
        s.box(17.45,19.3,v-0.05,v+0.05,4.78,4.88,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.3m from nomination form, photo proportion and Overture height 5.9.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
