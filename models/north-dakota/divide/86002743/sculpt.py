#!/usr/bin/env python3
"""Niels Nielsen Fourteen-Side Barn (1914), Noonan vicinity. Section 7 + Photo 10 viewed: round barn kit, identical wall panels each with pedestrian door + window left, fixed 4-light 2/2 windows, large door north side (photo: large overhead door south-facing view), gambrel-profile roof in 14 sections rising from wall corners to low cupola, rock+concrete foundation, white horizontal siding, shingled roof. Match: certain: point-in-footprint score 90; footprint square 15.5x13.4m is ML simplification of 14-sided round barn, modelled round within it. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="86002743"; NAME='Nielsen, Niels, Fourteen-Side Barn Farm'; GERS="a10e4da5-0766-4a12-ab4e-5a86f002a093"
ANG=0; EAVE=4.2; TOTAL=10.2
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-102.959732,48.8317956)
FOOTPRINTS=[
 {"gersId": "a10e4da5-0766-4a12-ab4e-5a86f002a093", "version": 4, "outline": [[-102.959815, 48.831844], [-102.959817, 48.831724], [-102.959607, 48.831723], [-102.959606, 48.831843], [-102.959815, 48.831844]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000075cde49b6dbd59c0d9af3bdd796a4840454948a46dbd59c02fa699ee756a4840d0807a336abd59c05e2a36e6756a4840e7c2482f6abd59c00934d8d4796a484075cde49b6dbd59c0d9af3bdd796a4840",-102.959732,48.8317956)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(1.5),v+(-1.3)),_th)  # stage-5: centred on footprint extent

import math as _m
def _poly(r,n=14,ph=0.0):
    return [(r*_m.cos(ph+2*_m.pi*i/n),r*_m.sin(ph+2*_m.pi*i/n)) for i in range(n)]


def massing(s):
    s.prism(_poly(7.4),0,4.2,mat="wall")
    for i in range(14):  # continuous gambrel-profile roof, 14 sections (stage-5: no stepped tiers/gap)
        a,b=_poly(7.65)[i],_poly(7.65)[(i+1)%14]
        c,d=_poly(5.5)[(i+1)%14],_poly(5.5)[i]
        s.B.roof_quad("roof",(s.T(*a),4.15),(s.T(*b),4.15),(s.T(*c),7.0),(s.T(*d),7.0))
        a,b=_poly(5.5)[i],_poly(5.5)[(i+1)%14]
        c,d=_poly(1.35)[(i+1)%14],_poly(1.35)[i]
        s.B.roof_quad("roof",(s.T(*a),7.0),(s.T(*b),7.0),(s.T(*c),9.35),(s.T(*d),9.35))
    s.cyl(0,0,1.25,9.35,9.8,mat="wall",seg=14)   # low cupola
    s.cone(0,0,1.55,9.8,10.45,mat="roof",seg=14)
def identity(s):
    for i in range(14):
        a=_poly(7.45)[i]; b=_poly(7.45)[(i+1)%14]
        if i==10: s.win((a,b),0.5,2.6,0.15,3.1,"door")       # large door
        else:
            s.win((a,b),0.7,0.7,1.85,2.75)                   # panel window (4-light)
            s.win((a,b),0.28,0.82,0.15,2.25,"door")          # pedestrian door, left of window
def finish(s):
    s.prism(_poly(7.5),0,0.55,mat="roof")                     # rock/concrete foundation
    s.prism(_poly(7.58),4.0,4.22,mat="trim")                  # eave band
    for i in range(14):                                       # panel seams at wall corners
        x,y=_poly(7.42)[i]; s.column(x,y,0.55,4.0,0.07,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/cupola 10.5m from photo proportions (diameter ~15m).',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
