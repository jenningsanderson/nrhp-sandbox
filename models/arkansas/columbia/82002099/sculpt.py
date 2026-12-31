#!/usr/bin/env python3
"""Turner, Kate, House (82002099), 709 W. Main St., Magnolia.
Evidence: 1904 Kate Turner House: 2.5-storey horizontal-weatherboard wood frame on brick piers, Queen Anne/Colonial Revival, steep hip roof with cross gable and gabled dormer, NW chamfered projecting bay with imbricated-shingle gable, NE semicircular bay with imbricated second storey terminating in bell-cast cupola above hip roof, one-storey flat-roof wrap-around porch with semicircular portico, round columns on square blocks, full entablature, oval-light door with transom. Section 7 read; embedded photos limited.
MATCH: Score 90.0 point-in-footprint, area 311.7m2, 18.0x17.4m, margin 78.0. Definite.
Frame: u at 0deg from east, W=18.0m D=17.3m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002099"; NAME="Turner, Kate, House"; GERS="015ab4f2-f7a7-42a3-956f-6ac255d65509"
ANG=0; EAVE=7.6; TOTAL=11.2; W=18.0; D=17.3
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-93.24830265,33.26699445)
FOOTPRINTS=[{'gersId': '015ab4f2-f7a7-42a3-956f-6ac255d65509', 'version': 4, 'outline': [[-93.2483992, 33.266916], [-93.2482061, 33.266916], [-93.2482061, 33.2670729], [-93.2483992, 33.2670729], [-93.2483992, 33.266916]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009016c2c5e54f57c0bb63b14d2aa24040bc8ad69be24f57c0bb63b14d2aa24040bc8ad69be24f57c0ee92dd712fa240409016c2c5e54f57c0ee92dd712fa240409016c2c5e54f57c0bb63b14d2aa24040",-93.24830265,33.26699445)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+0.0,v+0.0)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+1.6,W2-1.8,-D2,D2-2.4,0,EAVE)
    s.roof_hip(-W2+1.6,W2-1.8,-D2,D2-2.4,EAVE,TOTAL,inset=5.6,over=0.45)
    s.roof_gable(-W2+1.2,-W2+6.4,-D2+4,D2-1.6,7.9,10.6,axis='v',over=0.3)
    s.cyl(W2-3.4,D2-3.6,3.05,0,7.6,mat='wall',seg=14)
    s.cone(W2-3.4,D2-3.6,3.55,7.6,11.9,mat='roof',seg=14)
    s.prism([(-W2+1.6,D2-2.4),(-W2+4.8,D2-2.4),(-W2+6.2,D2-5.2),(-W2+6.2,D2-8.5),(-W2+1.6,D2-8.5)],0,EAVE,mat='wall')
    # Stage 2: openings/features
    for t in (0.2,0.42,0.68,0.88):
        s.win(Nf,t,1.25,1.15,3.45); s.win(Nf,t,1.25,4.45,6.85)
    s.win(Nf,0.55,1.35,0.3,3.15,'door')
    for side in (Ef,Wf):
        for t in (0.24,0.5,0.76):
            s.win(side,t,1.25,1.15,3.45); s.win(side,t,1.25,4.45,6.85)
    for t in (0.3,0.55,0.8):
        s.win(Sf,t,1.25,1.15,3.45); s.win(Sf,t,1.25,4.45,6.85)
    s.dormer(0.5,D2-4.6,'N',8.15,w=1.5,h=1.6,depth=1.6)
    # Stage 3: materials/refinement
    s.box(-W2+0.4,W2-0.4,D2-2.55,D2+0.15,3.55,3.85,mat='trim')
    s.box(W2-1.95,W2+0.15,-D2+1.5,D2-0.4,3.55,3.85,mat='trim')
    for u in (-7.6,-4.6,-1.6,1.4,4.4,7.4):
        s.column(u,D2-0.35,0.35,3.55,0.17)
    for v in (-5.5,-2.5,0.5,3.5,6.5):
        s.column(W2-0.35,v,0.35,3.55,0.17)
    s.band(-W2+1.6,W2-1.8,-D2,D2-2.4,7.28,7.62,mat='trim',off=0.1)
    s.steps(Nf,0.55,w=3.0,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.2m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
