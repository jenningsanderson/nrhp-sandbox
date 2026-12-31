#!/usr/bin/env python3
"""Morrill, John and Ella, House (95 N. Main St., Junction).
Evidence: John and Ella Morrill House (1895), 1.5-story Victorian Gothic cross-wing brick house on native stone foundation, full-height rear extension, main east entry adjacent to projecting octagonal bay opening onto substantial porch with balcony above, scroll-cut bargeboards on roof/dormer eaves, original 2/2 double-hung windows, NE porch, dormers on east roof. Photo 1 viewed. Non-contributing garage SW not modelled.
MATCH: Nearest candidate d104b78e dist 9.5 m, score 30.5, 194 m2, convergent with substantial cross-wing house at NE corner of block facing Main St; 87 m2 candidate 15.5 m away rejected as garage/outbuilding scale. Accepted under nearest<=25 m convergence.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000294"; NAME='Morrill, John and Ella, House'; GERS="d104b78e-ab6c-4a91-bd4f-405a3000f27f"
ANG=0; EAVE=4.8; TOTAL=8.2
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-112.22037055, 38.23814721666667)
FOOTPRINTS=[
 {'gersId': 'd104b78e-ab6c-4a91-bd4f-405a3000f27f', 'version': 2, 'outline': [[-112.2203769, 38.2381148], [-112.2203765, 38.2381022], [-112.22028, 38.2381037], [-112.2202832, 38.2382259], [-112.2204548, 38.2382231], [-112.2204519, 38.2381136], [-112.2203769, 38.2381148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cf92b6a71a0e5cc0c758b78b7a1e4340a51309a61a0e5cc0860d05227a1e4340a0fd4811190e5cc03f479a2e7a1e4340edf6b41e190e5cc0b4c7b02f7e1e4340c20f73ee1b0e5cc06cd333187e1e4340d43549e21b0e5cc0cd5da6817a1e4340cf92b6a71a0e5cc0c758b78b7a1e4340",-112.22037055,38.23814721666667)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-7.6,8.1,-5.2,8.9,0,0.55,mat='trim')
    s.walls(-7.4,2.0,-5.0,8.5,0.55,4.8)  # main/rear block
    s.walls(2.0,7.8,-5.0,8.7,0.55,4.8)  # east cross-wing front
    s.roof_gable(-7.4,2.0,-5.0,8.5,4.8,7.3,axis='v',over=0.35)  # rear cross gable, walls read below
    s.roof_gable(2.0,7.8,-5.0,1.0,4.8,7.6,axis='u',over=0.35)  # steep front (east) gable, south wing
    s.roof_gable(2.0,7.8,1.0,8.7,4.8,7.1,axis='v',over=0.35)  # intersecting gable, east slope carries dormers/porch
    s.cyl(7.6,0.7,1.45,0.55,4.8,seg=8)  # projecting octagonal bay by east entry/porch
    s.cone(7.6,0.7,1.7,4.8,6.0,seg=8)
    s.box(7.8,9.6,1.2,7.6,0.4,0.65,mat='trim')  # porch deck
    s.box(7.8,9.6,1.2,7.6,3.3,3.55,mat='trim')  # balcony deck
    s.roof_shed_u(7.7,9.7,1.1,7.7,5.3,4.7,over=0.12)  # porch/balcony roof
    for v in (1.5,3.6,5.7,7.4):
        s.column(9.35,v,0.65,3.3,0.12); s.column(9.35,v,3.55,4.85,0.11)
    # openings/features

    W(((7.8,1.0),(7.8,8.7)),[0.18],1.2,0.55,3.0,'door')  # east entry onto porch, by octagonal bay
    W(((7.8,1.0),(7.8,8.7)),[0.52,0.84],0.95,1.0,3.1)  # regular 2/2 double-hung, ground floor behind porch
    W(((7.8,-5.0),(7.8,1.0)),[0.3,0.7],0.95,1.0,3.1); W(((7.8,-5.0),(7.8,1.0)),[0.5],0.95,3.9,5.7)
    W(((7.8,-5.0),(7.8,1.0)),[0.5],0.7,6.0,6.9,'gothic')  # triangular attic light in front gable
    W(((2.0,-5.0),(7.8,-5.0)),[0.3,0.7],0.95,1.0,3.1); W(((2.0,-5.0),(7.8,-5.0)),[0.5],0.95,3.9,5.7)
    W(((-7.4,-5.0),(2.0,-5.0)),[0.25,0.6,0.88],0.95,1.0,3.1); W(((-7.4,-5.0),(2.0,-5.0)),[0.4,0.75],0.95,3.9,5.7)
    W(((-7.4,8.5),(-7.4,-5.0)),[0.25,0.55,0.85],0.95,1.0,3.1)
    W(((-7.4,8.5),(7.8,8.7)),[0.2,0.5,0.8],0.95,1.0,3.1); W(((-7.4,8.5),(7.8,8.7)),[0.35,0.7],0.95,3.9,5.7)
    W(((9.0,-0.1),(9.0,1.5)),[0.5],0.85,1.0,3.1)  # octagonal bay window
    # materials/refinement

    s.dormer(7.55,3.4,'E',4.85,w=1.25,h=1.45,depth=1.7)  # dormers on east roof slope, scroll bargeboard gablets
    s.dormer(7.55,6.4,'E',4.85,w=1.25,h=1.45,depth=1.7)
    s.rail(((9.45,1.3),(9.45,7.5)),3.55,4.45,n=14); s.rail(((9.45,1.3),(9.45,7.5)),0.65,1.55,n=14)
    s.chimney(-2.7,1.5,6.4,8.2,0.75,mat='wall'); s.chimney(4.9,6.8,6.2,8.0,0.75,mat='wall')
    s.brackets(((8.15,-5.0),(8.15,1.0)),4.7,n=6); s.brackets(((8.15,1.0),(8.15,8.7)),4.7,n=7)
    s.steps(((9.6,1.2),(9.6,7.6)),0.25,w=1.8,top=0.65,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8 m / total 8.2 m (chimney) from nomination description + photo proportion; Overture height 3.3818798065185547 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
