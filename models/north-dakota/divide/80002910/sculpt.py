#!/usr/bin/env python3
"""Divide County Courthouse (1917), Crosby. Section 7 (Buechner & Orth thematic) + Photos 28-29 viewed: red brick, white limestone water table/pilaster caps/sills/lintels, front (south) dentiled pediment+frieze on single Composite columns + flanking brick pilasters, tall octagonal dome tower, round aperture each cardinal point (clock facing Main St), 4/4 windows other faces, dome bull's-eye windows, paneled vaulting, ball finial; 3-story block, raised basement, regular tall windows, hipped/flat roof behind cornice. Match: score 35.1 with margin, 4.9m; footprint 33x26m courthouse block (jail/residence NE separate, not modelled). Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="80002910"; NAME='Divide County Courthouse'; GERS="602a8310-d6b6-4ec6-917e-5245ef4d596a"
ANG=0; EAVE=11.0; TOTAL=19.5
WALL=[0.46, 0.19, 0.14, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-103.2945223681818,48.915463154545456)
FOOTPRINTS=[
 {"gersId": "602a8310-d6b6-4ec6-917e-5245ef4d596a", "version": 1, "outline": [[-103.2943043, 48.9155286], [-103.2944305, 48.915547], [-103.2944258, 48.9155612], [-103.2945634, 48.9155813], [-103.2945682, 48.915567], [-103.2946962, 48.9155857], [-103.294713, 48.9155359], [-103.294731, 48.9155385], [-103.2947606, 48.9154508], [-103.2947426, 48.9154482], [-103.2947569, 48.9154057], [-103.2946289, 48.915387], [-103.2946354, 48.9153678], [-103.2945666, 48.9153577], [-103.2944977, 48.9153477], [-103.2944912, 48.915367], [-103.294365, 48.9153486], [-103.2943506, 48.9153911], [-103.2943342, 48.9153888], [-103.2943046, 48.9154764], [-103.2943211, 48.9154788], [-103.2943043, 48.9155286]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000160000009ee4b3e1d5d259c0bec6890a307548407a1c06f3d7d259c0b779e3a43075484050864fdfd7d259c046be011c317548404f667220dad259c0222a9ec431754840435c9434dad259c0ff25a94c317548405a50734ddcd259c0b71787e931754840302dea93dcd259c02f68c64730754840838769dfdcd259c04cdd955d307548408f49905bddd259c06c8ce77d2d7548403cef1010ddd259c04e1718682d7548404d710b4cddd259c0370994032c754840377d2c33dbd259c07f17b6662b7548409ccf6f4edbd259c0de67a6c52a7548409c5fde2ddad259c026d2ec702a754840d28fe10cd9d259c002fc091d2a7548406d3d9ef1d8d259c0386bf0be2a75484092054ce0d6d259c03eb896242a754840b623e6a3d6d259c055c61a892b75484009c61c5fd6d259c0f68fcf752b754840fe03f6e2d5d259c04221a7542e75484075c12a28d6d259c03617c9682e7548409ee4b3e1d5d259c0bec6890a30754840",-103.2945223681818,48.915463154545456)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,T,_th)



def massing(s):
    s.walls(-15,15,-11,11,0,11.0)
    s.roof_hip(-15,15,-11,11,11.0,13.4,7.0,over=0.4)
    s.cyl(0,0,4.6,12.2,16.2,mat="wall",seg=8)
    s.cone(0,0,5.05,16.2,19.2,mat="roof",seg=16)
    s.walls(-6,6,-12.6,-11,0,11.6)
def identity(s):
    s.win(((-6,-12.6),(6,-12.6)),0.5,2.6,0.2,3.8,"door")
    for u in (-3.6,3.6): s.win(((-6,-12.6),(6,-12.6)),(u+6)/12,1.3,5.0,7.8)
    for u in (-12,-9,-3,3,9,12):
        for h0,h1 in ((1.4,4.2),(5.0,7.8),(8.4,10.6)):
            s.win(((-15,-11),(15,-11)),(u+15)/30,1.3,h0,h1)
            s.win(((15,11),(-15,11)),(15-u)/30,1.3,h0,h1)
    for v in (-7,-3.5,0,3.5,7):
        for h0,h1 in ((1.4,4.2),(5.0,7.8),(8.4,10.6)):
            s.win(((15,-11),(15,11)),(v+11)/22,1.3,h0,h1)
            s.win(((-15,11),(-15,-11)),(11-v)/22,1.3,h0,h1)
    for seg in (((-2,-4.55),(2,-4.55)),((2,4.55),(-2,4.55)),((4.55,-2),(4.55,2)),((-4.55,2),(-4.55,-2))):
        s.win(seg,0.5,1.8,13.6,15.4,"disc",mat="trim")  # round aperture / clock, each cardinal point
    for seg in (((-1.6,-3.9),(1.6,-3.9)),((1.6,3.9),(-1.6,3.9)),((3.9,-1.6),(3.9,1.6)),((-3.9,1.6),(-3.9,-1.6))):
        s.win(seg,0.5,0.85,16.55,17.4,"disc")  # dome bull's-eye windows
def finish(s):
    s.band(-15,15,-11,11,0.9,1.25,mat="trim",off=0.1)
    s.band(-15,15,-11,11,10.5,11.05,mat="trim",off=0.15)
    s.brackets(((-15,-11.25),(15,-11.25)),10.5,n=24)  # dentils
    s.box(-6.6,6.6,-13.2,-12.3,11.6,12.15,mat="trim")  # frieze/entablature
    s.B.g.triangle("trim",P(s.T(-6.6,-13.15),12.15),P(s.T(6.6,-13.15),12.15),P(s.T(0,-13.15),13.9))  # pediment
    for u in (-4.6,4.6): s.column(u,-12.95,0,11.6,0.42,mat="trim")  # Composite columns
    for u in (-6.1,6.1): s.box(u-0.4,u+0.4,-12.85,-12.45,0,11.6,mat="wall")  # flanking brick pilasters
    s.cyl(0,0,4.78,12.2,12.55,mat="trim",seg=8); s.cyl(0,0,4.78,15.9,16.25,mat="trim",seg=8)  # drum rings
    s.cyl(0,0,0.45,19.2,19.9,mat="trim",seg=8)
    s.steps(((-6,-12.6),(6,-12.6)),0.5,w=3.4,top=0.5,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11m/dome top 19.5m from photos (3 stories + tall tower).',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
