#!/usr/bin/env python3
"""Robert Abell Round Barn (1942), Burnstad vicinity. Evidence read/viewed:
nomination Section 7 + Photos PDF (1986, view to south): sixty-foot diameter,
single story, truncated conical roof in wood shingles, south side opening,
horizontal wood siding bent to shape, dirt floor, no mow. Chosen Overture
footprint is a 72.4 m2 rectangular ML fragment at the NRHP point, far smaller
than the 18.3 m diameter circle (263 m2) - model is the documented circle
rooted at the fragment anchor; footprint fit flagged held-candidate.
Anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002754"; NAME="Robert Abell Round Barn"; GERS="f4795e73-4bc1-435d-8a64-55b79151602a"
ANG=0; EAVE=3.15; TOTAL=6.68
WALL=[0.38, 0.29, 0.21, 1]; ROOF=[0.32, 0.27, 0.22, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-99.47525025,46.376267999999996)
FOOTPRINTS=[
 {'gersId': 'f4795e73-4bc1-435d-8a64-55b79151602a', 'version': 4, 'outline': [[-99.475217, 46.37632], [-99.475304, 46.376312], [-99.475283, 46.376216], [-99.475197, 46.376224], [-99.475217, 46.37632]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000356090f469de58c0556af6402b3047401cea77616bde58c0d28bdafd2a304740115663096bde58c0b01d8cd827304740118aada069de58c033fca71b28304740356090f469de58c0556af6402b304740",-99.47525025,46.376267999999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1 massing: 60 ft diameter round wall, truncated conical roof
    s.cyl(0,0,9.15,0,3.15,mat="wall",seg=36)
    for i in range(36):
        a0=2*math.pi*i/36; a1=2*math.pi*(i+1)/36
        s.B.roof_quad("roof",(s.T(9.5*math.cos(a0),9.5*math.sin(a0)),3.15),
                      (s.T(9.5*math.cos(a1),9.5*math.sin(a1)),3.15),
                      (s.T(2.3*math.cos(a1),2.3*math.sin(a1)),6.55),
                      (s.T(2.3*math.cos(a0),2.3*math.sin(a0)),6.55))
    s.cyl(0,0,2.3,6.5,6.68,mat="roof",seg=24)               # truncated flat top
    # identity: south opening/door, small door seen in 1986 photo (north-west)
    s.win(((-2.2,-9.02),(2.2,-9.02)),0.5,3.4,0.05,2.75,"door")
    s.win(((-7.6,5.05),(-5.2,7.55)),0.5,0.95,0.05,2.15,"door")
    for ang in (35,95,155,215,325):
        a=math.radians(ang); cx,cy=9.15*math.cos(a),9.15*math.sin(a)
        tx,ty=-math.sin(a),math.cos(a)
        s.win(((cx-0.45*tx,cy-0.45*ty),(cx+0.45*tx,cy+0.45*ty)),0.5,0.7,1.75,2.45)
    # materials/refinement: eave plate ring, sill ring, door surround
    s.cyl(0,0,9.28,2.92,3.18,mat="trim",seg=36)
    s.cyl(0,0,9.24,0,0.32,mat="accent",seg=36)
    s.box(-1.95,1.95,-9.32,-9.05,2.75,3.05,mat="trim")

    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for k in range(7):                                       # horizontal bent siding boards
        s.cyl(0,0,9.19,0.45+k*0.42,0.53+k*0.42,mat="accent",seg=36)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Wall 3.15m, truncated cone top 6.68m from 1986 photo proportions vs documented 60 ft diameter.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
