#!/usr/bin/env python3
"""Sibley County Courthouse and Sheriff's Residence and Jail (88003071), 400 Court St. and 319 Park Ave., Gaylord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1916 three-story Neoclassical Revival courthouse 96x100ft, Indiana limestone over concrete/steel, seven bays/side, six two-story Ionic columns + classical pediment/entablature over elevated coursed-stone basement, large two-level glass behind portico, engraved architrave (lettering not modelled), triglyph/circle frieze, sculptured pediment with clock, low dome, slate/ceramic-tile roof (materials list). Sheriff residence/jail separate NE building not in matched footprint.
MATCH: Point-in+name GERS 47610932 score104.8 area764m2, bbox 28.9x28.0m vs documented 29.3x30.5m; margin 84 over emergency-management neighbour. Complex: matched courthouse only.
Chosen GERS 47610932-4a3e-44af-b2a2-3f820ca8e5bb v2 score 104.8 dist 0.0m area 764.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 28.9m at 180deg, v depth 28.0m, front facade at +v, centre offset (0.08,-0.19).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88003071"; NAME="Sibley County Courthouse and Sheriff's Residence and Jail"; GERS="47610932-4a3e-44af-b2a2-3f820ca8e5bb"
ANG=180; EAVE=11.5; TOTAL=14.5; W=28.9; D=28.0; CU=0.08; CV=-0.19
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-94.22063443,44.55613926)
FOOTPRINTS=[
 {'gersId': '47610932-4a3e-44af-b2a2-3f820ca8e5bb', 'version': 2, 'outline': [[-94.2204535, 44.5560325], [-94.2204544, 44.5562405], [-94.2204993, 44.5562404], [-94.2204994, 44.5562675], [-94.2207645, 44.5562669], [-94.2207644, 44.5562448], [-94.2208173, 44.5562447], [-94.2208165, 44.556036], [-94.2207497, 44.5560361], [-94.2207496, 44.5560145], [-94.2205222, 44.5560149], [-94.2205223, 44.5560323], [-94.2204535, 44.5560325]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007b32ffe81b8e57c0ae81ad122c4746409890c5ec1b8e57c0f81a82e3324746409e9218a91c8e57c0635babe23247464068f283a91c8e57c0f12900c6334746408ae76c01218e57c074acf7c033474640bf870101218e57c0f8489407334746400679e2de218e57c06389bd0633474640b37a87db218e57c007b309302c474640848659c3208e57c09c72e0302c474640ba26eec2208e57c008cdae7b2b474640b04225091d8e57c05bcb097f2b4746407aa290091d8e57c0840200112c4746407b32ffe81b8e57c0ae81ad122c474640",-94.22063443,44.55613926)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.3,U1+0.3,V0-0.3,V1+0.3,EAVE,EAVE+0.5,mat='roof')
    s.cyl(0,0,4.6,EAVE+0.4,EAVE+1.3,mat='wall',seg=16); s.cone(0,0,4.8,EAVE+1.3,TOTAL,seg=16)
    # south portico: 6 Ionic columns + pediment
    for i in range(6):
        u=-7.5+i*3.0; s.column(u,V1+1.6,2.6,9.6,0.42)
    s.box(-9.6,9.6,V1-0.2,V1+2.1,9.6,10.5,mat='trim')
    s.prism([(-9.6,V1+2.1),(9.6,V1+2.1),(0,V1+2.1)],10.5,10.55,mat='trim')
    s.box(-9.6,9.6,V1+1.85,V1+2.1,10.5,12.1,mat='wall')
    s.win(F,0.5,1.1,10.9,11.9,'disc')  # pediment clock
    s.win(F,0.5,2.0,0.4,3.4,'door')
    for t in (0.1,0.24,0.38,0.62,0.76,0.9):
        s.win(F,t,1.5,3.2,6.2); s.win(F,t,1.5,6.8,9.4); s.win(F,t,1.1,0.7,2.3)
        s.win(Bk,t,1.5,3.2,6.2); s.win(Bk,t,1.5,6.8,9.4)
    for seg in (Lf,Rt):
        for t in (0.12,0.27,0.42,0.58,0.73,0.88):
            s.win(seg,t,1.4,3.2,6.2); s.win(seg,t,1.4,6.8,9.4); s.win(seg,t,1.0,0.7,2.3)
    s.band(U0,U1,V0,V1,2.45,2.75,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,10.9,11.5,mat='trim',off=0.1)
    s.steps(F,0.5,w=4.5,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 14.5m from nomination storeys/form + photo proportion; Overture height 7.234829425811768 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
