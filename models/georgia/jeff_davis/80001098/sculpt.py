#!/usr/bin/env python3
"""Jeff Davis County Courthouse (80001098), Courthouse Sq., Hazelhurst.
Evidence: 1906 Neo-Classical courthouse (W. Chamberlin), stucco over cement block, unusual plan: octagonal pavilions on each corner of rectangular design, double arches mark entry, eastern-feeling central dome (dome windows enclosed in 1975 renovation), non-historic office building also on property. Photos PDF not digitized - text only.
MATCH: score 90.0 point-in-footprint, margin 81.2; 1708.3m2, 32.7x59.5m - long merged rectangle likely courthouse + attached office mass; modelled whole footprint with dome over northern/central block, flagged merged/complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 45deg, main rect U-20.9..11.8 x V-26.3..33.2 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001098"; NAME="Jeff Davis County Courthouse"; GERS="2cb67d60-81d6-44a0-b19a-b210ae139539"
ANG=45; EAVE=7.2; TOTAL=15.2
U0,U1,V0,V1=-20.9,11.8,2,33.2  # stage-5 courthouse block only (31x31m), southern merged office mass omitted
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.24, 0.26, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-82.60061450,31.86255667)
FOOTPRINTS=[
 {'gersId': '2cb67d60-81d6-44a0-b19a-b210ae139539', 'version': 2, 'outline': [[-82.600806, 31.862818], [-82.601012, 31.862629], [-82.600557, 31.862269], [-82.600337, 31.86247], [-82.600481, 31.862583], [-82.600494, 31.862571], [-82.600806, 31.862818]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000664f029b73a654c06f66f4a3e1dc3f403a2009fb76a654c0c8940f41d5dc3f409198a0866fa654c0c95a43a9bddc3f400a65e1eb6ba654c0f7c77bd5cadc3f40a437dc476ea654c0e8154f3dd2dc3f406edc627e6ea654c05f7afb73d1dc3f40664f029b73a654c06f66f4a3e1dc3f40",-82.60061450,31.86255667)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.6,10)
    # octagonal corner pavilions (prisms) at four corners
    import math as _m
    for cu,cv in ((U0+1.2,V1-1.2),(U1-1.2,V1-1.2),(U0+1.2,V0+1.2),(U1-1.2,V0+1.2)):
        pts=[(cu+4.6*_m.cos(_m.radians(22.5+45*k)),cv+4.6*_m.sin(_m.radians(22.5+45*k))) for k in range(8)]
        s.prism(pts,0,8.3,mat='wall',cap='roof')  # projecting in plan beyond corners
        s.cone(cu,cv,4.9,8.3,10.4,seg=8)
    # Stage 2: openings/features
    for t in (0.18,0.34,0.66,0.82):
        s.win(F,t,1.3,1.3,3.6,'arch'); s.win(F,t,1.3,4.5,6.7,'arch')
    for t in (0.44,0.56): s.win(F,t,1.5,0.3,3.9,'arch')  # double-arch entry
    for t in (0.16,0.34,0.50,0.66,0.84):
        s.win(Lf,t,1.2,1.3,3.6,'arch'); s.win(Lf,t,1.2,4.5,6.7,'arch')
        s.win(Rt,t,1.2,1.3,3.6,'arch'); s.win(Rt,t,1.2,4.5,6.7,'arch')
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.2,1.3,3.6,'arch'); s.win(Bk,t,1.2,4.5,6.7,'arch')
    # Stage 3: materials/refinement
    # central eastern dome over main (northern) block, enclosed drum windows
    s.cyl(-4.5,17.6,5.2,9.3,11.7,mat='wall',seg=16)  # centred on courthouse block
    for _a in range(0,360,45):  # enclosed drum windows, legible
        import math as _mm; _x=-4.5+5.25*_mm.cos(_mm.radians(_a)); _y=17.6+5.25*_mm.sin(_mm.radians(_a))
        s.box(_x-0.45,_x+0.45,_y-0.45,_y+0.45,10.0,11.3,mat='accent')
    s.cone(-4.5,17.6,5.9,11.7,14.2,seg=16)
    s.cyl(-4.5,17.6,1.1,14.2,14.9,mat='trim',seg=10)
    s.cone(-4.5,17.6,1.5,14.9,TOTAL+0.9,seg=10)
    s.band(U0,U1,V0,V1,6.8,7.2,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.06)
    s.steps(F,0.5,w=4.2,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 13.5m from nomination stories/form + photo proportion; Overture height 7.314382076263428 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
