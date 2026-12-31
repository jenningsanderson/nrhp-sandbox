#!/usr/bin/env python3
"""Wilson, C. J. (Blinky), House (85000900), 223 W. 10th, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed (vegetation): one-and-two-story adobe Spanish Colonial Revival stucco, low-pitched gabled red-tile roofs open eaves, single-story flat addition trimmed red tile, two-story tower northeast corner hipped red-tile roof, balcony on four brackets from second-story front through double French doors, balcony tiled shed roof on corbelled columns with lattice railing, east facade uniform double four-over-four windows first+second floors.
MATCH: Score 37.8 dist 2.2m area 135.1m2 L-shaped 12.4x11.6m, margin 13.5; NE lobe read as tower/addition.
Frame: u at -0.8deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000900"; NAME="Wilson, C. J. (Blinky), House"; GERS="1d6e5939-a86d-4f0e-b2eb-911d2075eb2b"
ANG=-0.8; EAVE=3.6; TOTAL=6.4
WALL=[0.94, 0.88, 0.76, 1]; ROOF=[0.62, 0.26, 0.17, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-111.75580695,32.88247102); CENTER=(0, 0)
FOOTPRINTS=[
 {'gersId': '1d6e5939-a86d-4f0e-b2eb-911d2075eb2b', 'version': 2, 'outline': [[-111.7558168, 32.8824949], [-111.7558678, 32.8824955], [-111.7558691, 32.8824073], [-111.7557365, 32.8824058], [-111.7557349, 32.8825109], [-111.7558166, 32.8825117], [-111.7558168, 32.8824949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("010300000001000000070000001d716d4d5ff05bc08231c797f57040405e46562360f05bc0ffaecf9cf5704040a523ca2860f05bc036a0efb8f27040402ff99ffc5df05bc07e665aacf270404088fce9f55df05bc088eefe1df670404088b1964c5ff05bc02febb424f67040401d716d4d5ff05bc08231c797f5704040",-111.75580695,32.88247102)
T,_th=uv_transform(ANG)
F=((-5.7,2.6),(3.4,2.6)); Bk=((6.7,-7.1),(-5.7,-7.1)); Lf=((-5.7,-7.1),(-5.7,2.6)); Rt=((6.7,-7.1),(6.7,4.5))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=east, v=north; front north at v+, tower NE)
    s.walls(-5.7,3.4,-7.1,2.6,0,5.6)  # two-story main
    s.roof_gable(-5.7,3.35,-7.1,2.6,5.6,6.55,axis='u',over=0.3)  # low tile gable panelled, clipped at tower
    s.walls(3.4,6.7,-1.5,4.5,0,7.0)  # NE two-storey TOWER, taller than main eave/ridge read
    s.pyramid(5.05,1.5,1.85,3.2,7.0,8.15)  # hipped tile tower roof
    s.walls(3.4,6.7,-7.1,-1.5,0,3.2)  # single-story flat addition, tile trim
    for i in range(4): s.box(3.4,6.7,-7.1+5.6*i/4,-7.1+5.6*(i+1)/4,3.2,3.45,mat='roof')
    for i in range(4): s.box(-2.6+4.2*i/4,-2.6+4.2*(i+1)/4,2.6,4.2,3.35,3.58,mat='trim')  # balcony deck panelled
    s.roof_shed_v(-2.6,1.6,2.6,4.2,5.0,5.45,over=0.03)  # balcony tiled shed roof, clean slope
    # Stage 2: openings + balcony columns/rail
    s.win(F,0.55,1.65,3.58,5.45,'door')  # double French doors to balcony
    for t in (0.18,0.86):
        s.win(F,t,1.15,1.0,2.65); s.win(F,t,1.15,3.9,5.35)
    for t in (0.16,0.38):  # east addition double four-over-four, modelled east wall
        s.win(((6.7,-7.1),(6.7,-1.5)),t,1.15,1.0,2.65)
    for seg in (((6.7,-1.5),(6.7,4.5)),((3.4,4.5),(6.7,4.5))):  # tower east+front uniform windows both floors
        for t in (0.28,0.72):
            s.win(seg,t,1.05,1.0,2.65); s.win(seg,t,1.05,3.9,5.4); s.win(seg,t,0.9,5.75,6.8)
    for t in (0.25,0.55,0.85):
        s.win(Bk,t,1.15,1.0,2.65); s.win(Lf,t,1.15,1.0,2.65)
    s.win(F,0.55,1.15,0.15,2.6,'door')
    for u in (-2.35,-0.95,0.45,1.35):
        s.column(u,3.92,3.58,4.95,0.1)  # corbelled balcony columns
        s.box(u-0.14,u+0.14,2.6,3.0,2.95,3.35,mat='trim')  # brackets
    s.rail(((-2.6,4.12),(1.6,4.12)),3.58,4.5,n=13); s.rail(((-2.6,2.7),(-2.6,4.12)),3.58,4.5,n=5); s.rail(((1.6,4.12),(1.6,2.7)),3.58,4.5,n=5)  # lattice balcony railing 3 sides
    # Stage 3: tile bands / open eave brackets
    s.band(-5.7,3.4,-7.1,2.6,5.32,5.6,mat='roof',off=0.06)
    s.brackets(((-5.7,2.6),(3.4,2.6)),5.32,n=9)
    s.band(3.4,6.7,-1.5,4.5,6.72,7.0,mat='roof',off=0.06)  # tower tile eave band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
