#!/usr/bin/env python3
"""Watson-Sawyer House (75000373), 502 E. Parker St., Hamburg, Ashley County, Arkansas.
Evidence: 1870 two-storey wooden (oak) rectilinear house, gable roof, eclectic provincial style; symmetrical facade with centered two-storey portico on fluted Doric-capital columns, ribbon woodwork in portico and gable pediments, pairs of shuttered windows flanking portico on both floors, exterior-end chimneys at each gable end, double-paneled entry doors on both floors with sidelights/multi-light transom, wide frieze with paired brackets/drop pendants; 1949 one-storey rear addition. Section 7 read; photo pages viewed.
MATCH: nearest candidate, dist 7.8 m, score 32.2, margin only 4.8 over 397.2 m2 neighbour at 12.6 m, area 295.3 m2; outline main block + north rear addition fits. Assumptive nearest: identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000373"; NAME="Watson-Sawyer House"; GERS="29ff3357-2ef9-41a3-9ef1-9c8545b06d58"
ANG=0; EAVE=6.8; TOTAL=9.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.25, 0.3, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-91.79337141,33.22370326)
FOOTPRINTS=[
 {'gersId': '29ff3357-2ef9-41a3-9ef1-9c8545b06d58', 'version': 4, 'outline': [[-91.7934213, 33.2236172], [-91.7932673, 33.2236197], [-91.7932722, 33.223835], [-91.793409, 33.2238328], [-91.7934062, 33.2237139], [-91.7933874, 33.2237142], [-91.7933859, 33.2236469], [-91.793422, 33.2236464], [-91.7934213, 33.2236172]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cadc216ac7f256c05b69087d9f9c40401e9f35e4c4f256c0e41e01929f9c4040ddf4c2f8c4f256c09f5912a0a69c404088d68a36c7f256c0d4e29d8da69c4040655ccc2ac7f256c08f1436a8a29c4040be03f2dbc6f256c04e53baaaa29c4040e266a7d5c6f256c007ad2c76a09c4040537b116dc7f256c01feffa71a09c4040cadc216ac7f256c05b69087d9f9c4040",-91.79337141,33.22370326)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: two-storey main block (gable ends E/W), one-storey rear addition N
    s.walls(-3.6,9.3,-7.0,7.0,0,6.8)
    s.roof_gable(-3.6,9.3,-7.0,7.0,6.8,9.4,axis='u',over=0.4)
    s.walls(-3.2,9.0,7.0,14.4,0,3.6)
    s.roof_gable(-3.2,9.0,7.0,14.4,3.6,5.2,axis='u',over=0.3)
    # STAGE2 openings/features
    F=((9.3,-7.0),(-3.6,-7.0)); Bk=((-3.6,7.0),(9.3,7.0))
    s.win(F,0.5,1.7,0.25,3.0,'door'); s.win(F,0.5,1.7,3.8,6.4,'door')  # double doors both floors
    for t in (0.13,0.30,0.70,0.87):
        s.win(F,t,1.15,0.9,3.1); s.win(F,t,1.15,4.2,6.4)  # paired windows flanking portico
    for seg in (((9.3,-7.0),(9.3,7.0)),((-3.6,7.0),(-3.6,-7.0))):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,0.9,3.1); s.win(seg,t,1.1,4.2,6.4)
    for t in (0.25,0.55,0.85): s.win(((9.0,14.4),(-3.2,14.4)),t,1.1,1.0,2.9)
    # STAGE3 materials/refinement
    s.box(0.4,5.3,-9.6,-7.0,3.45,3.7,mat='trim')  # portico upper deck
    s.box(0.4,5.3,-9.6,-7.0,6.85,7.15,mat='trim')  # portico roof/entablature
    s.pyramid(2.85,-8.3,2.45,1.3,7.15,8.0,mat='roof')  # portico pediment read
    for u in (0.9,2.2,3.5,4.8): s.column(u,-9.2,0.25,6.85,0.17,mat='trim')  # fluted Doric columns
    s.rail(((0.5,-9.45),(5.2,-9.45)),3.7,4.55,n=10)
    s.band(-3.6,9.3,-7.0,7.0,6.35,6.8,mat='trim',off=0.09)  # wide frieze
    s.brackets(F,6.35,n=12)  # paired brackets read
    s.chimney(9.55,0,5.5,10.0,0.95); s.chimney(-3.85,0,5.5,10.0,0.95)  # exterior-end chimneys
    s.steps(((5.3,-9.6),(0.4,-9.6)),0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
