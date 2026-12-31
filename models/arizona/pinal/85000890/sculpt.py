#!/usr/bin/env python3
"""Meehan/Gaar House (85000890), 202 W. 1st St., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo looking northwest viewed: one-story square stuccoed-adobe dwelling, south/east orientation, veranda three sides (north infilled stucco addition), wood-shingle pyramidal roof joining shed veranda roof, hipped vent dormers symmetrically on south/east hips, lattice carport west with asphalt shed roof, Bungalow veranda large square concrete slab columns + low perimeter walls, French doors symmetrical east, front door off-center south, casements south/east, chimneys on north/east hips.
MATCH: Point-in-footprint score 90.0, area 302.0m2, 27.6x11.0m diagonal rectangle, margin 56.0 over parallel neighbour; long footprint includes west carport + veranda, core modelled inset with veranda/carport masses inside outline.
Frame: u at 56.0deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000890"; NAME="Meehan/Gaar House"; GERS="4a43111d-881c-4747-ab0b-fade0a18b66f"
ANG=56.0; EAVE=3.5; TOTAL=6.2
WALL=[0.93, 0.87, 0.74, 1]; ROOF=[0.4, 0.3, 0.2, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-111.75477565,32.87705435); CENTER=(3, 0)
FOOTPRINTS=[
 {'gersId': '4a43111d-881c-4747-ab0b-fade0a18b66f', 'version': 1, 'outline': [[-111.7549068, 32.8769787], [-111.754809, 32.8769237], [-111.7546445, 32.87713], [-111.7547423, 32.877185], [-111.7549068, 32.8769787]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000005000000cb619c6450f05bc0f1e489d6407040407e6e68ca4ef05bc02d4b2a093f704040cde671184cf05bc0952bbccb457040401adaa5b24df05bc058c51b9947704040cb619c6450f05bc0f1e489d640704040",-111.75477565,32.87705435)
T,_th=uv_transform(ANG)
F=((-1.0,-3.2),(8.0,-3.2)); Bk=((8.0,5.5),(-1.0,5.5)); Lf=((-1.0,5.5),(-1.0,-3.2)); Rt=((8.0,-3.2),(8.0,5.5))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=NE, v=NW; front SE at v-, east at u+)
    s.walls(-1.0,8.0,-3.2,5.5,0,3.5)  # documented SQUARE core (9.0x8.7), not long gable block
    s.pyramid(3.5,1.15,4.7,4.55,3.5,6.35)  # apex raised so pyramid reads  # wood-shingle PYRAMIDAL roof, single apex, joining shed veranda below
    for i in range(8):  # south+east veranda low walls/decks, panelled, corner-clipped (no shard overlap)
        s.box(-3.2+13.4*i/8,-3.2+13.4*(i+1)/8,-5.5,-3.2,0,0.85,mat='wall')
    s.roof_shed_v(-3.2,10.2,-5.5,-3.2,2.75,3.4,over=0.03)  # shed veranda roof joining pyramid eave
    for i in range(6):
        s.box(8.0,10.2,-3.2+8.7*i/6,-3.2+8.7*(i+1)/6,0,0.85,mat='wall')
    s.roof_shed_u(8.0,10.2,-3.2,5.5,3.4,2.75,over=0.03)
    for i in range(6):  # west lattice carport, panelled shed slabs abutting veranda
        s.box(-10.2,-3.2,-4.2+8.4*i/6,-4.2+8.4*(i+1)/6,2.55,2.78,mat='roof')  # carport shrunk
    # Stage 2: openings + veranda columns (porch legible on front SE elevation)
    s.win(F,0.38,1.1,0.15,2.5,'door')
    for t in (0.12,0.62,0.86):
        s.win(F,t,1.2,1.0,2.6)
    for t in (0.28,0.72):
        s.win(Rt,t,1.35,0.2,2.6,'door')  # symmetrical east French doors
    for t in (0.3,0.65):
        s.win(Bk,t,1.1,1.0,2.5); s.win(Lf,t,1.1,1.0,2.5)
    for u in (-2.8,0.2,3.5,6.8,9.9):
        s.box(u-0.28,u+0.28,-5.75,-5.2,0.85,2.75,mat='trim')  # large square slab columns, south, in opening gaps
    for v in (-2.6,1.15,5.1):
        s.box(9.65,10.2,v-0.28,v+0.28,0.85,2.75,mat='trim')
    for u,v in ((-9.8,-3.8),(-9.8,3.8),(-3.6,-3.8),(-3.6,3.8)):
        s.column(u,v,0,2.55,0.09)
    # Stage 3: documented dormers/chimneys only
    for cu,cv,seg in ((3.5,-2.5,((2.8,-2.5),(4.2,-2.5))),(7.3,1.15,((7.3,0.45),(7.3,1.85)))):  # hipped vent dormers S+E, symmetrical
        s.box(cu-0.7,cu+0.7,cv-0.7,cv+0.7,4.0,4.95,mat='wall'); s.pyramid(cu,cv,0.85,0.85,4.95,5.45)
        s.win(seg,0.5,0.8,4.2,4.8)
    s.chimney(1.0,4.6,4.4,6.3,0.7,mat='wall')  # north hip chimney
    s.chimney(6.8,3.8,4.4,6.2,0.7,mat='wall')  # east hip chimney
    s.steps(((-3.2,-5.5),(10.2,-5.5)),0.42,w=2.0,top=0.85,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.2m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
