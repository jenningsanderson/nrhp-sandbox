#!/usr/bin/env python3
"""White House (85000899), 901 N. Morrison, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized) + Period Revival addendum naming White House Tudor half-timber/stucco main gables, photo looking northwest viewed: one-story irregular Tudor Revival, steep double-pitched roof bellcasting over front porch, offset gable south face with chimney between wing and main, adjacent wing gable end shiplap, three north/south gables half-timbered stucco with vertical board framing, porch roof on three pairs flared wood posts on concrete porch, two rear hip-roof wings making U with large three eight-light windows, south wing side entry double step, triangular dormer between additions filled with AC.
MATCH: Nearest score 32.0 dist 8.0m area 126.0m2 12.6x10.0m height 10.2 in Overture (steep roof signal), margin 8.3; score<34 identity_held assumptive. Rear U wings modelled inside rectangle east strip; footprint may be main block only.
Frame: u at -0.4deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000899"; NAME="White House"; GERS="e9dcc96b-a51d-4ce9-b0aa-409701009d82"
ANG=-0.4; EAVE=3.6; TOTAL=6.8
WALL=[0.95, 0.92, 0.84, 1]; ROOF=[0.36, 0.28, 0.2, 1]; ACCENT=[0.24, 0.18, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-111.7469244,32.88188702); CENTER=(0, 0)
FOOTPRINTS=[
 {'gersId': 'e9dcc96b-a51d-4ce9-b0aa-409701009d82', 'version': 1, 'outline': [[-111.7468569, 32.881932], [-111.7469913, 32.8819327], [-111.7469919, 32.881842], [-111.7468575, 32.8818414], [-111.7468569, 32.881932]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000005000000af12e280ccef5bc0dfa5d425e370404061f998b4ceef5bc0f1e2b32be37040401f381db7ceef5bc09f1edb32e07040406e516683ccef5bc022a1d22de0704040af12e280ccef5bc0dfa5d425e3704040",-111.7469244,32.88188702)
T,_th=uv_transform(ANG)
F=((-6.3,-5.0),(-6.3,5.0)); Bk=((6.3,5.0),(6.3,-5.0)); Lf=((-6.3,-5.0),(6.3,-5.0)); Rt=((6.3,5.0),(-6.3,5.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: cross-gable massing (u=east, v=north; front west/south porch)
    s.walls(-1.0,3.2,-5.0,5.0,0,3.6)  # main block west of rear U courtyard
    s.roof_gable(-1.0,3.2,-5.0,5.0,3.6,6.6,axis='u',over=0.35)  # steep main gable, panelled, clipped at wings  # steep main roof, bellcast eave read
    s.walls(-6.3,-1.0,-5.0,0.5,0,3.5)  # offset south-west gable wing
    s.roof_gable(-6.3,-1.05,-5.0,0.5,3.5,5.95,axis='u',over=0.2)  # offset SW gable abutting main valley  # cross gable not collapsed
    s.walls(-6.3,-1.5,0.5,5.0,0,3.4)  # adjacent north-west wing
    for i in range(4): s.roof_gable(-6.3,-1.5,0.5+4.5*i/4,0.5+4.5*(i+1)/4,3.4,5.55,axis='v',over=0.03)  # NW wing gable panelled/clipped
    s.walls(3.2,6.3,-5.0,-2.2,0,3.1); s.roof_hip(3.2,6.3,-5.0,-2.2,3.1,4.5,inset=1.3,over=0.25)  # rear south hip wing
    s.walls(3.2,6.3,2.2,5.0,0,3.1); s.roof_hip(3.2,6.3,2.2,5.0,3.1,4.5,inset=1.3,over=0.25)  # rear north hip wing
    for i in range(6): s.box(-6.3+7.8*i/6,-6.3+7.8*(i+1)/6,-6.35,-5.0,0,0.45,mat='trim')  # porch panelled
    s.roof_shed_v(-6.3,1.5,-6.35,-5.0,2.85,3.45,over=0.03)  # bellcast porch slope, clean  # bellcast porch roof
    # Stage 2: openings + flared porch posts
    s.win(F,0.28,1.15,0.15,2.55,'door')
    for t in (0.55,0.82):
        s.win(F,t,1.25,1.0,2.6)
    for t in (0.18,0.45,0.72):
        s.win(Lf,t,1.3,1.0,2.65); s.win(Rt,t,1.3,1.0,2.65)
    for t in (0.22,0.78):
        s.win(Bk,t,2.0,1.0,2.7)  # large rear-wing windows
    for u in (-5.7,-2.6,0.6):
        s.box(u-0.16,u+0.16,-6.35,-6.02,0.45,2.85,mat='trim')  # paired flared posts read as boxed pairs
        s.box(u+0.28,u+0.56,-6.35,-6.02,0.45,2.85,mat='trim')
    # Stage 3: half-timber gable framing, chimney, dormer
    for v,h in ((-4.4,4.15),(-3.3,4.95),(-2.25,5.55),(-1.2,4.95),(-0.1,4.15)):
        s.box(-6.5,-6.3,v-0.1,v+0.1,3.5,h,mat='accent')  # half-timber verticals following SW gable triangle
    for v in (1.2,2.75,4.3):  # NW gable-end half-timber + shiplap horizontals
        s.box(-6.5,-6.3,v-0.1,v+0.1,3.4,4.9,mat='accent')
    for h in (3.75,4.15,4.55): s.box(-6.48,-6.32,0.6,4.9,h,h+0.12,mat='trim')
    for u,h in ((-0.4,4.6),(1.1,5.9),(2.6,4.6)):  # south main gable half-timber
        s.box(u-0.1,u+0.1,-5.2,-5.0,3.6,h,mat='accent')
    s.box(-6.48,-6.3,-5.0,0.5,3.42,3.62,mat='accent')
    s.chimney(-1.15,-2.2,4.8,7.5,0.85,mat='wall')  # chimney between wing and main (documented)
    s.dormer(1.2,-3.1,'S',4.7,w=1.25,h=1.0,depth=1.25)  # triangular dormer between rear additions
    s.steps(((-6.3,-6.35),(1.5,-6.35)),0.3,w=1.9,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.8m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
