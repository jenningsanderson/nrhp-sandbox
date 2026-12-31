#!/usr/bin/env python3
"""Shonessy Building/Don Chun Wo Store (85000893), 121 W. Main Ave., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed: two-story rectangular cast-in-place concrete commercial building, flat roof, parapet front+rear, central double-door entry flanked by two rectangular windows, two second-story windows directly above, front canopy over first-floor entry, wood stairs east side to second-story door, west first-story door, rear central double door with windows as front, east/west discretely placed double-hung windows, pressed-tin ceilings.
MATCH: DUPLICATE GERS with 85000894 Shonessy House: same point-in-footprint score 90.0 footprint 268.8m2 23.6x11.4m contains both buildings (merged). Store segment modelled u -5.2..3.4 around its NRHP point, house segment u -11.8..-5.2 in its own script; remaining NE length is merged neighbour not modelled. identity_held merged/shared.
Frame: u at 56.0deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000893"; NAME="Shonessy Building/Don Chun Wo Store"; GERS="707085e6-8c48-427f-98b8-461fe7196247"
ANG=56.0; EAVE=6.8; TOTAL=7.4
WALL=[0.74, 0.72, 0.68, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-111.7560248,32.87548605); CENTER=(-1, 0)
FOOTPRINTS=[
 {'gersId': '707085e6-8c48-427f-98b8-461fe7196247', 'version': 4, 'outline': [[-111.7560052, 32.8756029], [-111.7561461, 32.8754265], [-111.7560444, 32.8753692], [-111.7559035, 32.8755456], [-111.7560052, 32.8756029]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.4])  # panelize walls/openings: painter-sorted render legibility, bay rhythm
PTS=footprint_from_wkb("01030000000100000005000000c866a26362f05bc031e47dc113704040de9f9cb264f05bc0a0c6bdf90d704040bb140d0863f05bc07df612190c704040a5db12b960f05bc00f14d3e011704040c866a26362f05bc031e47dc113704040",-111.7560248,32.87548605)
T,_th=uv_transform(ANG)
F=((-5.2,-5.7),(3.4,-5.7)); Bk=((3.4,5.7),(-5.2,5.7)); Lf=((-5.2,5.7),(-5.2,-5.7)); Rt=((3.4,-5.7),(3.4,5.7))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=T(*CENTER)
    # Stage 1: massing (u=NE frontage, v=NW depth; front SE at v-)
    s.walls(-5.2,3.4,-5.7,5.7,0,6.8)
    for i in range(6):  # flat roof + parapets, panelled strips (no single sloped-reading slab)
        a=-5.2+8.6*i/6; b=-5.2+8.6*(i+1)/6
        for j in range(8):
            s.box(a,b,-5.7+11.4*j/8,-5.7+11.4*(j+1)/8,6.8,7.02,mat='roof')
        s.box(a,b,-5.95,-5.55,6.8,7.45,mat='wall'); s.box(a,b,5.55,5.95,6.8,7.45,mat='wall')
        s.box(a,b,-6.02,-5.48,7.45,7.58,mat='trim'); s.box(a,b,5.48,6.02,7.45,7.58,mat='trim')  # parapet caps
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.7,0.15,2.8,'door')
    for t in (0.22,0.78):
        s.win(F,t,1.35,0.9,2.9); s.win(F,t,1.35,4.1,6.1)
    s.win(Bk,0.5,1.7,0.15,2.8,'door')
    for t in (0.22,0.78):
        s.win(Bk,t,1.35,0.9,2.9); s.win(Bk,t,1.35,4.1,6.1)
    for t in (0.3,0.7):
        s.win(Rt,t,1.0,1.1,2.8); s.win(Rt,t,1.0,4.2,6.0)
        s.win(Lf,t,1.0,1.1,2.8)
    s.win(Lf,0.5,1.05,0.15,2.6,'door')  # west first-story door
    s.win(Rt,0.88,1.05,3.6,5.9,'door')  # east second-story door from wood stairs
    # Stage 3: canopy, east stair, band
    for i in range(6):  # front canopy, panelled, attached to front wall, clear of door head
        s.box(-4.9+8.0*i/6,-4.9+8.0*(i+1)/6,-7.0,-5.7,3.08,3.22,mat='trim')
    for i in range(7):
        s.box(3.4,4.35,3.2+i*0.34,3.54+i*0.34,0,3.6-i*0.5,mat='trim')  # east wood stair flight
    s.band(-5.2,3.4,-5.7,5.7,3.35,3.55,mat='trim',off=0.05)
    s.steps(F,0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.4m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
