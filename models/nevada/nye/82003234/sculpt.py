#!/usr/bin/env python3
"""Masterson, Dr. J. R., House (Ohio Ave. and 2nd St., Tonopah).
Evidence: 1908 large 2.5-story stone/frame, square plan 35ft/side, steep truncated-pyramid roof (standing-seam metal over wood shingles), four large hipped dormers one per slope each one double-hung window, plastered stone walls, inset 2-story NE veranda enclosed c.1914/1923 with multi-light casements, smaller enclosed rear porch, exterior wood stairs, 1-over-1 double-hung windows (survey+photo oblique NW viewed).
MATCH: Nearest 13.0m assumptive, 121m2 vs documented 114m2; alternatives 173/126m2 farther.
Frame u at 87.69 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.55..6.55 m, V -4.60..4.60 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003234"; NAME='Masterson, Dr. J. R., House'; GERS="1b63fe0a-ca30-4622-b198-3e6df8367283"
ANG=87.69; EAVE=7.0; TOTAL=11.0
U0,U1,V0,V1=-6.55,6.55,-4.60,4.60
WALL=[0.68, 0.6, 0.5, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.52, 0.46, 0.4, 1]; TEXTURE="stucco"
ANCHOR=(-117.2376785, 38.06908850000001)
FOOTPRINTS=[
 {'gersId': '1b63fe0a-ca30-4622-b198-3e6df8367283', 'version': 4, 'outline': [[-117.237623, 38.069146], [-117.237728, 38.069149], [-117.237734, 38.069031], [-117.237629, 38.069028], [-117.237623, 38.069146]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c1711937354f5dc01a53b0c6d9084340fc5580ef364f5dc08bc6dadfd90843406dc9aa08374f5dc081b4ff01d608434032e54350354f5dc01041d5e8d5084340c1711937354f5dc01a53b0c6d9084340",-117.2376785,38.06908850000001)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.6,mat='accent'); s.walls(U0,U1,V0,V1,0.6,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=0.5)
    #2
    for seg in (F,B,L,R):
     W(seg,[0.28,0.72],1.0,1.3,3.1); W(seg,[0.28,0.72],1.0,4.3,6.1)
    s.dormer(0,V0+1.0,'S',EAVE+0.5,2.05,2.0,depth=2.2); s.dormer(0,V1-1.0,'N',EAVE+0.5,2.05,2.0,depth=2.2)
    s.dormer(U0+1.0,0,'W',EAVE+0.5,2.05,2.0,depth=2.2); s.dormer(U1-1.0,0,'E',EAVE+0.5,2.05,2.0,depth=2.2)  # stage-5: large dormers
    s.walls(U1-3.2,U1,V0,V0+3.2,0,EAVE,sides='SE',mat='accent')  # stage-5: glazed veranda, not pale slab
    W(F,[0.5],1.2,0.6,2.9,'door')
    #3
    s.band(U0,U1,V0,V1,3.45,3.65); s.band(U0,U1,V0,V1,EAVE-0.3,EAVE-0.05); s.chimney(U0+1.4,V1-1.4,EAVE+1.2,TOTAL+0.4,0.8,mat='accent')

    # stage 5 fix: glazed two-story veranda, exterior stair, rear porch
    for _h0,_h1 in [(0.7,3.05),(3.9,6.25)]:
        s.win(((U1-3.2,V0),(U1,V0)),0.5,2.55,_h0,_h1,mat='roof')
        s.win(((U1,V0),(U1,V0+3.2)),0.5,2.55,_h0,_h1,mat='roof')
    s.column(U1-0.15,V0-0.05,0,EAVE,0.20,mat='trim'); s.band(U1-3.2,U1,V0,V0+3.2,3.32,3.58,mat='trim',off=0.12)
    for _i in range(9):
        s.box(U1+0.08,U1+1.05,V0+3.35+_i*0.34,V0+3.69+_i*0.34,0,0.38*(_i+1),mat='trim')
    s.rail(((U1+1.05,V0+3.35),(U1+1.05,V0+6.4)),1.0,4.35,n=9)
    s.walls(U0,U0+3.0,V1-2.2,V1,0,3.1,sides='NW',mat='accent'); s.roof_shed_v(U0,U0+3.0,V1-2.2,V1,3.1,3.55)
    s.win(((U0,V1),(U0+3.0,V1)),0.5,1.6,0.9,2.7,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 stories; heights photo-proportion inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
