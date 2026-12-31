#!/usr/bin/env python3
"""Myton Presbyterian Church (225 E 100 S, Myton).
Evidence: Myton Presbyterian Church (1914), Carpenter Gothic frame, front-gabled rectangular chapel 55x30 ft with 12x12 ft square tower at SW corner (entrance, double door + transom), large leaded Gothic window, 1/1 double-hung windows, white weatherboard, concrete foundation; 1967 moved cottage manse + hyphen and c.1990 rear shed addition modelled as lower north/east volumes. Photos in Text PDF viewed (Photos PDF not digitized). Contributing outhouse not modelled.
MATCH: Nearest candidate 59720df5 dist 8.4 m, score 31.6, 330 m2 L-plan: south leg is chapel+tower, north/east leg the manse/hyphen/rear addition complex - size/orientation convergent, no rival within 39 m. Accepted as merged complex footprint, identity held for the merged trace.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001638"; NAME='Myton Presbyterian Church'; GERS="59720df5-040b-4319-8969-bae0ca4d6859"
ANG=0; EAVE=4.5; TOTAL=12.4
WALL=[0.95, 0.94, 0.91, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-110.05953844999999, 40.193690333333336)
FOOTPRINTS=[
 {'gersId': '59720df5-040b-4319-8969-bae0ca4d6859', 'version': 2, 'outline': [[-110.0594568, 40.193806], [-110.0596438, 40.1938029], [-110.0596357, 40.1935669], [-110.0595178, 40.19357], [-110.0595259, 40.1936973], [-110.0594507, 40.1936989], [-110.0594568, 40.193806]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000097e1e423ce835bc061e28fa2ce184440309a3a34d1835bc05baf8e88ce184440244b4112d1835bc0478bd8ccc6184440e921bf23cf835bc04dbed9e6c6184440f570b845cf835bc06869b812cb1844405b0e4f0ace835bc0b6622420cb18444097e1e423ce835bc061e28fa2ce184440",-110.05953844999999,40.193690333333336)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-8.6,2.1,-13.9,1.1,0,0.45,mat='trim')
    s.walls(-8.3,1.8,-13.6,0.8,0.45,4.5)  # chapel, front gable south
    s.walls(-8.3,-4.7,-13.6,-10.0,0.45,9.3)  # 12x12 ft SW tower, raised/sharpened
    s.roof_gable(-8.3,1.8,-13.6,0.8,4.5,7.6,axis='v',over=0.35)  # steep chapel gable, 55x30 ft
    s.pyramid(-6.5,-11.8,2.05,2.05,9.3,12.4)  # steep tower cap
    s.walls(-9.0,1.1,0.8,12.4,0.3,2.8)  # rear shed addition, subordinate (merged L trace flagged)
    s.roof_shed_v(-9.0,1.1,0.8,12.4,3.9,3.0,over=0.25)
    s.walls(1.1,7.5,0.9,12.8,0.3,2.9)  # manse cottage east, subordinate
    s.roof_gable(1.1,7.5,0.9,12.8,2.9,4.3,axis='v',over=0.3)
    # openings/features

    W(((-8.3,-13.6),(-4.7,-13.6)),[0.5],1.7,0.45,3.0,'door')  # tower double door
    W(((-8.3,-13.6),(-4.7,-13.6)),[0.5],1.7,3.1,3.65)  # four-lite transom
    W(((-4.7,-13.6),(1.8,-13.6)),[0.5],2.5,1.1,5.4,'gothic')  # large diamond-pattern Gothic window, south gable
    # west bank of five 1/1 + shorter + pair (regular rectangles); east mirrors it
    W(((-8.3,-10.0),(-8.3,0.8)),[0.1,0.2,0.3,0.4,0.5],0.82,1.35,3.55)
    W(((-8.3,-10.0),(-8.3,0.8)),[0.64],0.82,1.9,3.55); W(((-8.3,-10.0),(-8.3,0.8)),[0.8,0.94],0.82,1.35,3.55)
    W(((1.8,-13.6),(1.8,0.8)),[0.18,0.27,0.36,0.45,0.54],0.82,1.35,3.55)
    W(((1.8,-13.6),(1.8,0.8)),[0.68],0.82,1.9,3.55); W(((1.8,-13.6),(1.8,0.8)),[0.84,0.96],0.82,1.35,3.55)
    # louvered vents on all tower walls + open belfry openings above
    for seg in [((-8.3,-13.6),(-8.3,-10.0)),((-8.3,-13.6),(-4.7,-13.6)),((-4.7,-10.0),(-4.7,-13.6)),((-4.7,-10.0),(-8.3,-10.0))]:
        W(seg,[0.5],0.95,4.7,6.3); W(seg,[0.5],1.35,7.2,8.9,'gothic')
    W(((7.5,0.9),(7.5,12.8)),[0.3,0.65],1.1,1.0,2.6); W(((1.1,12.8),(7.5,12.8)),[0.5],1.0,0.3,2.4,'door')
    W(((-9.0,0.8),(-9.0,12.4)),[0.35,0.7],1.1,1.0,2.6)
    # materials/refinement

    s.band(-8.3,-4.7,-13.6,-10.0,6.55,6.8,mat='trim',off=0.09)
    s.band(-8.3,-4.7,-13.6,-10.0,9.02,9.3,mat='trim',off=0.09)
    s.band(-8.3,1.8,-13.6,0.8,4.28,4.5,mat='trim',off=0.07)
    s.box(-6.58,-6.42,-11.88,-11.72,12.35,12.85,mat='trim')  # tower finial, seated on cap
    s.steps(((-8.3,-13.6),(-4.7,-13.6)),0.5,w=2.0,top=0.45,n=3)
    s.brackets(((-8.6,-13.6),(2.1,-13.6)),4.45,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.5 m / total 12.4 m (tower cap) from nomination description + photo proportion; Overture height 4.271609306335449 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
