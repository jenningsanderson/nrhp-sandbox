#!/usr/bin/env python3
"""Jackson's Mill (E of Jackson Mill on Rte. 1, Jackson Mill).
Evidence: Jackson's Mill 1837, three-story weatherboarded frame mill 40 ft long by 36 ft 8 in wide, stone foundation open at river end, hand-cut shingle roof stained green, 20 double-sash multi-pane windows, third floor gabled with front hoist doorway and pulley, museum entrance first floor. Photo: white 3-story mill, gable front, regular small windows, stone basement.
MATCH: Name-sim 0.76 dist 13.6 m score 45.3, 171.1 m2 13.5x12.7 m vs nomination 12.2x11.2 m; accepted on name convergence.
Frame u at 102 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72001289"; NAME="Jackson's Mill"; GERS="e215a9c2-790f-4059-a185-ce45bb5a76e2"
ANG=102; EAVE=7.6; TOTAL=11.2
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.42, 0.48, 0.44, 1]; ACCENT=[0.18, 0.21, 0.24, 1]; TEXTURE="siding"
ANCHOR=(-80.46617595, 39.0963089)
FOOTPRINTS=[
 {'gersId': 'e215a9c2-790f-4059-a185-ce45bb5a76e2', 'version': 3, 'outline': [[-80.46612, 39.0963802], [-80.4662638, 39.0963571], [-80.4662319, 39.0962376], [-80.4660881, 39.0962607], [-80.46612, 39.0963802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bd00fbe8d41d54c0b07db72f568c4340c1131f44d71d54c0639ef06d558c434086b652bed61d54c0a1528083518c434081a32e63d41d54c0ee314745528c4340bd00fbe8d41d54c0b07db72f568c4340",-80.46617595,39.0963089)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-6.8,6.8,-6.3,6.3,0,1.1,mat='trim')
    s.walls(-6.8,6.8,-6.3,6.3,1.1,7.6)
    s.roof_gable(-6.8,6.8,-6.3,6.3,7.6,11.2,axis='u',over=0.4)
    for h0,h1 in [(1.8,3.4),(4.4,6.0),(6.5,7.5)]:
        W(((6.8,-6.3),(6.8,6.3)),[0.25,0.75],0.9,h0,h1)
        W(((-6.8,6.3),(-6.8,-6.3)),[0.25,0.5,0.75],0.9,h0,h1)
    W(((6.8,-6.3),(6.8,6.3)),[0.5],1.15,1.1,3.5,'door')
    W(((6.8,-6.3),(6.8,6.3)),[0.5],1.0,8.0,9.8,'door')
    for h0,h1 in [(1.8,3.4),(4.4,6.0)]:
        W(((-6.8,6.3),(6.8,6.3)),[0.18,0.38,0.58,0.8],0.9,h0,h1)
        W(((6.8,-6.3),(-6.8,-6.3)),[0.18,0.38,0.58,0.8],0.9,h0,h1)
    s.band(-6.8,6.8,-6.3,6.3,3.85,4.05,mat='trim',off=0.06); s.band(-6.8,6.8,-6.3,6.3,7.3,7.6,mat='trim',off=0.07)
    s.box(6.8,7.7,-0.18,0.18,9.9,10.15,mat='accent')
    s.steps(((6.8,-6.3),(6.8,6.3)),0.5,w=1.9,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6 m / total 11.2 m from nomination description + photo proportion; Overture height 6.061105251312256 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
