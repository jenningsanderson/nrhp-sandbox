#!/usr/bin/env python3
"""Jones, Edward L., House (96001474), 5555 N. Casa Blanca Dr., Paradise Valley.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1932 two-story adobe Pueblo/Monterrey Revival, ~2400 sq ft, narrow jogged string of rooms, central two-story block with flat and tiled gable roofs, three one-story wings with parapeted sleeping porches, colored stuccoed adobe walls originally light red, shallow multi-colored tile roof, exposed vigas/trellises, wood casement windows, dove cote with tiled gable at south sleeping porch, chimneys with arched openings and gabled tile caps, two fireplaces. Photo 1 west front viewed; photo 2 interior.
MATCH: Chosen nearest candidate score 21.4, dist 18.6m, area 147.6m2, height 4.4m; margin 17.3 over 1486.7m2 merged sprawl to south (rejected, far larger than 2400sqft house) and jogged 239.8m2 candidate at 37.8m. identity_held: score<34 and footprint long axis E-W contradicts documented N-S axis; modelled documented central-block/wings form on footprint axes, bbox inside footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (footprint axes ~0deg), ranges inside footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96001474"; NAME="Jones, Edward L., House"; GERS="50b70b40-8997-4af5-8d9d-cfb742b5e7f6"
ANG=0.0; EAVE=6.1; TOTAL=7.3
WALL=[0.86, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.24, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-111.938568575,33.51766105)
FOOTPRINTS=[
 {'gersId': '50b70b40-8997-4af5-8d9d-cfb742b5e7f6', 'version': 5, 'outline': [[-111.938475, 33.5176999], [-111.9386628, 33.5176988], [-111.9386621, 33.5176222], [-111.9384744, 33.5176233], [-111.938475, 33.5176999]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
PANEL=[True,1.6]; install_panelization(Builder,PANEL)
PTS=footprint_from_wkb("01030000000100000005000000454772f90ffc5bc03cd285fd43c2404032fe220d13fc5bc0d7964bf443c24040a95f330a13fc5bc07f57ba7141c240408708eef60ffc5bc0e492f47a41c24040454772f90ffc5bc03cd285fd43c24040",-111.938568575,33.51766105)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,w,h0,h1,kind="rect"):
        for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
    # Massing: central two-story block flanked by one-story parapeted wings
    s.walls(-8.2,-3.0,-3.8,3.8,0,3.3)
    s.walls(-3.0,2.2,-3.9,3.9,0,6.1)
    s.walls(2.2,8.2,-3.8,3.8,0,3.3)
    s.roof_gable(-3.0,2.2,-3.9,3.9,6.1,6.82,axis='u',over=0.15)  # shallow tiled gable, not a hip
    for a,b in ((-8.2,-3.0),(2.2,8.2)):
        s.box(a+0.4,b-0.4,-3.4,3.4,3.3,3.38,mat='trim')  # flat wing roof inset
        s.band(a,b,-3.8,3.8,3.3,3.78,mat='wall',off=0.03)  # raised sleeping-porch parapet, flat wings
    # Openings: smaller wood casements, each subdivided into a narrow pair
    def casement(seg,n,h0,h1):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5
        for i in range(n):
            c=(i+0.5)/n
            for d in (-0.21,0.21): s.win(seg,c+d/L,0.34,h0,h1)
    casement(((-8.2,-3.8),(-3.0,-3.8)),3,1.05,2.3); casement(((2.2,-3.8),(8.2,-3.8)),3,1.05,2.3)
    casement(((-8.2,3.8),(-3.0,3.8)),3,1.05,2.3); casement(((2.2,3.8),(8.2,3.8)),3,1.05,2.3)
    casement(((-3.0,-3.9),(2.2,-3.9)),3,1.05,2.3); casement(((-3.0,-3.9),(2.2,-3.9)),3,3.85,5.3)
    casement(((-3.0,3.9),(2.2,3.9)),3,1.05,2.3); casement(((-3.0,3.9),(2.2,3.9)),3,3.85,5.3)
    casement(((-8.2,3.8),(-8.2,-3.8)),3,1.05,2.3); casement(((8.2,-3.8),(8.2,3.8)),3,1.05,2.3)
    s.win(((-3.0,-3.9),(2.2,-3.9)),0.5,1.05,0.1,2.5,'door')
    s.win(((-3.0,3.9),(2.2,3.9)),0.5,1.05,0.1,2.5,'door')
    # Refinement: vigas, trellises over sleeping porches, dove cote, chimneys
    s.brackets(((-8.2,-3.8),(-3.0,-3.8)),3.25,n=6); s.brackets(((2.2,-3.8),(8.2,-3.8)),3.25,n=6)
    s.brackets(((-3.0,-3.9),(2.2,-3.9)),5.95,n=7); s.brackets(((-3.0,3.9),(2.2,3.9)),5.95,n=7)
    for a in (-7.6,2.8):  # light trellis strip on each flat wing roof, set inside parapet
        for i in range(4): s.box(a+i*1.25,a+i*1.25+0.12,-3.0,-1.4,3.82,3.92,mat='trim')
        s.column(a,-1.5,3.38,3.86,0.06); s.column(a+3.9,-1.5,3.38,3.86,0.06)
    s.box(6.9,7.9,-0.5,0.5,3.38,4.3,mat='wall')
    s.roof_gable(6.9,7.9,-0.5,0.5,4.3,4.72,axis='u',over=0.12)  # dove cote tiled gable cap
    for cu in (-1.9,1.3):  # chimneys: arched opening + gabled tile cap within total height
        s.box(cu-0.36,cu+0.36,-0.36,0.36,5.2,7.02,mat='wall')
        s.win(((cu-0.36,-0.36),(cu+0.36,-0.36)),0.5,0.42,6.35,6.95,'arch')
        s.roof_gable(cu-0.42,cu+0.42,-0.42,0.42,7.02,7.3,axis='u',over=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 7.3m from nomination form, photo proportion and Overture height 4.4.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
