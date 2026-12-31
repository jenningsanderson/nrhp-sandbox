#!/usr/bin/env python3
"""Wirt County Courthouse (Washington St., Elizabeth).
Evidence: 2.5-story Neo-Classical brick courthouse, stone foundation, rectangular with flat-roof 2-story side wings and rear wing, full-height centred portico 4 Ionic columns + pilasters, dentiled pediment with star circle, balcony above entrance, 4/4 sash with stone water table, quoins, hip roof, shed dormers 5 windows each side, rear pediment fanlight, centred cupola with clock each face, balustrade/finials. Photo: portico front, clock cupola.
MATCH: Point-in-footprint + name-sim 1.00 score 115, 427 m2 incl. wings; accepted.
Frame u at 43 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000918"; NAME='Wirt County Courthouse'; GERS="79e0327a-17b7-4c16-a627-16f7762ff19c"
ANG=43; EAVE=8.2; TOTAL=15.5
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-81.39414825, 39.0635364625)
FOOTPRINTS=[
 {'gersId': '79e0327a-17b7-4c16-a627-16f7762ff19c', 'version': 2, 'outline': [[-81.3942025, 39.0634504], [-81.39416, 39.0634147], [-81.3941057, 39.0634536], [-81.3941224, 39.0634677], [-81.3940241, 39.0635382], [-81.3940147, 39.0635303], [-81.3939634, 39.0635671], [-81.3940288, 39.0636221], [-81.3941066, 39.0636875], [-81.394161, 39.0636486], [-81.3941514, 39.0636405], [-81.3942409, 39.0635763], [-81.3942974, 39.0635358], [-81.3942735, 39.0635157], [-81.3942971, 39.0634988], [-81.3942225, 39.0634361], [-81.3942025, 39.0634504]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000018601f9d3a5954c0857588241f8843400c59ddea395954c0f74a0ff91d884340b32a1d07395954c02068603f1f884340bfa7284d395954c019eda7b51f8843407ed5dbb0375954c0fb850d05228843402ba96e89375954c00c67c8c2218843408bb443b2365954c000cd7bf722884340a86b92c4375954c0c466dbc424884340d188e30a395954c0fed478e926884340f4160fef395954c0d5b727a3258843400c2bcbc6395954c0bd19355f25884340b80f2f3e3b5954c07da6a844238843407679292b3c5954c00690ebf0218843407c0bebc63b5954c02b244f4821884340175ae7293c5954c0e9aa8aba208843403b3602f13a5954c0617193ac1e88434018601f9d3a5954c0857588241f884340",-81.39414825,39.0635364625)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-9.5,14.0,-9.2,9.8,0,0.8,mat='trim')
    s.walls(-9.5,8.0,-7.2,8.7,0.8,8.2)  # main block, front u=-9.5 SW
    s.roof_hip(-9.5,8.0,-7.2,8.7,8.2,10.8,inset=4.5,over=0.4)
    s.walls(-9.9,-3.5,-9.2,-7.2,0.8,7.2); s.box(-10.0,-3.4,-9.3,-7.1,7.2,7.5,mat='roof')  # side wing
    s.walls(-9.5,-2.9,8.7,9.8,0.8,7.2); s.box(-9.6,-2.8,8.6,9.9,7.2,7.5,mat='roof')
    s.walls(8.0,14.0,-8.4,9.8,0.8,7.2); s.box(7.9,14.1,-8.5,9.9,7.2,7.5,mat='roof')  # rear wing
    s.box(-12.3,-9.5,-4.6,4.6,0.8,1.3,mat='trim')  # portico
    for v in (-3.8,-1.3,1.3,3.8): s.column(-11.9,v,1.3,7.9,r=0.27)
    s.roof_gable(-12.5,-9.3,-4.9,4.9,7.9,10.0,axis='u',over=0.25,gable='trim')
    s.walls(-1.7,1.7,-1.7,1.7,10.2,13.6); s.pyramid(0,0,1.85,1.85,13.6,15.5)  # raised clock cupola stage 5
    W(((-9.5,-7.2),(-9.5,8.7)),[0.16,0.34,0.66,0.84],1.1,1.4,4.0); W(((-9.5,-7.2),(-9.5,8.7)),[0.16,0.34,0.66,0.84],1.1,4.9,7.7)
    W(((-9.5,-7.2),(-9.5,8.7)),[0.5],1.8,0.8,4.1,'door'); W(((-9.5,-7.2),(-9.5,8.7)),[0.5],1.4,4.7,7.7,'door')
    W(((-12.5,-4.9),(-12.5,4.9)),[0.5],1.0,8.3,9.2,'disc')
    W(((-9.5,-7.2),(8.0,-7.2)),[0.2,0.45,0.7,0.9],1.1,1.4,4.0); W(((-9.5,-7.2),(8.0,-7.2)),[0.2,0.45,0.7,0.9],1.1,4.9,7.7)
    W(((-9.5,8.7),(8.0,8.7)),[0.2,0.45,0.7,0.9],1.1,1.4,4.0); W(((-9.5,8.7),(8.0,8.7)),[0.2,0.45,0.7,0.9],1.1,4.9,7.7)
    W(((14.0,-8.4),(14.0,9.8)),[0.25,0.5,0.75],1.1,1.4,4.0); W(((14.0,-8.4),(14.0,9.8)),[0.5],1.4,0.8,3.8,'door')
    W(((-1.7,-1.7),(-1.7,1.7)),[0.5],1.4,11.6,13.1,'disc')  # clock front
    # Stage-5: wide shed dormers, 5 windows each side (not single-window dormers)
    s.walls(-4.6,2.6,-7.1,-5.1,8.2,9.75); s.roof_shed_v(-4.6,2.6,-7.2,-4.9,9.75,10.35,over=0.12)
    W(((-4.6,-7.1),(2.6,-7.1)),[0.1,0.3,0.5,0.7,0.9],0.85,8.45,9.55)
    s.walls(-4.6,2.6,6.6,8.6,8.2,9.75); s.roof_shed_v(-4.6,2.6,6.4,8.7,10.35,9.75,over=0.12)
    W(((-4.6,8.6),(2.6,8.6)),[0.1,0.3,0.5,0.7,0.9],0.85,8.45,9.55)
    s.band(-9.5,8.0,-7.2,8.7,7.85,8.2,mat='trim',off=0.1)
    s.band(-9.5,8.0,-7.2,8.7,1.15,1.4,mat='trim',off=0.07)
    s.rail(((-10.1,-1.8),(-10.1,1.8)),4.5,5.3,n=8)
    s.steps(((-12.3,-4.6),(-12.3,4.6)),0.5,w=3.2,top=1.3,n=5)
    # Stage-5 judge fixes: wing windows, quoins, pilasters, dentils, balcony
    # brackets, cupola clocks/vents/balustrade/finials, rear paired + fanlight
    W(((-9.9,-9.2),(-9.9,-7.2)),[0.5],1.0,1.4,4.0); W(((-9.9,-9.2),(-9.9,-7.2)),[0.5],1.0,4.9,7.0)
    W(((-9.5,9.8),(-2.9,9.8)),[0.5],1.0,1.4,4.0); W(((-9.5,9.8),(-2.9,9.8)),[0.5],1.0,4.9,7.0)
    W(((-9.9,-9.2),(-3.5,-9.2)),[0.3,0.7],1.0,1.4,4.0); W(((-9.9,-9.2),(-3.5,-9.2)),[0.3,0.7],1.0,4.9,7.0)
    W(((8.0,-8.4),(14.0,-8.4)),[0.3,0.7],1.0,1.4,4.0); W(((8.0,9.8),(14.0,9.8)),[0.3,0.7],1.0,1.4,4.0)
    W(((14.0,-8.4),(14.0,9.8)),[0.18,0.38,0.62,0.82],1.0,4.9,7.0)  # rear paired sets upper
    for v in (-7.0,8.5):  # quoins, front corners: alternating stone blocks
        for i in range(7): s.box(-9.75,-9.35,v-0.35,v+0.35,1.0+i*1.0,1.45+i*1.0,mat='trim')
    for v in (-4.6,-2.6,2.6,4.6): s.box(-9.75,-9.45,v-0.28,v+0.28,1.3,7.9,mat='trim')  # Ionic pilasters
    for v in (-3.8,-1.3,1.3,3.8): s.box(-12.15,-11.65,v-0.34,v+0.34,7.45,7.9,mat='trim')  # capitals
    s.brackets(((-12.4,-4.8),(-12.4,4.8)),7.85,n=16)  # dentil band, pediment
    s.brackets(((-9.6,-7.0),(-9.6,8.5)),8.15,n=20)  # dentiled cornice front
    s.brackets(((-10.2,-1.7),(-10.2,1.7)),4.5,n=4)  # balcony brackets
    s.box(-10.25,-9.5,-1.9,1.9,4.35,4.55,mat='trim')  # balcony slab
    for seg in [((1.7,-1.7),(1.7,1.7)),((-1.7,1.7),(1.7,1.7)),((-1.7,-1.7),(1.7,-1.7))]:
        W(seg,[0.5],1.4,11.6,13.1,'disc')  # clock each elevation
    for seg in [((-1.7,-1.7),(-1.7,1.7)),((1.7,-1.7),(1.7,1.7)),((-1.7,1.7),(1.7,1.7)),((-1.7,-1.7),(1.7,-1.7))]:
        W(seg,[0.5],0.8,10.35,11.25,'arch')  # wooden vent each side
    s.rail(((-2.3,-2.3),(-2.3,2.3)),10.25,11.0,n=8); s.rail(((2.3,-2.3),(2.3,2.3)),10.25,11.0,n=8)
    s.rail(((-2.3,2.3),(2.3,2.3)),10.25,11.0,n=8); s.rail(((-2.3,-2.3),(2.3,-2.3)),10.25,11.0,n=8)
    for du,dv in [(-2.3,-2.3),(2.3,-2.3),(2.3,2.3),(-2.3,2.3)]:
        s.cyl(du,dv,0.16,10.25,11.25,mat='trim',seg=8); s.cone(du,dv,0.24,11.25,11.65,mat='trim',seg=8)  # finials
    # rear pediment + fanlight with keystone
    s.roof_gable(7.6,10.2,-3.2,3.2,7.5,9.4,axis='u',over=0.15,gable='trim')
    W(((10.2,-3.2),(10.2,3.2)),[0.5],1.8,7.7,9.1,'disc')
    W(((14.0,-8.4),(14.0,9.8)),[0.5],1.6,7.6,9.0,'disc')  # fanlight read on rear face
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2 m / total 15.5 m from nomination description + photo proportion; Overture height 8.79513931274414 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
