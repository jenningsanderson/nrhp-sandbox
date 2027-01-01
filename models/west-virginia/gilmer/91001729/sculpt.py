#!/usr/bin/env python3
"""Arbuckle, John E., House (213 Court St., Glenville).
Evidence: 1910 Queen Anne 2.5 story, cut sandstone foundation, common-bond brick veneer, asphalt (orig slate) hipped roof, octagonal tower SE corner high pitched roof+weathervane, fish-scale shingles attic, stone sills/lintels, symmetrical SE facade centre entrance sidelights+transom, arched door/window above to porch roof, 2-story segmental bay opposite tower, gabled dormer Palladian+fish-scale, wrap porch Ionic columns groups of three at entrance, SW segmental bay+dormer, dentiled cornice. Photo viewed front.
MATCH: Top score 110 point-in-footprint name 'Arbuckle House', 162.6 m2, 13.7x12.0 m frame. Accepted high confidence.
Frame u at 42 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="91001729"; NAME='Arbuckle, John E., House'; GERS="8f8b66a0-0bbc-4b9b-8c88-5d70b1caaa99"
ANG=42; EAVE=7.4; TOTAL=12.6
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-80.83527876000001, 38.93514806)
FOOTPRINTS=[
 {'gersId': '8f8b66a0-0bbc-4b9b-8c88-5d70b1caaa99', 'version': 1, 'outline': [[-80.835277, 38.9352364], [-80.835394, 38.9351537], [-80.8353011, 38.9350742], [-80.8352376, 38.9351191], [-80.8351841, 38.9351569], [-80.835277, 38.9352364]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000007786a92d753554c0af038cd3b577434093516518773554c0e01dcf1db377434005b4be92753554c0ac2aea82b0774340ee186888743554c0b72e90fbb1774340e9e802a8733554c07b10a738b37743407786a92d753554c0af038cd3b5774340",-80.83527876000001,38.93514806)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: front = +v
    s.box(-6.2,6.2,-5.2,5.2,0,0.7,mat='trim')
    s.walls(-6.0,6.0,-5.0,5.0,0.7,7.4)
    s.roof_hip(-6.0,6.0,-5.0,5.0,7.4,9.9,inset=4.2)
    s.cyl(5.2,4.2,2.35,0.7,9.2,seg=8)  # octagonal tower
    s.cone(5.2,4.2,2.75,9.2,12.6,seg=8)  # high pitched tower roof
    s.cyl(-5.4,4.4,1.9,0.7,7.4,seg=10)  # segmental bay opposite tower
    s.box(-6.4,6.4,5.0,7.1,3.45,3.7,mat='roof')  # wrap porch roof front
    s.box(6.0,7.6,-5.0,7.1,3.45,3.7,mat='roof')
    # openings/features
    W(((-6.0,5.0),(3.2,5.0)),[0.16,0.5,0.84],1.05,1.2,3.3); W(((-6.0,5.0),(3.2,5.0)),[0.16,0.84],1.05,4.5,6.9)
    W(((-6.0,5.0),(3.2,5.0)),[0.5],1.35,0.7,3.4,'door')
    W(((-6.0,5.0),(3.2,5.0)),[0.5],1.05,4.3,6.9,'arch')
    W(((7.0,2.6),(7.0,5.8)),[0.5],1.0,1.3,3.3); W(((7.0,2.6),(7.0,5.8)),[0.5],1.0,4.6,6.9); W(((7.0,2.6),(7.0,5.8)),[0.5],0.85,7.7,8.8)
    for seg in [((-6.0,-5.0),(-6.0,5.0)),((6.0,5.0),(6.0,-5.0)),((6.0,-5.0),(-6.0,-5.0))]:
        W(seg,[0.28,0.55,0.82],1.0,1.2,3.3); W(seg,[0.28,0.55,0.82],1.0,4.5,6.9)
    s.dormer(-1.4,5.0,'N',7.8,w=1.7,h=1.7); s.dormer(-6.0,0,'W',7.8,w=1.7,h=1.7)
    # materials/refinement
    for u in (-6.1,-3.2,-0.55,0,0.55,2.8,6.2): s.column(u,6.9,0.7,3.45,r=0.14)  # Ionic porch columns, triple at entry
    for v in (-4.5,-1.5,1.5,4.5,6.9): s.column(7.4,v,0.7,3.45,r=0.14)
    s.band(-6.0,6.0,-5.0,5.0,7.05,7.4,mat='trim',off=0.09)
    s.brackets(((-6.0,5.05),(6.0,5.05)),7.05,n=12)
    s.chimney(-3.5,-2.5,8.8,10.6); s.box(5.14,5.26,4.14,4.26,12.6,13.3,mat='trim')  # weathervane post
    s.steps(((-6.0,5.0),(3.2,5.0)),0.5,w=2.0,top=0.7,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/total 12.6 (tower spire) from 2.5 stories+photo; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
