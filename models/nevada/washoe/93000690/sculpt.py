#!/usr/bin/env python3
"""Veteran's Memorial School (1200 Locust St., Reno).
Evidence: 1949 one-story L-shaped concrete Art Deco/Moderne school, long elevations recessed panels/piers, parapet varying height flat roof, curved canopy over two rounded glass-block piers flanking paired double doors transoms, multi-light steel windows asymmetrical assorted sizes, south+east classroom wings, 1958 annexes non-contributing not modelled (Section 7; photo west entrance).
MATCH: ACCEPT top by distance 8.8 m but footprint fragmented (178 m2 entrance bar; 527/518 m2 adjacent candidates are other wings/annexes); model L-school rooted on top footprint extended to documented L, footprintProblem fragmented-footprint, anchor unverified.
Frame u at 90 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="93000690"; NAME="Veteran's Memorial School"; GERS="e598976f-004f-492c-aeb2-ea1205ec09a0"
ANG=90; EAVE=4.4; TOTAL=5.2
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.72, 0.7, 0.66, 1]; ACCENT=[0.45, 0.24, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-119.79899625, 39.513417149999995)
FOOTPRINTS=[
 {'gersId': 'e598976f-004f-492c-aeb2-ea1205ec09a0', 'version': 2, 'outline': [[-119.7991135, 39.5134571], [-119.7991138, 39.5133777], [-119.798879, 39.5133772], [-119.7988787, 39.5134566], [-119.7991135, 39.5134571]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b212f3ac24f35dc0123356f6b8c14340113235ae24f35dc073ff475cb6c14340849d62d520f35dc08b411658b6c14340257e20d420f35dc02a7524f2b8c14340b212f3ac24f35dc0123356f6b8c14340",-119.79899625,39.513417149999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.87,6.87,-11.08,11.08,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-6.62,6.62,-10.90,-1.74,0.45,4.4)  # south classroom wing
    s.walls(0.00,6.62,-10.90,10.90,0.45,4.4)  # east classroom wing (L)
    s.box(-6.77,6.77,-11.01,-1.63,4.4,5.2,mat='trim')  # parapet cap S wing
    s.box(-0.15,6.77,-11.01,11.01,4.4,5.2,mat='trim')  # parapet cap E wing
    W((-6.62,-10.90),(6.62,-10.90),[0.12, 0.31, 0.5, 0.69, 0.88],1.11,1.56,3.69,'rect')  # front floor 1
    W((6.62,10.90),(-6.62,10.90),[0.12, 0.31, 0.5, 0.69, 0.88],1.06,1.56,3.69,'rect')  # rear floor 1 (documented rhythm)
    W((6.62,-10.90),(6.62,10.90),[0.12, 0.31, 0.5, 0.69, 0.88],1.01,1.56,3.69,'rect')  # side E floor 1
    W((-6.62,10.90),(-6.62,-10.90),[0.12, 0.31, 0.5, 0.69, 0.88],1.01,1.56,3.69,'rect')  # side W floor 1
    W((-6.62,-10.90),(6.62,-10.90),[0.5],1.20,0.45,3.10,'door')  # main entrance front centre
    s.walls(-6.62,6.62,-11.10,-10.90,3.70,4.95,sides='S')  # front parapet
    s.box(-2.12,2.12,-11.15,-10.89,4.90,5.45,mat='trim')  # raised central parapet/scroll panel
    s.roof_shed_v(-3.40,3.40,-12.34,-10.90,3.35,3.7,over=0.2)  # curved entrance canopy (shed approx)
    s.cyl(-2.70,-12.12,0.36,0.45,3.35,mat='trim',seg=10)  # glass-block pier
    s.cyl(2.70,-12.12,0.36,0.45,3.35,mat='trim',seg=10)  # glass-block pier
    s.band(-6.62,6.62,-10.90,10.90,3.98,4.32,mat='trim',off=0.07)  # cornice/frieze band
    s.box(-3.97,3.97,-11.15,-10.97,3.50,4.15,mat='accent')  # sign/marquee band (lettering not modelled)
    s.brackets(((-6.62,-10.90),(6.62,-10.90)),4.35,n=6)  # eave brackets/dentils front
    # stage-5: recessed panel piers, varying parapet
    for _u in (-5.50,-3.50,3.50,5.50):
        s.box(_u-0.25,_u+0.25,-11.15,-10.80,0.45,4.40,mat='trim')  # recessed-panel pier
    s.box(-6.62,-2.50,-11.10,-10.85,4.95,5.55,mat='trim')  # higher parapet run
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4 m, total 5.2 m from Section 7 story count/dimensions + photo proportion; Overture height 2.7978339195251465 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
