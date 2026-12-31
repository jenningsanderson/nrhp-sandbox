#!/usr/bin/env python3
"""Waits River Schoolhouse (88002656), Waits River, Orange County, VT.
Evidence: 1914 Waits River Schoolhouse/Grange hall, 2-story 3x3 bay vernacular Colonial Revival, rectangular block hipped roof, central 2-story pavilion front with 1-story single-bay entry porch square posts/clapboard apron/cornice returns, poured concrete+block full basement, rear concrete-block chimney, clapboard walls dark with white trim in photos, standing-seam metal roofs, water table/corner boards/frieze/boxed cornice (Sec.7). Southeast bank seven 2/2 upper (1954) + three oversized 12/12 lower (1931); paired/single 2/2 elsewhere, attic paired in pavilion peak, basement double doors front. Photos 1-4 viewed.
Match: score 39.9, 0.1m from NRHP point, nearest.
Footprint problem: outline 126m2 is main block; pavilion/porch modelled projecting front within/just beyond outline edge.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -40.7 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='88002656'; NAME='Waits River Schoolhouse'; GERS='99070756-38db-4868-8a1e-b9434fca7227'
ANG=-40.7; EAVE=7.0; TOTAL=10.7
WALL=[0.30, 0.25, 0.21]; ROOF=[0.62, 0.64, 0.66]; ACCENT=[0.12, 0.14, 0.16]  # dark clapboard, white trim, dark glass
TEXTURE='clapboard'
ANCHOR=(-72.28549685, 44.091612)
FOOTPRINTS=[
 {'gersId': '99070756-38db-4868-8a1e-b9434fca7227', 'version': 1, 'outline': [[-72.2854811, 44.091541], [-72.2853971, 44.091609], [-72.2855121, 44.091683], [-72.2855971, 44.091615], [-72.2854811, 44.091541]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('0103000000010000000500000012088552451252c01f9f909db70b4640e3b732f2431252c07782fdd7b90b464030078bd4451252c0b24cbf44bc0b464047150f39471252c05969520aba0b464012088552451252c01f9f909db70b4640',-72.28549685,44.091612)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.3,6.3,-5.15,5.15,0,7.0)
    s.roof_hip(-6.3,6.3,-5.15,5.15,7.0,10.4,inset=3.4)
    s.walls(-2.2,2.2,-7.3,-5.15,0,8.4)
    s.roof_gable(-2.2,2.2,-7.3,-4.6,8.4,10.7,axis="v")
    s.box(-1.9,1.9,-8.9,-7.3,0,0.75,mat="trim")
    s.win(((-2.2,-7.3),(2.2,-7.3)),0.42,1.15,0.75,3.15,"door")
    for u in (-1.15,1.15): s.win(((-2.2,-7.3),(2.2,-7.3)),(u+2.2)/4.4,0.95,4.1,6.5)
    for u in (-0.58,0.58): s.win(((-2.2,-7.3),(2.2,-7.3)),(u+2.2)/4.4,0.72,8.75,9.75)  # paired attic windows in pavilion peak
    for u in (-4.6,4.6):
        s.win(((-6.3,-5.15),(6.3,-5.15)),(u+6.3)/12.6,1.15,1.3,3.7); s.win(((-6.3,-5.15),(6.3,-5.15)),(u+6.3)/12.6,1.15,4.3,6.7)
    s.win(((-6.3,-5.15),(6.3,-5.15)),0.5,1.7,0.1,1.35,"door")
    for i in range(7): s.win(((6.3,-5.15),(6.3,5.15)),(i+0.5)/7,0.95,4.55,6.85)
    for v in (-2.9,0,2.9): s.win(((6.3,-5.15),(6.3,5.15)),(v+5.15)/10.3,2.15,1.05,3.65)
    for v in (-3.2,0,3.2):
        s.win(((-6.3,-5.15),(-6.3,5.15)),(v+5.15)/10.3,1.1,1.3,3.7); s.win(((-6.3,-5.15),(-6.3,5.15)),(v+5.15)/10.3,1.1,4.3,6.7)
    for u in (-4.2,-1.4,1.4,4.2):
        s.win(((-6.3,5.15),(6.3,5.15)),(u+6.3)/12.6,1.1,1.3,3.7); s.win(((-6.3,5.15),(6.3,5.15)),(u+6.3)/12.6,1.1,4.3,6.7)
    s.steps(((-2.2,-7.3),(2.2,-7.3)),0.42,w=2.0,top=0.75,n=4)
    s.band(-6.3,6.3,-5.15,5.15,0,0.85,mat="trim",off=0.06)  # concrete basement/water table
    s.band(-6.3,6.3,-5.15,5.15,6.6,7.0,mat="trim",off=0.12)
    for u in (-6.05,6.05):
        for v in (-4.9,4.9): s.box(u-0.2,u+0.2,v-0.2,v+0.2,0,7.0,mat="trim")
    for u in (-1.7,1.7): s.box(u-0.15,u+0.15,-8.85,-8.55,0.75,3.55,mat="trim")  # square porch posts
    s.box(-1.85,1.85,-8.92,-8.62,0.75,1.55,mat="wall")  # clapboard porch apron
    s.box(-2.05,2.05,-9.05,-7.25,3.55,3.9,mat="trim")
    s.roof_gable(-2.05,2.05,-9.05,-7.1,3.9,5.15,axis="v")
    s.chimney(3.8,5.5,0,10.9,w=0.8,mat="trim")  # rear concrete-block exterior chimney stack
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, hipped metal ridge 10.4m; Overture height 10.7m matches total. Pavilion gable to 10.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
