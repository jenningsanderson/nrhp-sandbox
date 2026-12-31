#!/usr/bin/env python3
"""Stone Bungalow (85000895), 515 E. 3rd St., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed: small one-story stone Craftsman bungalow, medium-pitched gable with two low shed dormers toward front, porch full length with low stone walls capped concrete, stone stoop/sidewalk walls, porch shed roof open eaves on truncated boxed wood columns on porch walls, stone chimney west facade beside shed carport, front triplet three-over-one wood casements flanking central entry, smaller three-over-one casements elsewhere.
MATCH: Nearest by size convergence: score 25.9 dist 14.1m area 177.6m2 L-shaped 14.5x14.1m vs near-equal-distance 44.9m2 candidate rejected as too small for bungalow+porch; score<34 so identity_held assumptive. Point offset NW of footprint.
Frame: u at -31.3deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000895"; NAME="Stone Bungalow"; GERS="7bd2a906-8983-41b2-a9d3-eff2e7a9094b"
ANG=-31.3; EAVE=3.4; TOTAL=5.6
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.38, 0.3, 0.22, 1]; ACCENT=[0.22, 0.18, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-111.74926872,32.87557142); CENTER=(2, 0)
FOOTPRINTS=[
 {'gersId': '7bd2a906-8983-41b2-a9d3-eff2e7a9094b', 'version': 2, 'outline': [[-111.7491535, 32.8755855], [-111.7492512, 32.8756358], [-111.7492889, 32.8755841], [-111.7493224, 32.8756014], [-111.7493638, 32.8755446], [-111.7492325, 32.8754771], [-111.7491535, 32.8755855]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000007000000c68b8521f2ef5bc008ad872f13704040481f4ebbf3ef5bc0781a7ad5147040405f306e59f4ef5bc0e432c92313704040418af0e5f4ef5bc079aae8b4137040409a739593f5ef5bc03e986fd8117040406c26df6cf3ef5bc0ce7234a20f704040c68b8521f2ef5bc008ad872f13704040",-111.74926872,32.87557142)
T,_th=uv_transform(ANG)
F=((6.0,-7.2),(6.0,6.9)); Bk=((-4.0,6.9),(-4.0,-7.2)); Lf=((-4.0,-7.2),(6.0,-7.2)); Rt=((6.0,6.9),(-4.0,6.9))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=SE depth, v=NE frontage; front SE at u+)
    s.walls(-4.0,6.0,-7.2,6.9,0,3.4)
    s.roof_gable(-4.0,6.0,-7.2,6.9,3.4,5.6,axis='v',over=0.5)  # ridge along frontage
    for i in range(8): s.box(6.0,8.4,-7.2+14.1*i/8,-7.2+14.1*(i+1)/8,0,0.95,mat='wall')  # porch stone wall panelled
    s.roof_shed_u(6.0,8.4,-7.2,6.9,3.2,2.65,over=0.03)  # porch shed roof, single clean slope, no shards
    for i in range(4): s.box(-6.1,-4.0,-7.2+6.2*i/4,-7.2+6.2*(i+1)/4,2.3,2.52,mat='roof')  # west carport panelled
    # Stage 2: openings + boxed porch columns
    s.win(F,0.5,1.15,0.15,2.55,'door')
    for c in (-4.35,4.05):  # triplet three-over-one casements flanking entry, three regular lights each
        for dv in (-0.85,0,0.85): s.win(((6.0,c+dv-0.4),(6.0,c+dv+0.4)),0.5,0.68,1.05,2.65)
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,1.0,1.1,2.5); s.win(Rt,t,1.0,1.1,2.5); s.win(Bk,t,1.0,1.1,2.5)
    for v in (-6.8,-2.35,2.05,6.5):  # boxed columns in gaps between triplets/entry
        s.box(7.95,8.4,v-0.24,v+0.24,0.95,2.65,mat='trim')  # truncated boxed columns on stone wall
    for u,v in ((-5.8,-6.8),(-5.8,-1.4)):
        s.column(u,v,0,2.3,0.09)
    # Stage 3: documented shed dormers + stone chimney only
    for cv in (-3.6,3.4):  # TWO documented low SHED dormers toward front (not gabled)
        s.walls(3.6,5.15,cv-1.1,cv+1.1,3.95,4.85,sides='NES')
        s.roof_shed_u(3.6,5.3,cv-1.1,cv+1.1,5.12,4.85,over=0.03)
        for dv in (-0.55,0.55): s.win(((5.15,cv+dv-0.42),(5.15,cv+dv+0.42)),0.5,0.66,4.12,4.72)
    s.chimney(-4.35,-4.0,2.6,6.1,0.95,mat='wall')  # west stone chimney
    s.box(8.4,10.0,-1.1,1.1,0,0.45,mat='wall')  # stone stoop walls
    s.steps(((8.4,-7.2),(8.4,6.9)),0.5,w=2.0,top=0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
