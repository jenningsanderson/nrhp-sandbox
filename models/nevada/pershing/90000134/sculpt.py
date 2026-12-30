#!/usr/bin/env python3
"""US Post Office--Lovelock Main (1938), 390 Main St, Lovelock.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed (p.4 interior mural).
One-story buff brick on raised concrete basement platform, symmetrically
arranged Starved Classical, flat five-bay front facing south on Main St,
entry + flanking window bays recessed with inward-stepping brick courses,
smaller end bays with soldier-course arches only, flat built-up tar roof,
metal coping, double-hung wood sash (3/3 interior bays, 1/1 exterior),
double entry doors + transom, broad entry stair, side windows in Photo 3.
Match: 9af5637e point-in-footprint, 332.9 m2, 19.5x17.0 m, score 90.
Frame u=ESE along front, v=NNE; front -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000134"; NAME="US Post Office--Lovelock Main"; GERS="9af5637e-0438-4f54-a96a-bfbda28a03de"
ANG=-28; EAVE=6.0; TOTAL=6.4
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-118.475306175, 40.1805794)
FOOTPRINTS=[
 {'gersId': '9af5637e-0438-4f54-a96a-bfbda28a03de', 'version': 2, 'outline': [[-118.4751573, 40.1806046], [-118.475359, 40.1806887], [-118.4754551, 40.1805542], [-118.4752533, 40.1804701], [-118.4751573, 40.1806046]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002afd29fa689e5dc0eb40310d1e174440feb627486c9e5dc0dda0acce20174440da4d3adb6d9e5dc0e61368661c1744403b34d18c6a9e5dc0f3b3eca4191744402afd29fa689e5dc0eb40310d1e174440",-118.475306175,40.1805794)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-10,10,-8.8,8.8,0,1.5,mat='trim')  # raised concrete basement platform
    s.walls(-9.75,9.75,-8.5,8.5,1.5,6.0)
    s.box(-9.75,9.75,-8.5,8.5,5.85,6.15,mat='roof')  # flat tar roof
    s.band(-9.75,9.75,-8.5,8.5,6.0,6.35,mat='wall',off=0.1)  # parapet/coping
    W((-9.75,-8.5),(9.75,-8.5),[0.5],1.9,1.6,4.6,'door')  # centre entry
    W((-9.75,-8.5),(9.75,-8.5),[0.28,0.72],1.9,2.1,4.9)  # flanking recessed bays
    W((-9.75,-8.5),(9.75,-8.5),[0.08,0.92],1.3,2.4,4.9)  # smaller end bays
    W((9.75,-8.5),(9.75,8.5),[0.22,0.45,0.68,0.88],1.25,2.2,4.8)  # side windows Photo 3
    W((-9.75,8.5),(-9.75,-8.5),[0.22,0.45,0.68,0.88],1.25,2.2,4.8)
    W((9.75,8.5),(-9.75,8.5),[0.25,0.5,0.75],1.3,2.2,4.8); W((9.75,8.5),(-9.75,8.5),[0.88],1.1,1.6,4.2,'door')  # rear/loading
    for u in (-4.3,0,4.3): s.box(u-1.35,u+1.35,-8.68,-8.52,1.7,5.35,mat='accent')  # recessed brick-course bay frames approx
    s.band(-9.75,9.75,-8.5,8.5,5.35,5.6,mat='trim',off=0.06)  # soldier-course belt
    s.box(-4.6,4.6,-8.66,-8.52,5.55,5.95,mat='trim')  # UNITED STATES POST OFFICE sign band (lettering not modelled)
    s.steps(((-9.75,-8.5),(9.75,-8.5)),0.5,w=4.2,top=1.5,n=7)  # broad entry stair
    s.chimney(-7,6,6.1,7.3,0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/parapet 6.0 m one-story on raised basement from Photos 1-3; total 6.4 m coping.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
