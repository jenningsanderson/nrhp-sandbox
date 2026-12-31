#!/usr/bin/env python3
"""Yuma City Hall (82001660), 181 W. 1st St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Two-story reinforced-concrete city hall, symmetrical massing, plan about 90x40ft, hipped clay-tile roof, bracketed cornice, facade windows discrete but in implied horizontal groupings, string course at bottom of second-story windows, ornament panels between window bands, columned entry projecting slightly. Photo: long two-story facade, tile hip, regular window bands.
MATCH: identity_held: point-in-footprint a1af2080 rejected (John M. Roll US Courthouse, 4240m2, wrong building); reassigned to 2de02bb4 named Old Yuma City Hall 37.6m west, merged 30x46m complex; modelled documented 90x40ft block at its south/front edge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 29.6m at 180.4deg, v depth 45.8m, front facade at +v (front S). Modelled main mass u -15.7..11.5, v 5.9..19.2; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Block trimmed to documented 90x40 ft depth (12.19 m, front-aligned in merged complex); documented ornament panels added between front window bands. Merged-footprint identity remains held.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001660"; NAME="Yuma City Hall"; GERS="2de02bb4-0ec0-4ec4-b423-55118b0f1f37"
ANG=180.42; EAVE=7.0; TOTAL=9.2; W=29.61; D=45.80
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.62, 0.32, 0.24, 1]; ACCENT=[0.4, 0.34, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-114.62165668,32.72570389)
U0,U1,V0,V1=-15.69,11.55,7.02,19.21  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': '2de02bb4-0ec0-4ec4-b423-55118b0f1f37', 'version': 2, 'outline': [[-114.6215057, 32.7259411], [-114.6217254, 32.7259398], [-114.6217251, 32.7258958], [-114.6217489, 32.7258957], [-114.621748, 32.7257756], [-114.6217566, 32.7257756], [-114.621756, 32.7256828], [-114.621792, 32.7256826], [-114.6217914, 32.7255611], [-114.6217642, 32.7255612], [-114.621764, 32.7255256], [-114.6216327, 32.7255261], [-114.6214983, 32.7255269], [-114.6214986, 32.7255649], [-114.6214753, 32.7255651], [-114.6214771, 32.7257732], [-114.6215043, 32.725773], [-114.6215057, 32.7259411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000c4f1d7bfc6a75cc040a951a3eb5c4040ec055559caa75cc0b1ee6998eb5c40408de61258caa75cc0e2a65027ea5c4040bcf4e5bbcaa75cc04de77926ea5c40409e961fb8caa75cc00d1e0137e65c40409ec431dccaa75cc00d1e0137e65c4040e085add9caa75cc086a28a2ce35c4040863aac70cba75cc05c23dd2ae35c4040c8fb276ecba75cc0f9dfa52fdf5c4040b63412fccaa75cc08e9f7c30df5c404021753bfbcaa75cc09434da05de5c4040f32785d4c8a75cc07df20b0ade5c40404141cea0c6a75cc023efc110de5c4040a06010a2c6a75cc01150864fdf5c404065315640c6a75cc03acf3351df5c4040a1ede247c6a75cc01928df22e65c4040b2b4f8b9c6a75cc0efa83121e65c4040c4f1d7bfc6a75cc040a951a3eb5c4040",-114.62165668,32.72570389)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.0)  # documented 90x40 ft block
    s.roof_hip(U0,U1,V0,V1,7.0,9.2,inset=5.2,over=0.32)
    for t in (0.1,0.22,0.34,0.66,0.78,0.9):
        s.win(((U0,V1),(U1,V1)),t,1.05,1.1,3.1,'rect')
        s.win(((U0,V1),(U1,V1)),t,1.05,4.3,6.3,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,1.05,4.3,6.3,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,1.7,0.15,3.3,'door')
    for t in (0.3,0.7):
        s.win(((U0,V0),(U0,V1)),t,1.0,4.3,6.3,'rect')
        s.win(((U1,V1),(U1,V0)),t,1.0,4.3,6.3,'rect')
    for t in (0.25,0.5,0.75): s.win(((U1,V0),(U0,V0)),t,1.0,4.3,6.3,'rect')
    s.band(U0,U1,V0,V1,4.05,4.3,mat='trim',off=0.09)  # string course
    for t in (0.16,0.28,0.72,0.84):  # ornament panels between window bands
        u=U0+(U1-U0)*t; s.box(u-0.85,u+0.85,V1,V1+0.12,3.35,4.0,mat='trim')
    s.band(U0,U1,V0,V1,6.65,7.0,mat='trim',off=0.12); s.brackets(((U0,V1),(U1,V1)),6.65,n=14)
    s.box(-2.0,2.0,V1,V1+1.3,3.55,3.9,mat='trim')
    s.column(-1.7,V1+1.1,0,3.55,0.13); s.column(1.7,V1+1.1,0,3.55,0.13)
    s.steps(((U0,V1),(U1,V1)),0.5,w=3.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.2m from nomination form, story count and photo proportion; Overture height 5.1168060302734375 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
