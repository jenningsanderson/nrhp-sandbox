#!/usr/bin/env python3
"""Greene-Durfee House (83000172), Warwick, Kent County, RI.
Evidence: ca.1780 late Colonial, rectangular 2.5-story gable-roofed timber-framed, brick center chimney stuccoed above roofline, fieldstone foundation, veranda along front (west) and north sides, rear ell (kitchen), clapboard/aluminum siding, main entrance 4-panel Victorian door sidelights/fluted pilasters centre of five-bay west facade, set back behind small wooden commercial structure. Photo ph-1 facing SE: west facade with 2-story veranda/balcony rail, south gable end, large centre chimney.
Match: Chosen de0d361f score 37.9 dist 2.1m area 183.6m2; outline main block + rear ell SE, set back east of candidate 2b4f2c04 (31.1, 8.9m SW) which converges with the small commercial structure in front described in text - explicit rejection as that structure, not the house. b4caa488 (25.8, 14.2m S) neighbour. Identity accepted; veranda within/near footprint west+north.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 64 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000172"; NAME="Greene-Durfee House"; GERS="de0d361f-dc3f-420e-84a4-1251073cafb6"
ANG=64; EAVE=6.2; TOTAL=9.2
WALL=[0.92, 0.91, 0.86]; ROOF=[0.34, 0.33, 0.31]; ACCENT=[0.55, 0.48, 0.42]; TEXTURE="clapboard"
ANCHOR=(-71.37941570, 41.71284937)
FOOTPRINTS=[
 {'gersId': 'de0d361f-dc3f-420e-84a4-1251073cafb6', 'version': 4, 'outline': [[-71.3793787, 41.7127659], [-71.3793414, 41.7128237], [-71.3793928, 41.7128422], [-71.3793571, 41.7128975], [-71.3794756, 41.71294], [-71.3795486, 41.7128269], [-71.3793787, 41.7127659]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000235399bd47d851c01d1abbe93bdb444035c1262147d851c028a897ce3ddb4440a015bdf847d851c0b61ac8693edb44405880006347d851c038f3ab3940db444052e8065449d851c05001309e41db4440870f36864ad851c0c39a6fe93ddb4440235399bd47d851c01d1abbe93bdb4440",-71.37941570,41.71284937)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main u -7.1..6.9 facade west v=8.9, rear ell east v -6.8..-2
    s.walls(-7.1,6.9,-2.0,8.9,0,6.2); s.roof_gable(-7.1,6.9,-2.0,8.9,6.2,9.2,axis="u")
    s.walls(-6.9,0.2,-6.8,-2.0,0,4.6); s.roof_gable(-6.9,0.2,-6.8,-2.0,4.6,6.8,axis="v")
    for u in (-5.6,-2.8,2.8,5.6):
        s.win(((-7.1,8.9),(6.9,8.9)),(u+7.1)/14.0,0.95,3.9,5.9)
    s.win(((-7.1,8.9),(6.9,8.9)),0.5,0.95,3.9,5.9)
    for u in (-5.6,-2.8,2.8,5.6):
        s.win(((-7.1,8.9),(6.9,8.9)),(u+7.1)/14.0,0.95,0.9,2.9)
    s.win(((-7.1,8.9),(6.9,8.9)),0.5,1.3,0.15,2.9,"door")
    for v in (1.0,5.5):
        s.win(((-7.1,-2.0),(-7.1,8.9)),(v+2.0)/10.9,0.9,0.9,2.9); s.win(((-7.1,-2.0),(-7.1,8.9)),(v+2.0)/10.9,0.9,3.9,5.8)  # gable ground+upper
        s.win(((6.9,8.9),(6.9,-2.0)),(v+2.0)/10.9,0.9,0.9,2.9); s.win(((6.9,8.9),(6.9,-2.0)),(v+2.0)/10.9,0.9,3.9,5.8)
    for u in (-5.0,-2.0): s.win(((-6.9,-6.8),(0.2,-6.8)),(u+6.9)/7.1,0.9,0.9,2.8)
    s.chimney(-0.1,3.4,7.9,10.3,w=1.45,mat="accent")  # stuccoed centre chimney
    for u in (-6.6,-3.3,0.0,3.3,6.4): s.column(u,10.6,0,3.3,r=0.12)  # west veranda
    s.box(-7.1,6.9,8.9,10.9,3.3,3.6,mat="trim"); s.rail(((-7.1,10.75),(6.9,10.75)),3.6,4.45,n=15)
    for v in (2.0,5.5,8.9): s.column(8.4,v,0,3.3,r=0.12)  # north veranda return
    s.box(6.9,8.7,-1.0,10.9,3.3,3.6,mat="trim"); s.rail(((8.55,-1.0),(8.55,10.75)),3.6,4.45,n=11)
    s.band(-7.1,6.9,-2.0,8.9,5.95,6.22,mat="trim",off=0.09); s.band(-7.1,6.9,-2.0,8.9,0,0.55,mat="roof",off=0.07)  # fieldstone foundation
    for u in (-6.6,-3.3,0.0,3.3,6.4): s.column(u,10.6,3.6,6.0,r=0.12)  # upper west veranda columns
    s.box(-7.1,6.9,8.9,10.9,6.0,6.25,mat="trim")  # upper veranda roof
    for v in (2.0,5.5,8.9): s.column(8.4,v,3.6,6.0,r=0.12)  # upper north return columns
    s.box(6.9,8.7,-1.0,10.9,6.0,6.25,mat="trim")
    for u in (-0.95,0.95): s.win(((-7.1,8.9),(6.9,8.9)),(u+7.1)/14.0,0.35,0.4,2.7)  # door sidelights
    for u in (-1.35,1.15): s.box(u,u+0.2,8.85,9.05,0.15,3.2,mat="trim")  # fluted pilasters (plain)
    s.box(-1.5,1.5,8.85,9.05,3.2,3.5,mat="trim")  # door entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.2m from 2.5 stories + photo; Overture h4.63 ML under-read (veranda roof).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
