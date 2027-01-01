#!/usr/bin/env python3
"""Harrisville Grade School (217 W. Main St., Harrisville).
Evidence: 2-story brick school, stone foundation, low hip roof, north projecting wing with triangular pediment on brick pilasters, semicircular 8-light pediment window, dentil cornice, paired entrance doors arched transom + stoop cover, arched 2/2 windows hooded lintels/stone sills, recessed sides 2 arched windows/level, east/west 5 bays with end chimneys, south rear 6 bays, octagonal cupola (1904). Photo north front: pedimented centre, 3 arched windows above entrance.
MATCH: Point-in-footprint score 90, 520 m2 incl. 1904 rear addition; accepted.
Frame u at 89 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96001570"; NAME='Harrisville Grade School'; GERS="96e3de5a-e4de-423d-bb43-85b7a9291c85"
ANG=89; EAVE=7.8; TOTAL=11.6
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-81.053909725, 39.209495662500004)
FOOTPRINTS=[
 {'gersId': '96e3de5a-e4de-423d-bb43-85b7a9291c85', 'version': 4, 'outline': [[-81.0540388, 39.209335], [-81.0537894, 39.2093316], [-81.0537847, 39.2095394], [-81.0538517, 39.2095403], [-81.0538512, 39.2095611], [-81.0539639, 39.2095626], [-81.0539642, 39.2095472], [-81.0540339, 39.2095481], [-81.0540388, 39.209335]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c4ad275f754354c03f74417dcb9a4340c6771849714354c07a02bc60cb9a43409ce16135714354c09a1ce32fd29a43406095664e724354c0d6d86f37d29a43406cb64d4c724354c0c481ebe5d29a4340896a0025744354c07cbb80f2d29a4340e8894226744354c0f47b5171d29a434005589a4a754354c02f38de78d29a4340c4ad275f754354c03f74417dcb9a4340",-81.053909725,39.209495662500004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-18.0,7.3,-10.7,10.8,0,0.8,mat='trim')
    s.walls(-18.0,5.0,-10.7,10.8,0.8,7.8)  # main + 1904 addition, north u=5
    s.roof_hip(-18.0,5.0,-10.7,10.8,7.8,10.0,inset=6.0,over=0.4)
    s.walls(5.0,7.3,-4.9,4.8,0.8,8.6)  # projecting north wing
    s.roof_gable(5.0,7.3,-4.9,4.8,8.6,11.0,axis='u',over=0.3)
    s.cyl(-1.0,0,1.5,9.6,11.0,seg=8); s.cone(-1.0,0,1.8,11.0,11.6,seg=8)  # octagonal cupola
    s.box(7.3,8.3,-1.8,1.8,0.8,3.6,mat='trim'); s.roof_shed_u(7.3,8.4,-1.9,1.9,3.9,3.5,over=0.12)
    W(((7.3,-4.9),(7.3,4.8)),[0.22,0.78],1.1,1.3,3.9,'arch'); W(((7.3,-4.9),(7.3,4.8)),[0.22,0.5,0.78],1.1,4.8,7.5,'arch')
    W(((7.3,-4.9),(7.3,4.8)),[0.5],1.8,0.8,3.9,'door')
    W(((7.3,-4.9),(7.3,4.8)),[0.5],1.9,8.9,10.0,'arch')
    W(((5.0,-10.7),(5.0,-4.9)),[0.3,0.7],1.1,1.3,3.9,'arch'); W(((5.0,-10.7),(5.0,-4.9)),[0.3,0.7],1.1,4.8,7.5,'arch')
    W(((5.0,4.8),(5.0,10.8)),[0.3,0.7],1.1,1.3,3.9,'arch'); W(((5.0,4.8),(5.0,10.8)),[0.3,0.7],1.1,4.8,7.5,'arch')
    W(((-18.0,-10.7),(5.0,-10.7)),[0.14,0.32,0.5,0.68,0.86],1.1,1.3,3.9,'arch'); W(((-18.0,-10.7),(5.0,-10.7)),[0.14,0.32,0.5,0.68,0.86],1.1,4.8,7.5,'arch')
    W(((-18.0,10.8),(5.0,10.8)),[0.14,0.32,0.5,0.68,0.86],1.1,1.3,3.9,'arch'); W(((-18.0,10.8),(5.0,10.8)),[0.14,0.32,0.5,0.68,0.86],1.1,4.8,7.5,'arch')
    W(((-18.0,-10.7),(-18.0,10.8)),[0.14,0.3,0.46,0.62,0.78,0.92],1.1,1.3,3.9,'arch'); W(((-18.0,-10.7),(-18.0,10.8)),[0.14,0.3,0.46,0.62,0.78,0.92],1.1,4.8,7.5,'arch')
    s.band(-18.0,5.0,-10.7,10.8,7.45,7.8,mat='trim',off=0.1)
    s.chimney(-14.0,-10.4,7.0,10.6,w=1.0); s.chimney(1.0,-10.4,7.0,10.6,w=1.0)
    s.chimney(-14.0,10.5,7.0,10.6,w=1.0); s.chimney(1.0,10.5,7.0,10.6,w=1.0)
    s.steps(((8.3,-1.8),(8.3,1.8)),0.5,w=2.4,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8 m / total 11.6 m from nomination description + photo proportion; Overture height 6.803089141845703 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
