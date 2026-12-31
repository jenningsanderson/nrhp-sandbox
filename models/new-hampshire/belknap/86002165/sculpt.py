#!/usr/bin/env python3
"""Goss, Ossian Wilbur, Reading Room (86002165), 188 Elm St., Laconia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). 1-story red brick L-plan reading room at Elm/Franklin: reading room parallel Franklin with E/W gable ends each dominated by tall triple window (15/15 centre, 6/6 flanks, segmental arch) + small attic window, wing perpendicular south to Franklin with continuous Elm St east facade, shed-roof vestibule-porch on east, 3-sided bay on west, slate gables with brick parapet gable ends, deep box cornices, tall brick chimney on wing rear slope, north facade 3 double 6/6 windows, south gable 3 windows. Photo 1 (east/Elm) viewed.
MATCH: CONFIDENT: score35.2 with margin (next 14.9), dist4.8m, 146.9m2 L/wedge outline at Elm/Franklin corner matching L-plan; unnamed ML footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002165"; NAME="Goss, Ossian Wilbur, Reading Room"; GERS="53a39548-afd5-414f-ad42-35a488e25455"
ANG=-90; EAVE=4.4; TOTAL=7.0
WALL=[0.54, 0.3, 0.24, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-71.466120843,43.549207629)
FOOTPRINTS=[
 {'gersId': '53a39548-afd5-414f-ad42-35a488e25455', 'version': 4, 'outline': [[-71.4661958, 43.5491616], [-71.4660611, 43.5491818], [-71.465989, 43.5491926], [-71.4660123, 43.549274], [-71.4661975, 43.5492462], [-71.4661843, 43.5492002], [-71.4662059, 43.549197], [-71.4661958, 43.5491616]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000015a2e826d6dd51c0091c64ed4ac64540059ceff1d3dd51c07a47d7964bc64540edd286c3d2dd51c0441a70f14bc6454029024125d3dd51c08445459c4ec6454087fe092ed6dd51c0e43911b34dc64540279aacf6d5dd51c074fa30314cc64540f26c4551d6dd51c0d90759164cc6454015a2e826d6dd51c0091c64ed4ac64540",-71.466120843,43.549207629)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    s.walls(-7.3,1.0,-6.0,9.0,0,EAVE)  # reading room, ridge E-W (v)
    s.roof_gable(-7.3,1.0,-6.0,9.0,EAVE,6.9,axis="v",over=0.3)
    s.walls(1.0,5.1,0.5,9.0,0,4.1)  # south wing, ridge N-S (u)
    s.roof_gable(1.0,5.1,0.5,9.0,4.1,6.3,axis="u",over=0.3)
    s.walls(-0.2,3.0,9.0,10.6,0,3.1)  # east vestibule
    s.roof_shed_v(-0.2,3.0,9.0,10.6,3.5,3.0,over=0.18)
    s.prism([(1.6,0.5),(4.6,0.5),(4.1,-1.2),(2.1,-1.2)],0,3.9)  # west bay
    s.pyramid(3.1,-0.35,1.7,1.0,3.9,4.9)
    # --- stage 2 openings
    s.win(((-7.3,9.0),(1.0,9.0)),0.5,3.4,0.9,3.9,'arch')  # east triple (reading room gable)
    s.win(((-7.3,-6.0),(1.0,-6.0)),0.5,3.4,0.9,3.9,'arch')  # west triple
    s.win(((-7.3,9.0),(1.0,9.0)),0.5,0.7,5.2,6.1)
    for t in (0.22,0.5,0.78): s.win(((-7.3,-6.0),(-7.3,9.0)),t,1.7,1.2,3.6)
    s.win(((5.1,9.0),(5.1,0.5)),0.5,0.95,1.3,3.5)
    s.win(((5.1,9.0),(5.1,0.5)),0.2,0.95,1.3,3.5); s.win(((5.1,9.0),(5.1,0.5)),0.8,0.95,1.3,3.5)
    s.win(((-0.2,10.6),(3.0,10.6)),0.5,2.2,0.25,2.9)
    s.win(((1.6,-1.2),(4.6,-1.2)),0.5,1.3,1.1,3.4)
    s.win(((1.0,0.5),(1.0,-6.0)),0.45,1.2,1.2,3.5)
    # --- stage 3 refinement
    s.band(-7.3,1.0,-6.0,9.0,0,0.6,mat='accent',off=0.07)
    s.band(1.0,5.1,0.5,9.0,0,0.6,mat='accent',off=0.07)
    s.band(-7.3,1.0,-6.0,9.0,4.05,EAVE,mat='trim',off=0.12)
    s.band(1.0,5.1,0.5,9.0,3.75,4.1,mat='trim',off=0.12)
    s.chimney(3.2,2.2,5.2,TOTAL,0.95)
    s.steps(((-0.2,10.6),(3.0,10.6)),0.5,w=2.0,top=0.25,n=2)
    s.box(-3.25,-3.05,8.9,9.15,6.4,8.6,mat='accent')  # flagpole on east gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.0m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
