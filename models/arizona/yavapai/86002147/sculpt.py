#!/usr/bin/env python3
"""Building at 826 North Main Street (86002147), 826 N. Main St., Cottonwood.
Evidence: 1925 cast-block commercial building, 1 story 75x25ft, flat roof parapet, fixed plate glass + transom plate glass, recessed central double 9-light doors, plate-glass display windows, only cast-block commercial building in Cottonwood. Photo viewed.
MATCH: score35.5 dist4.5m; near-tie 2d708e8a 264m2 rejected, dims match chosen 163.8m2. identity confident by dims: 75x25ft form vs 22.9x7.2m footprint; front side inferred south. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.4deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="86002147"; NAME="Building at 826 North Main Street"; GERS="80154800-14a8-47f5-ab4a-8a6017938c66"
ANG=0.4; EAVE=4.6; TOTAL=5.2
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.24, 0.3, 0.32, 1]; TEXTURE="ashlar"
ANCHOR=(-112.02754552,34.74596086)
FOOTPRINTS=[{'gersId': '80154800-14a8-47f5-ab4a-8a6017938c66', 'version': 2, 'outline': [[-112.0274457, 34.7459874], [-112.0276959, 34.7459858], [-112.0276952, 34.745921], [-112.0274451, 34.7459227], [-112.0274457, 34.7459874]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009dfa9babc1015cc0311ddf837c5f4140ee2e06c5c5015cc0e42373767c5f4140659016c2c5015cc02733de567a5f4140debb17a9c1015cc009ec20657a5f41409dfa9babc1015cc0311ddf837c5f4140",-112.02754552,34.74596086)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing
    s.walls(-13.7,9.2,-4.3,2.9,0,EAVE); s.box(-13.7,9.2,-4.3,2.9,EAVE,4.95,mat='roof')
    s.box(-4.2,0.2,-5.1,-4.3,0,0.25,mat='trim'); s.box(-4.3,0.3,-5.2,-4.3,3.9,4.2,mat='trim')
    for u in (-4.0,0.0): s.box(u-0.25,u+0.25,-5.05,-4.55,0.25,3.9,mat='wall')
    # Stage 2: openings/features
    S=((9.2,-4.3),(-13.7,-4.3)); N=((-13.7,2.9),(9.2,2.9)); E=((9.2,-4.3),(9.2,2.9)); Wd=((-13.7,2.9),(-13.7,-4.3))
    W_(S,0.59,1.9,0.25,3.4,'door')
    for t in (0.14,0.32,0.78,0.92): W_(S,t,2.8,0.7,3.2)
    for t in (0.2,0.5,0.8): W_(N,t,1.4,1.2,3.2)
    W_(E,0.5,1.2,1.2,3.2); W_(Wd,0.5,1.2,1.2,3.2)
    # Stage 3: materials/refinement
    s.band(-13.7,9.2,-4.3,2.9,4.35,4.75,mat='trim',off=0.1)
    s.box(-11.0,6.5,-4.5,-4.28,3.45,3.85,mat='accent')
    for u in (-10.5,-6.0,2.5,7.0): s.box(u-0.15,u+0.15,-4.48,-4.3,0,4.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.2m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
