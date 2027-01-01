#!/usr/bin/env python3
""" Westfall Place (US 220, Moorefield).
Evidence: Inventory: c.1860 brick all-stretcher front, stone foundation, standing-seam metal, Greek Revival trabeated entrance temple-form porch, multiple rooflines/extensions several periods, windows removed some. Footprint 303m2 irregular; model main 2-story block + lower side extension, bays inferred 5, labelled.
MATCH: Top candidate score 37.9, dist 2.1m, area 303.7m2, name None, evidence ['dist 2.1m']; flag: multiple extensions; bays inferred.
Frame u at -25 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="85001599"; NAME='Westfall Place'; GERS="bc49c80a-b824-4c32-a047-3deff27c69aa"
ANG=-25; EAVE=7.0; TOTAL=10.0
WALL=[0.57, 0.32, 0.26, 1]; ROOF=[0.48, 0.49, 0.5, 1]; ACCENT=[0.19, 0.23, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-79.00069593333333, 39.017180266666664)
FOOTPRINTS=[
 {'gersId': 'bc49c80a-b824-4c32-a047-3deff27c69aa', 'version': 4, 'outline': [[-79.0006221, 39.0171678], [-79.0005803, 39.0171526], [-79.0005412, 39.0172176], [-79.0007061, 39.0172776], [-79.0007655, 39.0171792], [-79.000861, 39.017214], [-79.0008919, 39.0171627], [-79.0006732, 39.0170831], [-79.0006221, 39.0171678]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e9c946310ac053c0abc5f18d328243406661f48109c053c04c05700e328243403d13f5dd08c053c03375b22f34824340181a99910bc053c0087a032736824340c45dbd8a0cc053c0f21593ed32824340e1b54b1b0ec053c045847f11348243403455e69c0ec053c0049b296332824340f4fe9a070bc053c03be86dc72f824340e9c946310ac053c0abc5f18d32824340",-79.00069593333333,39.017180266666664)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): multiple rooflines differentiated - main
    # two-story Greek Revival block, lower rear extension with cross gable,
    # lower side extension; temple-form porch enlarged, centred on the door,
    # raised deck + balustrade + pediment entablature (per photo); frieze
    # band under main eave. Bays still inferred - held.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing: three stepped volumes, three rooflines ---
    s.walls(-5.5,9.14,-6.72,4.6,0,7.0)      # main block
    s.roof_gable(-5.5,9.14,-6.72,4.6,7.0,9.4,axis='u',over=0.35)
    s.walls(-10.05,-5.5,-5.6,7.2,0,5.9)     # rear/side extension, cross gable
    s.roof_gable(-10.05,-5.5,-5.6,7.2,5.9,7.9,axis='v',over=0.3)
    s.walls(-14.04,-10.05,-4.34,4.82,0,4.2) # lowest side extension
    s.roof_gable(-14.04,-10.05,-4.34,4.82,4.2,6.0,axis='v',over=0.3)
    s.box(-5.68,-5.32,-6.8,7.28,0,7.0,mat='wall')  # junction pier / roof break
    # temple-form porch centred on door (u=1.82)
    s.box(-1.1,4.75,-9.15,-6.72,0,0.75,mat='trim')       # raised deck
    s.box(-1.3,4.95,-9.35,-6.6,4.35,4.7,mat='trim')      # entablature/frieze
    s.roof_gable(-1.3,4.95,-9.35,-6.6,4.7,6.15,axis='v',over=0.15)  # pediment
    # --- openings/features ---
    W(((9.14,-6.72),(-5.5,-6.72)),[0.14,0.36,0.78,0.93],1.05,1.0,3.6)
    W(((9.14,-6.72),(-5.5,-6.72)),[0.14,0.36,0.5,0.78,0.93],1.05,4.3,6.6)
    W(((-5.5,4.6),(9.14,4.6)),[0.2,0.5,0.8],1.0,1.0,3.6)
    W(((-5.5,4.6),(9.14,4.6)),[0.2,0.5,0.8],1.0,4.3,6.6)
    W(((9.14,4.6),(9.14,-6.72)),[0.3,0.7],1.0,1.0,3.6)
    W(((9.14,4.6),(9.14,-6.72)),[0.3,0.7],1.0,4.3,6.6)
    W(((-5.5,-5.6),(-10.05,-5.6)),[0.5],1.0,1.0,3.4)     # extension front
    W(((-5.5,-5.6),(-10.05,-5.6)),[0.5],1.0,4.0,5.5)
    W(((-10.05,7.2),(-5.5,7.2)),[0.5],1.0,1.0,3.4)
    W(((-10.05,-4.34),(-14.04,-4.34)),[0.5],0.95,1.1,3.1)
    W(((-14.04,-4.34),(-14.04,4.82)),[0.35,0.7],0.95,1.1,3.1)
    W(((9.14,-6.72),(-5.5,-6.72)),[0.5],1.7,0.6,3.3,'door')
    W(((9.14,-6.72),(-5.5,-6.72)),[0.5],1.1,3.45,3.9,'arch')  # transom
    for u in (-0.8,1.05,2.6,4.45):
        s.column(u,-8.85,0.75,4.35,r=0.19,mat='trim')
        s.box(u-0.27,u+0.27,-9.12,-8.58,4.05,4.35,mat='trim')
    s.rail(((-0.95,-9.0),(0.35,-9.0)),0.75,1.6,n=5)   # porch balustrade
    s.rail(((3.3,-9.0),(4.6,-9.0)),0.75,1.6,n=5)
    s.steps(((4.75,-9.15),(-1.1,-9.15)),0.5,w=2.8,top=0.75,n=4)
    s.chimney(-3.6,-1.06,7.4,10.0,w=0.95,mat='wall')
    s.chimney(7.39,-1.06,7.4,10.0,w=0.95,mat='wall')
    s.chimney(-7.78,0.8,6.6,8.6,w=0.8,mat='wall')      # extension chimney
    # --- materials/refinement: Greek Revival frieze ---
    s.band(-5.5,9.14,-6.72,4.6,6.45,7.0,mat='trim',off=0.12)
    s.band(-5.5,9.14,-6.72,4.6,0,0.85,mat='trim',off=0.05)
    s.band(-10.05,-5.5,-5.6,7.2,5.5,5.9,mat='trim',off=0.07)
    s.band(-10.05,-5.5,-5.6,7.2,0,0.85,mat='trim',off=0.05)
    s.band(-14.04,-10.05,-4.34,4.82,3.78,4.2,mat='trim',off=0.07)
    s.band(-14.04,-10.05,-4.34,4.82,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories Greek Revival + gable.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
